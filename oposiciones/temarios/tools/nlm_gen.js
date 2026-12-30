// Funciones para pegar en la pestaña del cuaderno de NotebookLM (javascript_tool).
// genOne('Oposiciones Audio 011') genera un audio con una sola fuente; mapAll() devuelve [título, duración, fuente].
window.sl=ms=>new Promise(r=>setTimeout(r,ms));
window.dlg=t=>{const ds=[...document.querySelectorAll('.cdk-overlay-pane')].filter(x=>x.innerText.includes(t));return ds[ds.length-1]};
window.lab=c=>{let e=c;for(let k=0;k<8&&e;k++){e=e.parentElement;if(e&&/Oposiciones Audio \d+/.test(e.innerText)&&!/Seleccionar todo/.test(e.innerText))return e.innerText.match(/Oposiciones Audio \d+/)[0]}return '?'};
window.audBtn=()=>[...document.querySelectorAll('button,[role=button]')].find(e=>e.getAttribute('aria-label')==='Resumen de audio');
window.PROMPT='Explica el tema completo de esta fuente, apartado por apartado, sin saltarte ninguno, para una opositora a Auxiliar Administrativo. Dedica varios minutos a cada apartado y pon dos ejemplos resueltos por apartado. Duración objetivo: 25 a 30 minutos. Señala las trampas típicas del examen, los plazos y cifras que se preguntan y termina con un repaso de las ideas clave.';
window.genOne=async(name)=>{
 if(!dlg('Personalizar resumen de audio')){audBtn().click(); await sl(2500);}
 let D=dlg('Personalizar resumen de audio'); if(!D) return 'nodlg';
 [...D.querySelectorAll('button')].find(b=>/fuentes?$/.test(b.innerText.trim())).click(); await sl(1500);
 D=dlg('Seleccionar todo'); let cbs=[...D.querySelectorAll('input[type=checkbox]')];
 if(cbs[0].checked){cbs[0].click(); await sl(500);}
 cbs=[...D.querySelectorAll('input[type=checkbox]')];
 const t=cbs.slice(1).find(c=>lab(c)===name); if(!t) return 'nosrc '+cbs.slice(1).map(lab).join(',');
 t.click(); await sl(500);
 const on=cbs.slice(1).filter(c=>c.checked).map(lab); if(on.length!==1||on[0]!==name) return 'badsel '+on;
 [...D.querySelectorAll('button')].find(b=>b.innerText.trim()==='Confirmar').click(); await sl(1500);
 D=dlg('Personalizar resumen de audio'); const ta=D.querySelector('textarea');
 Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set.call(ta,PROMPT); ta.dispatchEvent(new Event('input',{bubbles:true})); await sl(500);
 [...D.querySelectorAll('button')].find(b=>b.innerText.trim()==='Generar ahora').click(); await sl(4000);
 return name+' ok';
};
window.genRange=(a,b)=>{window.gl=[];(async()=>{for(let i=a;i<=b;i++){const n='Oposiciones Audio '+String(i).padStart(3,'0');try{gl.push(await genOne(n))}catch(e){gl.push('err '+n+' '+e)}await sl(3000)}gl.push('done')})();return 'started'};
window.audItems=()=>[...document.querySelectorAll('button[aria-label="Más"]')].map(b=>{let e=b;for(let k=0;k<5;k++){e=e.parentElement;if(/\d+:\d+ · En profundidad/.test(e.innerText))return {b,t:e.innerText.split('\n').find(l=>l.length>8&&!/No leídos|audio_spark/.test(l)),d:(e.innerText.match(/(\d+:\d+) ·/)||[])[1]}}return null}).filter(Boolean);
window.mapAll=async()=>{const closeP=async()=>{const p=[...document.querySelectorAll('.cdk-overlay-pane')].pop();const c=p&&[...p.querySelectorAll('button')].find(b=>b.innerText.trim()==='close');if(c)c.click();await sl(800)};const out=[];const n=audItems().length;
 for(let i=0;i<n;i++){const it=audItems()[i];it.b.click();await sl(1000);[...document.querySelectorAll('.cdk-overlay-pane [role=menuitem], .cdk-overlay-pane button')].find(e=>/Ver petición/.test(e.innerText)).click();await sl(1800);const t=[...document.querySelectorAll('.cdk-overlay-pane')].pop().innerText;const k=t.lastIndexOf('Petición y fuentes');const m=t.slice(k).match(/Oposiciones Audio (\d+)/g)||[];out.push([it.t,it.d,m.join(',')]);await closeP()}
 return out};
// Variante para temas de ofimática (fuentes cortas): genOne admite un segundo argumento con la petición.
window.P2='Explica el tema completo de esta fuente, apartado por apartado, para una opositora a Auxiliar Administrativo de 54 años que no es experta en informática. En cada apartado, describe paso a paso cómo se hace en el ordenador (menús, pestañas, atajos de teclado), con dos ejemplos prácticos de oficina, y explica cómo lo preguntan en el test y qué opciones engañosas suelen poner. Duración objetivo: 25 a 30 minutos. Termina con un repaso de los atajos y conceptos clave.';
