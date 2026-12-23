// Comparador de Vatio Pyme: sube la factura, la lee con IA y enseña el ahorro con la mejor oferta para el cliente.
(() => {
const API = (document.querySelector('meta[name="vp-api"]')?.content) || 'https://vatiopyme-canales.vercel.app/api/web';
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const eur = (n, d = 2) => (isFinite(n) ? n : 0).toLocaleString('es-ES', { minimumFractionDigits: d, maximumFractionDigits: d }) + ' €';
const num = v => { const x = parseFloat(String(v ?? '').replace(',', '.')); return isFinite(x) ? x : 0; };
const ICON_UP = '<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 16V4M7 9l5-5 5 5"/><path d="M4 16v3a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-3"/></svg>';
const ICON_OK = '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
const LOCK = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" style="flex:0 0 16px;margin-top:2px"><rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>';

async function post(body) {
  const r = await fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  let j = {}; try { j = await r.json(); } catch (e) {}
  if (!r.ok) throw new Error(j.error || 'No hemos podido conectar. Inténtalo de nuevo en un momento.');
  return j;
}
// Las fotos se reducen en el navegador para que suban rápido; los PDF van tal cual (hasta 3 MB).
async function prepara(f) {
  if (f.type === 'application/pdf' || /\.pdf$/i.test(f.name)) {
    if (f.size > 3_000_000) throw new Error('El PDF pesa más de 3 MB. Haz una foto de la factura o sube un PDF más ligero.');
    return await new Promise((ok, ko) => { const r = new FileReader(); r.onload = () => ok(String(r.result).replace(/^data:[^;]*;/, 'data:application/pdf;')); r.onerror = ko; r.readAsDataURL(f); });
  }
  if (!/^image\//.test(f.type)) throw new Error('Sube la factura en PDF o como foto (JPG, PNG).');
  const bm = await createImageBitmap(f), s = Math.min(1, 2000 / Math.max(bm.width, bm.height));
  const c = document.createElement('canvas'); c.width = Math.round(bm.width * s); c.height = Math.round(bm.height * s);
  c.getContext('2d').drawImage(bm, 0, 0, c.width, c.height); return c.toDataURL('image/jpeg', 0.82);
}

function mount(root) {
  let imgs = [], datos = null, res = null, tipo = root.dataset.origen === 'gas' ? 'gas' : 'luz';
  const origen = root.dataset.origen || 'web';
  const set = html => { root.innerHTML = html; };
  const track = (ev, p) => { try { window.dataLayer?.push({ event: ev, ...p }); window.gtag?.('event', ev, p); } catch (e) {} };

  function inicio(err) {
    const gas = tipo === 'gas';
    set(`<div class="cmp-h"><h3>¿Cuánto puedes ahorrar?</h3><small>Gratis · ${gas ? 'en el día' : '1 minuto'}</small></div>
      <div class="seg" role="tablist"><button role="tab" data-t="luz" aria-selected="${!gas}">Luz</button><button role="tab" data-t="gas" aria-selected="${gas}">Gas</button></div>
      <label class="drop" tabindex="0"><input type="file" accept="application/pdf,image/*" multiple hidden>
        <span class="ic">${ICON_UP}</span><b>Sube tu última factura de ${gas ? 'gas' : 'luz'}</b><span>${gas ? 'PDF o foto. Un especialista la estudia y te llama con tu ahorro.' : 'PDF o foto con el móvil. Si tiene varias páginas, súbelas todas.'}</span></label>
      ${err ? `<div class="msg err">${esc(err)}</div>` : ''}
      <div class="alt"><span>¿No la tienes a mano?</span><button class="linkbtn" data-llamar>Prefiero que me llaméis</button></div>
      <p class="priv">${LOCK}<span>VATIO PYME SL usa tu factura para calcular tu ahorro. La lee un sistema automático y guardamos el cálculo sin tu nombre ni tu dirección. <a href="/privacidad/" target="_blank">Cómo tratamos tus datos</a></span></p>`);
    const inp = root.querySelector('input[type=file]'), drop = root.querySelector('.drop');
    inp.addEventListener('change', () => subir([...inp.files]));
    drop.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); inp.click(); } });
    ['dragenter', 'dragover'].forEach(t => drop.addEventListener(t, e => { e.preventDefault(); drop.classList.add('over'); }));
    ['dragleave', 'drop'].forEach(t => drop.addEventListener(t, e => { e.preventDefault(); drop.classList.remove('over'); }));
    drop.addEventListener('drop', e => subir([...e.dataTransfer.files]));
    root.querySelector('[data-llamar]').addEventListener('click', () => contacto(null));
    root.querySelectorAll('[data-t]').forEach(b => b.addEventListener('click', () => { tipo = b.dataset.t; inicio(); }));
  }

  let registro = ''; // comparativa anotada en el servidor, para enlazarla con la solicitud
  async function subir(files) {
    if (!files.length) return;
    if (tipo === 'gas') { try { imgs = []; for (const f of files.slice(0, 4)) imgs.push(await prepara(f)); track('factura_gas_subida', { origen });
      return contacto(null, 'Hemos recibido tu factura de gas. Déjanos tu teléfono y un especialista te llama hoy mismo con la mejor oferta para tu consumo.'); } catch (e) { return inicio(e.message); } }
    const pasos = ['Subiendo tu factura', 'Leyendo potencias y consumos', 'Comparando con las tarifas de hoy', 'Preparando tu ahorro'];
    set(`<div class="cmp-h"><h3>Estamos estudiando tu factura</h3><small>Unos segundos</small></div><ul class="steps-load">${pasos.map(p => `<li><i></i>${p}</li>`).join('')}</ul>
      <p class="note">Lo hace nuestro sistema con los precios actualizados de las comercializadoras con las que trabajamos.</p>`);
    const lis = [...root.querySelectorAll('.steps-load li')]; let k = 0;
    const avanza = () => { lis.forEach((li, i) => { li.className = i < k ? 'ok' : i === k ? 'on' : ''; }); };
    avanza(); const t = setInterval(() => { if (k < lis.length - 1) { k++; avanza(); } }, 4200);
    try {
      imgs = []; for (const f of files.slice(0, 4)) imgs.push(await prepara(f));
      if (imgs.reduce((a, d) => a + d.length, 0) > 4_200_000) throw new Error('Los archivos pesan demasiado. Sube menos páginas o fotos más ligeras.');
      track('factura_subida', { origen });
      const j = await post({ accion: 'leer', imagenes: imgs });
      clearInterval(t); k = lis.length; avanza();
      datos = j.datos; res = j.resultado; registro = j.registro || ''; setTimeout(resultado, 450);
    } catch (e) { clearInterval(t); inicio(e.message); }
  }

  function resultado() {
    if (!res.ok) {
      if (res.motivo === 'faltan' || res.motivo === 'sin_productos') return revisar('No hemos podido leer todos los datos de tu factura. Revísalos o complétalos y calculamos al momento.');
      // El servidor no ha podido confirmar las cifras: no se enseña ninguna.
      if (res.motivo === 'control') { track('sin_comprobar', { origen });
        return contacto(null, 'Tu factura necesita que la revise un asesor antes de darte una cifra exacta. Déjanos tu teléfono y te llamamos con el estudio, sin compromiso.'); }
      track('sin_ahorro', { origen });
      return contacto(null, `Tu factura ya tiene un buen precio con las tarifas estándar de hoy. Aun así, muchas empresas ahorran ajustando la potencia o con precios a medida: déjanos tu teléfono y un asesor lo revisa a mano, sin compromiso.`);
    }
    track('ahorro_mostrado', { origen, ahorro_anual: res.ahorroAnual, pct: res.pct });
    const cia = res.comercializadora || 'Vatio Pyme', ini = cia.replace(/[^A-Za-zÁÉÍÓÚÑ]/g, '').slice(0, 2).toUpperCase();
    set(`<div class="cmp-h"><h3>Tu ahorro con Vatio Pyme</h3><small>${esc(res.tarifa)} · ${res.dias} días</small></div>
      <div class="res-top"><div class="res-box"><small>Hoy pagas${res.actual ? ' con ' + esc(res.actual) : ''}</small><b>${eur(res.hoy)}</b></div>
        <div class="res-box new"><small>Con nosotros pagarías</small><b>${eur(res.pagaria)}</b></div></div>
      <div class="saving"><small>Ahorro estimado al año</small><span class="big">${eur(Math.max(res.ahorroAnual, 0), 0)}</span>
        <span class="pill">−${String(res.pct.toFixed(1)).replace('.', ',')} % en esta factura · ${eur(res.ahorro)}</span></div>
      <div class="with"><span class="lg">${esc(ini)}</span><div><b>${esc(cia)}</b><small>${esc(res.producto)}</small></div></div>
      <div class="tags">${[res.tipo, res.permanencia && 'Permanencia: ' + res.permanencia, 'Sin cortes de suministro', 'Mismos contador y potencia'].filter(Boolean).map(t => `<span>${esc(t)}</span>`).join('')}</div>
      <details class="more"><summary>Ver el cálculo de tu factura</summary><table>${res.desglose.map(r => `<tr><td>${esc(r[0])}</td><td>${eur(r[1])}</td></tr>`).join('')}
        <tr><td><b>Total con ${esc(cia)}</b></td><td><b>${eur(res.pagaria)}</b></td></tr></table>
        ${res.condiciones.length ? `<p class="note">${res.condiciones.map(esc).join(' · ')}</p>` : ''}</details>
      <button class="btn btn-pri" style="width:100%" data-quiero>Quiero este ahorro</button>
      <div class="alt"><button class="linkbtn" data-rev>Revisar los datos de mi factura</button><button class="linkbtn" data-otra>Comparar otra factura</button></div>
      <p class="note">Estimación con los precios vigentes hoy y el consumo de esta factura. Te confirmamos la oferta definitiva antes de firmar nada.</p>`);
    root.querySelector('[data-quiero]').addEventListener('click', () => { track('quiero_ahorro', { origen }); contacto(res); });
    root.querySelector('[data-rev]').addEventListener('click', () => revisar());
    root.querySelector('[data-otra]').addEventListener('click', () => { imgs = []; datos = null; res = null; registro = ''; inicio(); });
    root.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }

  function revisar(aviso) {
    const d = datos || { tarifa: '2.0TD', potencia_kw: [], consumo_kwh: [] }, t = d.tarifa || '2.0TD';
    const np = t === '2.0TD' ? 2 : 6, ne = t === '2.0TD' ? 3 : 6, v = x => x ? String(x).replace('.', ',') : '';
    const camp = (n, pre, arr, lab) => Array.from({ length: n }, (_, i) => `<label>${lab} P${i + 1}<input inputmode="decimal" name="${pre}${i}" value="${esc(v(arr?.[i]))}"></label>`).join('');
    set(`<div class="cmp-h"><h3>Datos de tu factura</h3><small>Revisa y calcula</small></div>
      ${aviso ? `<div class="msg err">${esc(aviso)}</div>` : ''}
      <form class="form" novalidate>
        <label>Tarifa de acceso<select name="tarifa">${['2.0TD', '3.0TD', '6.1TD'].map(x => `<option ${x === t ? 'selected' : ''}>${x}</option>`).join('')}</select></label>
        <label>Días facturados<input inputmode="numeric" name="dias" value="${esc(v(d.dias))}"></label>
        <label class="full">Total de la factura con IVA (€)<input inputmode="decimal" name="total" value="${esc(v(d.total_factura))}"></label>
        <div class="full"><div class="mini">${camp(np, 'kw', d.potencia_kw, 'kW')}</div></div>
        <div class="full"><div class="mini">${camp(ne, 'kwh', d.consumo_kwh, 'kWh')}</div></div>
        <label>Alquiler contador (€)<input inputmode="decimal" name="alq" value="${esc(v(d.alquiler))}"></label>
        <label>Servicios añadidos (€)<input inputmode="decimal" name="serv" value="${esc(v(d.servicios_adicionales))}"></label>
        <div class="full" data-m></div>
        <button class="btn btn-pri full">Calcular mi ahorro</button>
        <div class="full alt"><button type="button" class="linkbtn" data-otra>Subir otra factura</button><button type="button" class="linkbtn" data-llamar>Prefiero que me llaméis</button></div>
      </form>`);
    const f = root.querySelector('form');
    f.tarifa.addEventListener('change', () => { datos = { ...leer(), tarifa: f.tarifa.value }; revisar(); });
    root.querySelector('[data-otra]').addEventListener('click', () => inicio());
    root.querySelector('[data-llamar]').addEventListener('click', () => contacto(null));
    function leer() { const t = f.tarifa.value, np = t === '2.0TD' ? 2 : 6, ne = t === '2.0TD' ? 3 : 6;
      return { ...(datos || {}), tarifa: t, dias: num(f.dias.value), total_factura: num(f.total.value), alquiler: num(f.alq.value), servicios_adicionales: num(f.serv.value),
        potencia_kw: Array.from({ length: np }, (_, i) => num(f['kw' + i]?.value)), consumo_kwh: Array.from({ length: ne }, (_, i) => num(f['kwh' + i]?.value)) }; }
    f.addEventListener('submit', async e => { e.preventDefault(); const b = f.querySelector('.btn'); b.disabled = true; b.textContent = 'Calculando…';
      try { const j = await post({ accion: 'calcular', datos: leer(), registro }); datos = j.datos; res = j.resultado; registro = j.registro || registro;
        if (!res.ok && res.motivo === 'faltan') { f.querySelector('[data-m]').innerHTML = '<div class="msg err">Faltan datos: los días, el total con IVA, la potencia y el consumo de cada periodo.</div>'; b.disabled = false; b.textContent = 'Calcular mi ahorro'; return; }
        resultado(); }
      catch (err) { f.querySelector('[data-m]').innerHTML = `<div class="msg err">${esc(err.message)}</div>`; b.disabled = false; b.textContent = 'Calcular mi ahorro'; } });
  }

  function contacto(r, intro) {
    set(`<div class="cmp-h"><h3>${r ? 'Te lo dejamos listo' : 'Te llamamos sin compromiso'}</h3><small>${r ? 'Ahorro ' + eur(Math.max(r.ahorroAnual, 0), 0) + '/año' : 'Gratis'}</small></div>
      <p style="font-size:.95rem">${esc(intro || (r ? 'Un asesor te llama, te confirma la oferta y se encarga de todo el cambio. Tú no haces ningún trámite.' : 'Déjanos tus datos y un asesor de Vatio Pyme te llama para estudiar tu factura.'))}</p>
      <form class="form" novalidate>
        <label>Nombre y apellidos<input name="nombre" autocomplete="name" required></label>
        <label>Teléfono<input name="tel" type="tel" autocomplete="tel" inputmode="tel" required></label>
        <label>Empresa (opcional)<input name="empresa" autocomplete="organization"></label>
        <label>Email (opcional)<input name="email" type="email" autocomplete="email"></label>
        <label class="full">¿Cuándo te llamamos?<select name="horario"><option>Cuanto antes</option><option>Por la mañana</option><option>Por la tarde</option></select></label>
        <input class="hp" name="web" tabindex="-1" autocomplete="off" aria-hidden="true">
        <label class="chk full"><input type="checkbox" name="acepto"><span>He leído y acepto la <a href="/privacidad/" target="_blank">política de privacidad</a> y que Vatio Pyme me contacte para el estudio.</span></label>
        <div class="full" data-m></div>
        <button class="btn btn-pri full">${r ? 'Quiero que me llaméis' : 'Llamadme'}</button>
        ${r || datos ? '<div class="full alt"><button type="button" class="linkbtn" data-volver>← Volver</button></div>' : ''}
      </form>`);
    const f = root.querySelector('form');
    root.querySelector('[data-volver]')?.addEventListener('click', () => res?.ok ? resultado() : inicio());
    f.addEventListener('submit', async e => { e.preventDefault(); const b = f.querySelector('.btn'), m = f.querySelector('[data-m]');
      if (!f.nombre.value.trim() || f.tel.value.replace(/\D/g, '').length < 9) { m.innerHTML = '<div class="msg err">Escribe tu nombre y un teléfono de 9 cifras.</div>'; return; }
      if (!f.acepto.checked) { m.innerHTML = '<div class="msg err">Marca la casilla de privacidad para que podamos llamarte.</div>'; return; }
      b.disabled = true; b.textContent = 'Enviando…';
      try { await post({ accion: 'solicitar', datos: datos || {}, registro, imagenes: imgs, contacto: { tipo, nombre: f.nombre.value, tel: f.tel.value, empresa: f.empresa.value, email: f.email.value, horario: f.horario.value, acepto: true, web: f.web.value, mensaje: 'Origen: ' + origen } });
        track('generate_lead', { origen, con_factura: !!imgs.length });
        set(`<div class="done"><div class="ic">${ICON_OK}</div><h3>¡Recibido, ${esc(f.nombre.value.split(' ')[0])}!</h3>
          <p>Un asesor de Vatio Pyme te llamará ${f.horario.value === 'Cuanto antes' ? 'en breve' : f.horario.value.toLowerCase()} al ${esc(f.tel.value)}.${r ? ' Ten a mano tu DNI o CIF y el IBAN para dejarlo todo listo en una sola llamada.' : ''}</p></div>`); }
      catch (err) { m.innerHTML = `<div class="msg err">${esc(err.message)}</div>`; b.disabled = false; b.textContent = 'Llamadme'; } });
  }
  inicio();
}
document.querySelectorAll('[data-comparador]').forEach(mount);
})();
