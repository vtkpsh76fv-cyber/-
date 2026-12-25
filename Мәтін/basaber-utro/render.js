const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const S=__dirname,D=16,F=30,b=await chromium.launch({args:['--allow-file-access-from-files']});
const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','png','-r',''+F,'-i','-','-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-shortest','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','15','-preset','slow','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','128k','-movflags','+faststart',process.argv[2]],{stdio:['pipe','inherit','inherit']});
const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+S+'/b/page.html');
await p.evaluate(()=>Promise.all([document.fonts.ready,...[...document.images].map(i=>i.decode())]));
for(let i=0;i<D*F;i++){await p.evaluate(t=>seek(t),i/F);const x=await p.screenshot();if(!ff.stdin.write(x))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close()})()
