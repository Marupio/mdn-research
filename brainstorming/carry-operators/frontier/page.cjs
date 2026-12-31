/* Exercise the local notebook page in Chromium. No network is needed. */
const {chromium}=require('playwright');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
const assert=require('node:assert/strict');
async function main(){
 const browser=await chromium.launch({executablePath:process.env.BROWSER_PATH||'/snap/chromium/current/usr/lib/chromium-browser/chrome',headless:true});
 try{
  const p=await browser.newPage();
  p.setDefaultTimeout(5000);
  const errors=[];
  p.on('pageerror',e=>errors.push(String(e)));
  p.on('request',req=>{if(!req.url().startsWith('file:'))errors.push(req.url())});
  await p.goto(pathToFileURL(path.join(__dirname,'checkerboard.html')).href);
  for(const width of [1024,360]){
   await p.setViewportSize({width,height:920});
   for(const [id,a,b,count] of [['start',0,0,1],['split',0,0,8],['mirror',0,0,7],['shift',-4,128,7],['fixed',0,0,8],['again',-4,128,7]]){
    await p.locator(['fixed','again'].includes(id)?'#toggle':'button[data-view="'+id+'"]').click();
    assert.equal(Number(await p.textContent('#width')),a);
    assert.equal(Number(await p.textContent('#outer')),b);
    assert.equal(await p.locator('#board circle').count(),count+1);
    assert.equal(await p.locator('#values tr').count(),count+3);
    assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    if(id==='split'||id==='shift')await p.screenshot({path:path.resolve('board-'+id+width+'.png'),fullPage:true});
   }
   await p.locator('#math summary').click();
   assert(await p.locator('#values').isVisible());
   assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   await p.locator('#math summary').click();
  }
  await p.goto(pathToFileURL(path.join(__dirname,'one-row.html')).href);
  const single=require('node:fs').readFileSync(path.join(__dirname,'single.txt'),'utf8');
  const gold=single.trim().split('\n').slice(1,-1).map(row=>row.split(' '));
  for(const width of [1024,360,320]){
   await p.setViewportSize({width,height:940});
   for(const key of ['C','A','B']){
    await p.locator('button[data-rule="'+key+'"]').click();
    assert.equal(await p.locator('.dot').count(),64);
    assert.equal(await p.textContent('#square'),'336');
    assert.equal(await p.textContent('#fourth'),key==='A'?'6,336':'5,952');
    assert.equal(await p.locator('#results .selected td').first().textContent(),key);
    assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    if(key==='A')await p.screenshot({path:path.resolve('diagonal-'+width+'.png'),fullPage:true});
   }
   for(const power of [3,4,5,6]){
    await p.selectOption('#start',String(power));
    const values=await p.locator('#results td').allTextContents();
    for(let i=0;i<3;i++){
     const a=gold[6*i+power-2],b=gold[6*i+power-1];
     assert.equal(values[4*i+1],Number(a[4]).toExponential(2));
     assert.equal(values[4*i+2],Number(b[4]).toExponential(2));
     assert.equal(values[4*i+3],Number(b[5]).toFixed(2)+'×');
    }
   }
   for(const summary of await p.locator('summary').all())await summary.click();
   assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
   for(const summary of await p.locator('summary').all())await summary.click();
  }
  console.log('Live settled digits agree with the C++ and Python tables at all four refinements, 1024, 360 and 320 px');
  assert.deepEqual(errors,[]);
  console.log('Page checked offline, all snapshots and reverse switch, 1024 and 360 px');
 }finally{await browser.close()}
}
main().catch(err=>{console.error(err);process.exitCode=1});
