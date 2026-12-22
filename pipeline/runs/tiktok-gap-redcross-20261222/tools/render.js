const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const tl=JSON.parse(fs.readFileSync('/tmp/rcv/tl.json'));const only=process.argv[2]?process.argv[2].split(',').map(Number):null;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file:///tmp/rcv/stage/stage.html');await p.evaluate(tl=>setData(tl),tl);await p.evaluate(()=>document.fonts.ready);
const out=only?'/tmp/rcv/stills':'/tmp/rcv/frames';fs.mkdirSync(out,{recursive:true});
const ts=only||Array.from({length:Math.round(tl.total*30)},(_,i)=>i/30);
for(let i=0;i<ts.length;i++){await p.evaluate(t=>draw(t),ts[i]);fs.writeFileSync(`${out}/${only?('s'+ts[i]):String(i).padStart(5,'0')}.jpg`,await p.screenshot({type:'jpeg',quality:88}));}
await b.close();})();
