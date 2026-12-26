// node basaber_oplata.js кіріс.jpg шығыс.jpg [қию ортасы 0..1] [панель_y px | full] — төлем тәсілдері, история 9:16
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,inp,out,cx='0.5',py='1080']=process.argv,D=__dirname;
const u=(f,m)=>`data:${m};base64,`+fs.readFileSync(f).toString('base64');
const F=n=>`@font-face{font-family:M;font-weight:${n[1]};src:url(${u(path.join(D,'../../montazh-pro/fonts/Montserrat-'+n[0]+'.ttf'),'font/ttf')})}`;
const hal=fs.readFileSync(path.join(D,'basaber_logo/halyk.svg'),'utf8').replace(/<svg width="165" height="58" viewBox="0 0 165 58"/,'<svg width="78" height="78" viewBox="-1 5.4 45 45"');
const kas=`<img src="${u(path.join(D,'basaber_logo/kaspi.png'),'image/png')}">`;
const row=(l,a,b)=>`<div class=r><div class=l>${l}</div><div class=n>${a} <span>${b}</span></div></div>`;
const html=`<style>${[['Medium',500],['Bold',700],['ExtraBold',800],['Black',900]].map(F).join('')}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:M;color:#17171a;background:#fff}
.ph{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover;object-position:${cx*100}% 50%}
.s{position:absolute;left:70px;right:70px;top:${parseInt(py)||0}px;background:rgba(18,18,22,.36);backdrop-filter:blur(1.5px);border:2px solid rgba(255,255,255,.38);border-radius:52px;padding:40px 48px 44px;color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.55)}
h1{font-weight:800;font-size:50px;letter-spacing:-1px;margin-bottom:16px}
.r{display:flex;align-items:center;height:106px}
.l{width:80px;height:80px;border-radius:21px;overflow:hidden;display:flex;align-items:center;justify-content:center;background:#fff;flex:none}
.l img{width:100%;height:100%;display:block}.l svg{width:68px;height:68px}
.n{padding-left:28px;font-weight:700;font-size:44px;letter-spacing:-.5px}
.z{margin-top:22px;border-top:2px solid rgba(255,255,255,.4);padding-top:30px;text-align:center;font-weight:900;font-size:62px;letter-spacing:-1.5px;white-space:nowrap}
${py==='full'?`.s{left:0;right:0;top:0;height:1920px;border:0;border-radius:0;padding:270px 84px 0;background:rgba(18,18,22,.46);backdrop-filter:blur(1px)}
h1{font-size:98px;line-height:1.08;letter-spacing:-3px;margin-bottom:64px}
.r{height:226px;border-top:2px solid rgba(255,255,255,.35)}.l{width:142px;height:142px;border-radius:36px}.l svg{width:120px;height:120px}
.n{font-size:70px;padding-left:44px;letter-spacing:-1.5px}
.z{margin-top:0;padding-top:58px;font-size:112px;line-height:1.12;letter-spacing:-3px;text-align:left}`:''}</style>
<img class=ph src="${u(inp,'image/jpeg')}"><div class=s><h1>Способы${py==='full'?'<br>':' '}оплаты</h1>
${row(kas,'Kaspi','Red')}${row(kas,'Kaspi','Рассрочка')}${row(hal,'Halyk','Bank')}<div class=z>Без %${py==='full'?'<br>':' '}без переплат</div></div>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
await p.screenshot({path:out,type:'jpeg',quality:96});await b.close()})();
