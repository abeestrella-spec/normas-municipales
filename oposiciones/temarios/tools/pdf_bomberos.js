// Recibe por la entrada estándar [{html, pie}] y escribe un PDF junto a cada HTML.
const { chromium } = require('playwright');
(async () => {
  const trabajos = JSON.parse(require('fs').readFileSync(0, 'utf8'));
  const navegador = await chromium.launch();
  const pagina = await navegador.newPage();
  for (const { html, pie } of trabajos) {
    await pagina.goto('file://' + html);
    await pagina.pdf({
      path: html.replace('.html', '.pdf'), format: 'A4', printBackground: true, displayHeaderFooter: true,
      headerTemplate: '<span></span>',
      footerTemplate: `<div style="font-size:9px;width:100%;text-align:center;color:#666">${pie} · pág. <span class="pageNumber"></span> de <span class="totalPages"></span></div>`,
      margin: { top: '20mm', bottom: '20mm', left: '24mm', right: '20mm' },
    });
  }
  await navegador.close();
})();
