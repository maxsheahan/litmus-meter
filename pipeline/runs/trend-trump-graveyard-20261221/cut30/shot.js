const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const n of ['context','graveyard','post']){await p.goto('file:///tmp/gy/cards/'+n+'.html');await p.waitForTimeout(400);await p.screenshot({path:'/tmp/gy/cards/co-'+n+'.png'});}
await b.close()})()
