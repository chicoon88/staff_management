const assert = require('node:assert/strict');
const {readFileSync} = require('node:fs');
const {join} = require('node:path');
const {test} = require('node:test');
const vm = require('node:vm');

const path = process.argv[2];
if (!path) throw Error('Usage: node test-prepare-stock.cjs <unpacked PREPARE extension folder>');
const read = name => readFileSync(join(path, name), 'utf8');
const panel = read('panel.js');
function section(start, end) {
 const first = panel.indexOf(start);
 const last = panel.indexOf(end, first + start.length);
 assert.ok(first >= 0 && last > first, start);
 return panel.slice(first, last);
}

const actionCode = section('async function printPacking(', "document.addEventListener('88-prep-pane'") +
 section('async function confirmInventory(', "$('invEnabled').onchange") +
 section('function sameInventoryBatch(', 'function assertReviewEditable(') +
 section('async function finalizeInventory(', "for(const id of ['reviewFinalize'])");
const item = {key:'가상상품',label:'기본',unit:'BOX',boxCount:2,type:'borrow',n:1,d:2,need:'1/2BOX',active:true};
const key = JSON.stringify([item.key,item.label,item.unit]);
const order = ['channel','','20261209-0000001','',1,'','',item.key];
const base = 'fixture';
const initialTime = '2026-12-09T01:00:00Z';
const updatedTime = '2026-12-09T02:00:00Z';
const opening = qty => ({name:item.key,variant:item.label,unit:item.unit,boxCount:2,type:'borrow',qty});
const received = {...opening('1'),adjustments:[{from:'0',to:'1',at:updatedTime}]};

function fixture({initial=received,plan={},history=[],hold={},extraItems=[],laterWrite}={}){
 const stock = initial ? {[key]:structuredClone(initial)} : {};
 const store = {
  prepInventoryV1:{stocks:stock,history,enabled:true},
  prepLatestReview:{base,at:initialTime,plan:structuredClone(plan)},
  prepXlsx:{base,count:1,id:1},prepOrderHoldsV1:hold
 };
 const elements = new Map();
 const preview = [];
 const el = id => {
  if(!elements.has(id))elements.set(id,{
   innerHTML:'',
   showModal(){preview.push(id); queueMicrotask(()=>this.onclose());},
   querySelector(selector){
    if(selector.startsWith('[data-left'))return {};
    if(selector.startsWith('[data-'))return {value:''};
    return {outerHTML:'<div></div>'};
   }
  });
  return elements.get(id);
 };
 const calls=[];
 let context;
 let writes=0;
 const local = {
  async get(keys) {
   if(keys==='prepInventoryV1'||Array.isArray(keys)&&keys.includes('prepInventoryV1')) {
    if(laterWrite && Array.isArray(keys))laterWrite(store);
   }
   return structuredClone(Object.fromEntries([keys].flat().map(k=>[k,store[k]])));
  },
  async set(data){writes++;Object.assign(store,structuredClone(data));}
 };
 context=vm.createContext({
  $:el,rows:[[],order],base,invPlan:structuredClone(plan),invState:structuredClone(stock),
  invHistory:structuredClone(history),invEnabled:true,additionalRun:false,autoBusy:true,localBusy:false,
  invSaveQueue:Promise.resolve(),reviewXlsx:'fixture.xlsx',prepExcludedIds:new Set(),reviewOverrides:new Map(),
  soldRows:new Set(),reviewOffline:false,frozenMarkup:null,prepSettings:{},resolved:()=>({ok:true,p:'1/2'}),
  navigator:{locks:{request(name,work){calls.push(name);return work();}}},
  requestAnimationFrame:fn=>fn(),esc:String,currentRecoveryWork:async()=>null,
  loadInventory:async()=>{context.invState=structuredClone(store.prepInventoryV1.stocks);context.invHistory=structuredClone(store.prepInventoryV1.history);},
  setLocalBusy(value){context.localBusy=value;},sharedRequireReady:async()=>{},sharedFlush:async()=>calls.push('flush'),
  invEqual:(a,b)=>JSON.stringify(a)===JSON.stringify(b),canonicalStock:v=>v,canonicalPrior:(value,k)=>value?.[k],
  prepWorkRows:()=>[order],
  inventoryGroups:()=>new Map(Object.entries(context.invState).map(([k,v])=>[k,{...v,sources:[{key:k,value:v}]}])),
  recalcReviewPlan:()=>{const latest=store.prepLatestReview; const current=context.inventoryGroups(); context.invPlan=Object.fromEntries([item,...extraItems].map(g=>{const k=context.invKey(g);return [k,context.invReviewPlan(g,latest.plan[k],current.get(k),null)];}));},
  renderPreview:()=>{},reviewNotice:()=>{},historyMakeRecord:()=>({}),historyArchiveKey:()=>'confirmed-archive',
  refreshCurrentPrepRules:async()=>{},confirmPacking:async()=>{},confirmPrepItems:async()=>{},resolvePrepConflicts:async()=>{},
  reviewOrders:async()=>calls.push('review'),status:()=>{},
  saveReviewSnapshot:async()=>{},documentHTML:()=>'',combinedPreparationMarkup:async()=>'',archiveOutputSafe:async()=>{},
  chrome:{storage:{local},tabs:{getCurrent:async()=>null},downloads:{search:async()=>[{state:'complete',filename:'fixture.xlsx'}]},
   runtime:{sendNativeMessage:async()=>{calls.push('print');return {ok:true,printStatus:'print command issued'};}}}
 });
 vm.runInContext(read('prepare_list.js')+read('inventory.js')+read('order_hold.js')+actionCode,context);
 context.prepSummary=(rows,settings,resolve,isSold)=>({items:rows.some(isSold)?[]:[item,...extraItems],unknown:[]});
 return {context,store,elements,preview,calls,writes:()=>writes};
}

test('automatic print reuses saved stock and packing, retains manual review and stored holds', async()=>{
 const fresh=fixture();
 await fresh.context.printPacking(true);
 assert.deepEqual(fresh.preview,[]);
 assert.ok(!fresh.calls.includes('review'));
 assert.ok(fresh.calls.includes('print'));
 assert.equal(fresh.context.invPlan[key].left,'1/2');
 assert.equal(fresh.writes(),0);
 const held=fixture({hold:{[order[2]]:{}}});
 await held.context.printPacking(true);
 assert.ok(held.context.soldRows.has(order));
 assert.equal(Object.keys(held.context.invPlan).length,0);
 const manual=fixture();
 await manual.context.printPacking(false);
 assert.ok(manual.calls.includes('review'));
 assert.deepEqual(manual.preview,['invDialog']);
});

test('confirmed zero and unknown stock remain exceptions; known rows are omitted', async()=>{
 for(const initial of [opening('0'),null]){
  const f=fixture({initial});
  await assert.rejects(f.context.confirmInventory(new Map(),true),/재고 확인 취소/);
  assert.deepEqual(f.preview,['invDialog']);
  assert.match(f.elements.get('invPending').innerHTML, /가상상품/);
 }
 const extra={...item,key:'미확인품목'};
 const f=fixture({extraItems:[extra]});
 await assert.rejects(f.context.confirmInventory(new Map(),true),/재고 확인 취소/);
 assert.match(f.elements.get('invPending').innerHTML,/미확인품목/);
 assert.doesNotMatch(f.elements.get('invPending').innerHTML,/가상상품/);
});

test('recorded borrowed box less half-box picked saves one half once at actual completion', async()=>{
 const first=fixture();
 const planned={...first.context.invCalculate(item,'0'),confirmedAt:initialTime};
 const f=fixture({plan:{[key]:planned}});
 f.context.autoBusy=false;
 await f.context.finalizeInventory();
 assert.deepEqual(f.preview,[]);
 assert.equal(f.store.prepInventoryV1.stocks[key].qty,'1/2');
 assert.equal(f.store.prepInventoryV1.history[0].finalCounts[key],'1/2');
 assert.equal(f.writes(),1);
 assert.deepEqual(f.calls,['88-physical-stock','flush']);
 await f.context.finalizeInventory();
 assert.equal(f.writes(),1);
 assert.equal(f.store.prepInventoryV1.stocks[key].qty,'1/2');
});

test('a newer stock count at the commit boundary stops all writes', async()=>{
 const plan = {[key]:fixture().context.invCalculate(item,'1')};
 const f=fixture({plan,laterWrite:store=>{store.prepInventoryV1.stocks[key].qty='2';}});
 f.context.autoBusy=false;
 await assert.rejects(f.context.finalizeInventory(),/다른 창에서 재고가 변경/);
 assert.equal(f.writes(),0);
 assert.equal(f.store.prepInventoryV1.stocks[key].qty,'2');
});


test('an explicit bringing amount and a later physical adjustment require an actual count', async()=>{
 const original=fixture();
 const planned={...original.context.invCalculate(item,'0','1'),confirmedAt:initialTime,explicitBring:true};
 const f=fixture({plan:{[key]:planned}});
 f.context.autoBusy=false;
 await f.context.finalizeInventory();
 assert.deepEqual(f.preview,['inventoryFinalDialog']);
 assert.equal(f.writes(),0);
 assert.equal(f.store.prepInventoryV1.stocks[key].qty,'1');
});
