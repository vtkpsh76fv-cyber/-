// node shot.js <папка> t1 t2 ...  — кадры для раскадровки
const {chromium}=require('playwright');(async()=>{const [o,...T]=process.argv.slice(2),b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/b/'+(process.env.PG||'page.html'));await p.evaluate(()=>Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode().catch(()=>0))]));
for(const t of T){await p.evaluate(t=>seek(t),+t);await p.waitForTimeout(60);await p.screenshot({path:`${o}/s_${(+t).toFixed(2).padStart(5,'0')}.jpg`,quality:92,type:'jpeg'})}await b.close()})()
