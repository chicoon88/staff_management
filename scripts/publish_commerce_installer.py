#!/usr/bin/env python3
"""Verify and automatically publish a completed unified 88 Commerce ZIP to the dashboard latest-version feed.

This command belongs at the END of the automated release/build step:
  python scripts/publish_commerce_installer.py path/to/88_COMMERCE_UNIFIED_PREPARE..._SHIPPING....zip

Environment (never commit the values):
  SUPABASE_URL          https://<project-ref>.supabase.co
  SUPABASE_PUBLISHABLE_KEY  (or SUPABASE_ANON_KEY)
  SUPABASE_ACCESS_TOKEN authenticated 88 Commerce administrator JWT

No service-role key is required, and the release remains private.\n\nThe build pipeline should invoke this script directly after writing the unified ZIP.\nDo not publish a release without this step completing successfully.
"""
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

NAME = re.compile(r"^88_COMMERCE_UNIFIED_PREPARE(\d+)_SHIPPING(\d+)(?:_R(\d+))?\.zip$")
BASE = "store_3/"
BKT = "commerce-installers"

def fail(message):
    raise RuntimeError(message)

def version_digits(text):
    parts = text.split(".")
    if len(parts) != 3 or any(not p.isdigit() for p in parts):
        fail("Invalid extension version: " + text)
    return "".join(parts)

def verify(path):
    match = NAME.fullmatch(path.name)
    if not match:
        fail("Expected 88_COMMERCE_UNIFIED_PREPARE..._SHIPPING....zip")
    with zipfile.ZipFile(path) as archive:
        if archive.testzip() is not None:
            fail("ZIP CRC validation failed")
        names = archive.namelist()
        if len(names) != len(set(names)):
            fail("Duplicate ZIP entries are forbidden")
        for name in names:
            if name.startswith("/") or ".." in name.split("/") or "\\" in name:
                fail("Unsafe ZIP entry: " + name)
        required = (
            "88_COMMERCE_INSTALL.cmd",
            "_INSTALLER/install.ps1",
            "_INSTALLER/integrity.json",
            "88_PREPARE/extension/manifest.json",
            "88_SHIPPING/extension/manifest.json",
        )
        for name in required:
            if name not in names:
                fail("Missing required installer entry: " + name)
        integrity = json.loads(archive.read(required[2]))
        install_script = archive.read("_INSTALLER/install.ps1").decode("utf-8-sig")
        prepare = json.loads(archive.read(required[3]))["version"]
        shipping = json.loads(archive.read(required[4]))["version"]
        if (prepare != integrity.get("prepare") or shipping != integrity.get("shipping")
                or version_digits(prepare) != match.group(1)
                or version_digits(shipping) != match.group(2)):
            fail("ZIP filename / extensions / integrity version mismatch")
        # The installer must recognize exactly the versions inside the ZIP.
        # Hard-coded stale version strings caused V0.90.25 to roll back at install time.
        import re as _re
        installer_versions = set(_re.findall(r"\\b\\d+\\.\\d+\\.\\d+\\b", install_script))
        if installer_versions != {prepare, shipping}:
            fail("Installer version mismatch: script=" + repr(sorted(installer_versions)) +
                 " payload=" + repr([prepare, shipping]))
        if ("@('88_PREPARE','" + prepare + "')" not in install_script or
                "@('88_SHIPPING','" + shipping + "')" not in install_script):
            fail("Installer expected-extension-version verification uses stale version")
        checks = integrity.get("checksums")
        if not isinstance(checks, dict) or len(checks) < 50:
            fail("Incomplete checksum manifest")
        for entry, expected in checks.items():
            if entry not in names:
                fail("Missing payload entry: " + entry)
            if not re.fullmatch("[0-9a-fA-F]{64}", str(expected)):
                fail("Invalid checksum: " + entry)
            if hashlib.sha256(archive.read(entry)).hexdigest() != expected.lower():
                fail("Payload SHA-256 mismatch: " + entry)
    return prepare, shipping

def request(method, url, key, token, data, content_type):
    headers = {
        "apikey": key,
        "Authorization": "Bearer " + token,
        "Content-Type": content_type,
        "Cache-Control": "no-store",
    }
    try:
        with urllib.request.urlopen(urllib.request.Request(
            url, data=data, headers=headers, method=method
        ), timeout=90) as response:
            return response.getcode(), response.read()
    except urllib.error.HTTPError as error:
        detail = error.read().decode("utf-8", "replace")[:1000]
        if error.code == 409:
            return 409, detail.encode("utf-8")
        fail("Server returned HTTP " + str(error.code) + ": " + detail)

def main():
    if len(sys.argv) != 2:
        fail("Usage: python scripts/publish_commerce_installer.py <unified.zip>")
    path = Path(sys.argv[1])
    if not path.is_file() or not 1000 <= path.stat().st_size <= 50 * 1024 * 1024:
        fail("ZIP is missing or outside allowed size")
    prep, ship = verify(path)
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    url = os.environ.get("SUPABASE_URL", "").rstrip("/")
    key = os.environ.get("SUPABASE_PUBLISHABLE_KEY") or os.environ.get("SUPABASE_ANON_KEY")
    token = os.environ.get("SUPABASE_ACCESS_TOKEN")
    if not url.startswith("https://") or not key or not token:
        fail("SUPABASE_URL, SUPABASE_PUBLISHABLE_KEY, SUPABASE_ACCESS_TOKEN are required")
    # The release service verifies the ZIP contents, stores the exact bytes,
    # reads them back, and publishes the release atomically from one command.
    publish_url = url + "/functions/v1/commerce-installer-fallback"
    req = urllib.request.Request(
        publish_url,
        data=path.read_bytes(),
        method="POST",
        headers={
            "apikey": key,
            "Authorization": "Bearer " + token,
            "Content-Type": "application/octet-stream",
            "x-installer-action": "upload",
            "x-installer-name": path.name,
            "x-installer-sha256": digest,
            "x-installer-size": str(path.stat().st_size),
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as response:
            result = json.loads(response.read())
    except urllib.error.HTTPError as error:
        fail("Automated publishing failed: HTTP " + str(error.code) + ": " +
             error.read().decode("utf-8", "replace")[:1000])
    if not result.get("ok") or result.get("sha256") != digest:
        fail("Server could not verify and publish the installer")
    print("PUBLISHED", path.name)
    print("PREPARE", prep, "SHIPPING", ship, "SHA256", digest)
    print("Dashboard latest-version download will select this package by version.")

if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("PUBLISH FAILED:", error, file=sys.stderr)
        sys.exit(1)
