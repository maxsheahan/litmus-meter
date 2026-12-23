const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const tl=JSON.parse(fs.readFileSync('/tmp/ta/tl.json'));const CUT=+process.env.CUT||1;const only=process.argv[2]?process.argv[2].split(',').map(Number):null;
const out=only?'/tmp/ta/st':'/tmp/ta/fr';fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out);
const ts=only||Array.from({length:Math.round(tl.total*30)},(_,i)=>i/30);const b=await chromium.launch();let n=0;
await Promise.all([0,1,2,3].map(async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file:///tmp/ta/stage.html');
await p.evaluate(async([tl,c])=>{window.CUT=c;await Promise.all(['20px A','20px N','20px I','900 20px A'].map(f=>document.fonts.load(f)));setData(tl);await Promise.all([...document.images].filter(i=>i.src).map(i=>i.decode().catch(()=>0)))},[tl,CUT]);
while(n<ts.length){const i=n++;await p.evaluate(t=>draw(t),ts[i]);await p.screenshot({path:`${out}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:90})}}));await b.close()})()
