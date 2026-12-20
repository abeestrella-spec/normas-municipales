const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const f of process.argv.slice(2)){await p.goto('file://'+f);await p.pdf({path:f.replace('.html','.pdf'),format:'A4',printBackground:true,displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:9px;width:100%;text-align:center;color:#666">Tema 11 · Sacyl Auxiliar · pág. <span class="pageNumber"></span> de <span class="totalPages"></span></div>',margin:{top:'20mm',bottom:'20mm',left:'24mm',right:'20mm'}});}
await b.close()})();
