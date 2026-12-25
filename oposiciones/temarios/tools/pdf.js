const {chromium}=require('playwright');
const N={'sacyl-aux':'Sacyl Auxiliar','sacyl-adm':'Sacyl Administrativo','jcyl-aux':'Junta Auxiliar','ayto-aux':'Ayto. Salamanca Auxiliar','pl-ayto':'Policía Local Salamanca','sec-dibujo':'Secundaria Dibujo'};
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const f of process.argv.slice(2)){const m=f.match(/([a-z]+-[a-z]+)-tema(\d+)\.html$/);const lab=m?`Tema ${+m[2]} · ${N[m[1]]||m[1]}`:f.split('/').pop().replace('.html','');
await p.goto('file://'+f);await p.pdf({path:f.replace('.html','.pdf'),format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:`<div style="font-size:9px;width:100%;text-align:center;color:#666">${lab} · pág. <span class="pageNumber"></span> de <span class="totalPages"></span></div>`,margin:{top:'20mm',bottom:'20mm',left:'24mm',right:'20mm'}});}
await b.close()})();
