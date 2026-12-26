// node render.js beat.wav out.mp4 — 4 части параллельно
const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),fs=require('fs'),os=require('os');
(async()=>{const [wav,out]=process.argv.slice(2),N=450,F=30,K=4,d=fs.mkdtempSync(os.tmpdir()+'/bs-');
await Promise.all([...Array(K).keys()].map(async k=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/b/page.html');await p.evaluate(()=>Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode())]));
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',''+F,'-i','-','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-threads','1','-crf','17','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',`${d}/${k}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let i=Math.round(N*k/K);i<Math.round(N*(k+1)/K);i++){await p.evaluate(t=>seek(t),i/F);const x=await p.screenshot({type:'jpeg',quality:97});if(!ff.stdin.write(x))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise((r,j)=>ff.on('close',c=>c?j(c):r()));await b.close()}));
fs.writeFileSync(d+'/l.txt',[...Array(K).keys()].map(k=>`file '${d}/${k}.mp4'`).join('\n'));
execFileSync('ffmpeg',['-y','-loglevel','error','-f','concat','-safe','0','-i',d+'/l.txt','-i',wav,'-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out]);fs.rmSync(d,{recursive:true})})()
