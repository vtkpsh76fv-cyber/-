// node basaber_oplata.js кіріс.jpg шығыс.jpg [фото_y_ығысуы px] — төлем тәсілдері, история 9:16
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const [,,inp,out,dy='0']=process.argv,D=__dirname;
const u=(f,m)=>`data:${m};base64,`+fs.readFileSync(f).toString('base64');
const F=n=>`@font-face{font-family:M;font-weight:${n[1]};src:url(${u(path.join(D,'../../montazh-pro/fonts/Montserrat-'+n[0]+'.ttf'),'font/ttf')})}`;
const hal=fs.readFileSync(path.join(D,'basaber_logo/halyk.svg'),'utf8').replace(/<svg width="165" height="58" viewBox="0 0 165 58"/,'<svg width="78" height="78" viewBox="-1 5.4 45 45"');
const kas=`<img src="${u(path.join(D,'basaber_logo/kaspi.png'),'image/png')}">`;
const row=(l,a,b)=>`<div class=r><div class=l>${l}</div><div class=n>${a} <span>${b}</span></div><div class=p>Без&nbsp;%</div></div>`;
const html=`<style>${[['Medium',500],['Bold',700],['ExtraBold',800],['Black',900]].map(F).join('')}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:M;color:#17171a;background:#fff}
.ph{position:absolute;left:0;top:${dy}px;width:1080px}
.s{position:absolute;left:0;right:0;top:1226px;bottom:0;background:#fff;border-radius:64px 64px 0 0;padding:58px 64px 0;box-shadow:0 -18px 50px rgba(0,0,0,.22)}
h1{font-weight:800;font-size:58px;letter-spacing:-1.5px;margin-bottom:22px}
.r{display:flex;align-items:center;height:134px;border-top:2px solid #ececef}
.l{width:92px;height:92px;border-radius:24px;overflow:hidden;display:flex;align-items:center;justify-content:center;border:2px solid #ececef;flex:none}
.l img{width:100%;height:100%;display:block}
.n{flex:1;padding-left:30px;font-weight:700;font-size:44px;letter-spacing:-.5px}
.p{font-weight:900;font-size:46px;color:#e21424;letter-spacing:-.5px}</style>
<img class=ph src="${u(inp,'image/jpeg')}"><div class=s><h1>Способы оплаты</h1>
${row(kas,'Kaspi','Red')}${row(kas,'Kaspi','Рассрочка')}${row(hal,'Halyk','Bank')}</div>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.setContent(html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
await p.screenshot({path:out,type:'jpeg',quality:96});await b.close()})();
