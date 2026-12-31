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
# Known manifest-driven installer; new installer script revisions must be reviewed and pinned.
DYNAMIC_INSTALLER_HASHES = {"fd1d2735135ecb14a792c276c43cc9005bcc040f2530682b3436210384683064", "9974e62fff577c39572e04e48fc1d0590c6d83b34f31c1024b0bf776a56b8561", "cbb1e6ee5e5d90a10809764e9659439a79ae1938405a452553985e7659baa28e", "3ed065bf5849ac41a54de4e930c9844a73570c8d78c8f0e634a57c50dcea553e", "129b1e3c4af2787daa47c4d64925d501fece2fcbca36aa0028abbb997e2416a5", "53a6c85fd6482a2e1c8fa54edee2769b3e034d37f8b0dadc4e4165ae4f6ee3cf", "fcab0a012394af920b73e25de950a3ba43095cf7ddecabe126c47c6e62bb5626"}

def fail(message):
    raise RuntimeError(message)

def version_digits(text):
    parts = text.split(".")
    if len(parts) != 3 or any(not p.isdigit() for p in parts):
        fail("Invalid extension version: " + text)
    return "".join(parts)

def sync_installer_versions(path):
    """Normalize install.ps1 to the versions in the two extension manifests.

    This runs automatically before packaging is published. It never alters
    PREPARE/SHIPPING payload files or their checksum manifest.
    """
    import tempfile
    with zipfile.ZipFile(path) as source:
        prepare = json.loads(source.read("88_PREPARE/extension/manifest.json"))["version"]
        shipping = json.loads(source.read("88_SHIPPING/extension/manifest.json"))["version"]
        manifest = json.loads(source.read("_INSTALLER/integrity.json"))
        if manifest.get("prepare") != prepare or manifest.get("shipping") != shipping:
            fail("Extension manifests and checksum manifest disagree")
        raw = source.read("_INSTALLER/install.ps1")
        if hashlib.sha256(raw).hexdigest() in DYNAMIC_INSTALLER_HASHES:
            return False
        bom = b"\xef\xbb\xbf" if raw.startswith(b"\xef\xbb\xbf") else b""
        script = raw.decode("utf-8-sig")
        old_prepare = re.search(r"@\('88_PREPARE','(\d+\.\d+\.\d+)'\)", script)
        old_shipping = re.search(r"@\('88_SHIPPING','(\d+\.\d+\.\d+)'\)", script)
        if not old_prepare or not old_shipping:
            fail("Installer expected version markers not found; cannot auto-sync safely")
        before_prepare, before_shipping = old_prepare.group(1), old_shipping.group(1)
        seen = set(re.findall(r"\b\d+\.\d+\.\d+\b", script))
        if seen != {before_prepare, before_shipping}:
            fail("Installer contains unexpected extra hardcoded versions")
        if before_prepare == prepare and before_shipping == shipping:
            return False
        if before_prepare == before_shipping or prepare == shipping:
            fail("Overlapping versions: refuse ambiguous auto-sync")
        script = script.replace(before_prepare, "__88_PREPARE_VERSION__")
        script = script.replace(before_shipping, "__88_SHIPPING_VERSION__")
        script = script.replace("__88_PREPARE_VERSION__", prepare)
        script = script.replace("__88_SHIPPING_VERSION__", shipping)
        if set(re.findall(r"\b\d+\.\d+\.\d+\b", script)) != {prepare, shipping}:
            fail("Installer auto-sync validation failed")
        # Construct a full replacement ZIP, preserving payload names and metadata.
        folder = tempfile.mkdtemp(prefix="88_installer_sync_")
        target = Path(folder) / path.name
        try:
            with zipfile.ZipFile(target, "w") as output:
                output.comment = source.comment
                for item in source.infolist():
                    content = (bom + script.encode("utf-8")) if item.filename == "_INSTALLER/install.ps1" else source.read(item.filename)
                    output.writestr(item, content)
            verify(target)
            os.replace(target, path)
        finally:
            try:
                if target.exists():
                    target.unlink()
                Path(folder).rmdir()
            except OSError:
                pass
    return True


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
        # Exact known manifest-driven installer uses the already checked package versions.
        # For older hardcoded installers keep the original strict version validation.
        if hashlib.sha256(archive.read(required[1])).hexdigest() in DYNAMIC_INSTALLER_HASHES:
            rev = integrity.get("release_revision")
            if type(rev) is not int or rev < 16 or (match.group(3) and int(match.group(3)) != rev):
                fail("Manifest-driven installer internal verification information mismatch")
        else:
            installer_versions = set(re.findall(r"\b\d+\.\d+\.\d+\b", install_script))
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
    synced = sync_installer_versions(path)
    prep, ship = verify(path)
    if synced:
        print("AUTO-SYNCED install.ps1 versions to", prep, ship)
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
