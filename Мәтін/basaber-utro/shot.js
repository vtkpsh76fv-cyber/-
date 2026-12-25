const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const S=__dirname,mode=process.argv[2];const b=await chromium.launch({args:['--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(e));
await p.goto('file://'+S+'/b/page.html');await p.evaluate(()=>Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode())]));
if(mode=='s'){for(const t of process.argv.slice(3)){await p.evaluate(t=>seek(t),+t);await p.screenshot({path:`${S}/s_${t}.png`})}}
await b.close()})()
