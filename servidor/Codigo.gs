/**
 * Ruta InVerso - servidor en Google Sheets.
 * Instalar: Extensiones > Apps Script, pegar este archivo, ejecutar "instalar" una vez
 * e implementar como Aplicacion web (Ejecutar como: yo / Acceso: cualquier persona).
 */
const CFG = {
  TZ: 'America/Argentina/Buenos_Aires',
  GRACIA_H: 2,           // una posta terminada hasta 2 h despues de medianoche cuenta a tiempo
  FALTA: 10,             // resta por dia sin posta a tiempo
  PERFECTA: 20
};
const HOJAS = {
  Grupos: ['codigo', 'nombre', 'clave_maestro'],       // la clave abre maestros.html: menu > Claves de maestros
  Trimestres: ['id', 'nombre', 'inicio', 'semanas'],   // una fila por trimestre: menu > Agregar trimestre
  Alumnos: ['id', 'grupo', 'nombre', 'clave', 'alta', 'token'],
  Resultados: ['fecha_hora', 'alumno', 'grupo', 'nombre', 'trimestre', 'leccion', 'posta', 'aciertos', 'puntos', 'a_tiempo', 'falladas']
};

// ---------- instalacion y menu ----------
function onOpen() {
  SpreadsheetApp.getUi().createMenu('Ruta InVerso')
    .addItem('Actualizar resumen', 'resumen').addItem('Claves de maestros', 'claves').addItem('Agregar trimestre', 'agregarTrimestre').addItem('Instalar hojas', 'instalar').addToUi();
}
function instalar() {
  const ss = SpreadsheetApp.getActive();
  Object.keys(HOJAS).forEach(n => {
    const h = ss.getSheetByName(n) || ss.insertSheet(n);
    if (h.getLastRow() === 0) {
      h.getRange(1, 1, 1, HOJAS[n].length).setValues([HOJAS[n]]).setFontWeight('bold');
      h.setFrozenRows(1);
    }
  });
  if (filas_('Trimestres').length === 0) agregar_('Trimestres', ['2027t1', 'Primer trimestre de 2027', '2026-12-26', 13]);
  if (filas_('Grupos').length === 0) agregar_('Grupos', ['CLASE1', 'Mi clase']);
  const p = PropertiesService.getScriptProperties();
  if (!p.getProperty('SAL')) p.setProperty('SAL', Utilities.getUuid());
}

// crea la clave de cada grupo que no la tenga y las muestra. Para cambiar una: borrar la celda y repetir.
function claves() {
  const h = hoja_('Grupos'), c = h.getRange(1, 3), ui = SpreadsheetApp.getUi(), cab = c.getDisplayValues()[0][0].trim();
  if (cab && cab !== 'clave_maestro') { ui.alert('La columna C de Grupos está ocupada', 'Pasá "' + cab + '" a otra columna y volvé a intentar.', ui.ButtonSet.OK); return; }
  c.setValue('clave_maestro').setFontWeight('bold');
  const l = filas_('Grupos').map(g => {
    if (g.clave_maestro.trim().length < 8) {
      const u = Utilities.getUuid().replace(/-/g, '').toUpperCase(); g.clave_maestro = u.slice(0, 5) + '-' + u.slice(5, 10);
      h.getRange(g._fila, 3).setNumberFormat('@').setValue(g.clave_maestro);
    }
    return g.codigo + ':  ' + g.clave_maestro;
  });
  ui.alert('Claves de maestros', l.join('\n') + '\n\nPasalas solo a los maestros de cada grupo.', ui.ButtonSet.OK);
}

function agregarTrimestre() {
  const t = trimestres_(), u = t[t.length - 1], m = u.id.match(/^(\d{4})t([1-4])$/), q = Number(m[2]) % 4 + 1, a = Number(m[1]) + (q === 1 ? 1 : 0);
  const n = [a + 't' + q, ['Primer', 'Segundo', 'Tercer', 'Cuarto'][q - 1] + ' trimestre de ' + a, sumar_(u.inicio, 7 * u.semanas), 13];
  const ui = SpreadsheetApp.getUi();
  if (ui.alert('Agregar ' + n[1], 'Empieza el ' + n[2] + ' con ' + n[3] + ' lecciones. Nadie pierde su usuario ni su racha.', ui.ButtonSet.OK_CANCEL) === ui.Button.OK) agregar_('Trimestres', n);
}

// ---------- acceso a hojas (todo como texto, para que Sheets no convierta fechas ni formulas) ----------
function hoja_(n) { return SpreadsheetApp.getActive().getSheetByName(n); }
function filas_(n) {
  const h = hoja_(n), u = h.getLastRow(), c = HOJAS[n];
  if (u < 2) return [];
  return h.getRange(2, 1, u - 1, c.length).getDisplayValues().map((f, i) => {
    const o = { _fila: i + 2 }; c.forEach((k, j) => o[k] = f[j]); return o;
  }).filter(o => o[c[0]] !== '');
}
function agregar_(n, v) {
  const h = hoja_(n);
  h.getRange(h.getLastRow() + 1, 1, 1, v.length).setNumberFormat('@').setValues([v.map(String)]);
}

// ---------- fechas ----------
function dia_(ms) { return Utilities.formatDate(new Date(ms), CFG.TZ, 'yyyy-MM-dd'); }
function num_(s) { return Math.round(Date.parse(s + 'T00:00:00Z') / 864e5); }
function sumar_(s, n) { return new Date((num_(s) + n) * 864e5).toISOString().slice(0, 10); }
function iso_(s) { const m = String(s).trim().match(/^(\d{1,2})\/(\d{1,2})\/(\d{4})$/); return m ? m[3] + '-' + m[2].padStart(2, '0') + '-' + m[1].padStart(2, '0') : String(s).trim(); }
function trimestres_() {
  return filas_('Trimestres').map(t => ({ id: t.id.trim(), nombre: t.nombre, inicio: iso_(t.inicio), semanas: Number(t.semanas) || 13 })).sort((a, b) => a.inicio < b.inicio ? -1 : 1);
}
// todas las semanas de todos los trimestres, en orden: {t, n, ini}
function semanas_() { const w = []; trimestres_().forEach(t => { for (let n = 1; n <= t.semanas; n++) w.push({ t: t.id, n: n, ini: sumar_(t.inicio, 7 * (n - 1)) }); }); return w; }
function actual_(W, hoy) { let k = 0; W.forEach((w, j) => { if (w.ini <= hoy) k = j; }); return k; }

// ---------- web ----------
function doGet() { return salida_({ ok: true, servicio: 'Ruta InVerso', hoy: dia_(Date.now()), trimestres: trimestres_() }); }
function doPost(e) {
  try {
    const d = JSON.parse(e.postData.contents);
    if (d.a === 'entrar') return salida_(conCerrojo_(() => entrar_(d)));
    if (d.a === 'estado') return salida_(estado_(quien_(d.token)));
    if (d.a === 'posta') return salida_(conCerrojo_(() => posta_(d)));
    if (d.a === 'maestro') return salida_(maestro_(d));
    throw new Error('Pedido desconocido');
  } catch (x) {
    return salida_({ ok: false, error: String(x.message || x) });
  }
}
function salida_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function conCerrojo_(f) { const l = LockService.getScriptLock(); l.waitLock(20000); try { return f(); } finally { SpreadsheetApp.flush(); l.releaseLock(); } }

function limpio_(s) { return String(s || '').replace(/[^\p{L}\p{N} .'-]/gu, '').replace(/^[\s=+\-@.']+/, '').replace(/\s+/g, ' ').trim().slice(0, 24); }
function clave_(s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
function hash_(id, pin) {
  const sal = PropertiesService.getScriptProperties().getProperty('SAL');
  return Utilities.base64Encode(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, id + ':' + pin + ':' + sal));
}
function quien_(token) {
  const a = token && filas_('Alumnos').find(x => x.token === String(token));
  if (!a) throw new Error('SESION');
  return a;
}

function entrar_(d) {
  const cod = String(d.grupo || '').trim().toUpperCase(), nom = limpio_(d.nombre), pin = String(d.pin || '');
  if (!filas_('Grupos').some(g => g.codigo.trim().toUpperCase() === cod)) throw new Error('No existe un grupo con ese código.');
  if (nom.length < 2) throw new Error('Escribí un nombre o apodo de al menos 2 letras.');
  if (!/^\d{4}$/.test(pin)) throw new Error('El PIN tiene que ser de 4 números.');
  const cache = CacheService.getScriptCache(), k = 'f' + Utilities.base64Encode(cod + clave_(nom), Utilities.Charset.UTF_8), fallas = Number(cache.get(k) || 0);
  if (fallas >= 5) throw new Error('Demasiados intentos. Probá de nuevo en 15 minutos.');
  let a = filas_('Alumnos').find(x => x.grupo === cod && clave_(x.nombre) === clave_(nom));
  if (a && !a.clave) { // el docente borro la clave: se toma el PIN nuevo
    a.clave = hash_(a.id, pin); hoja_('Alumnos').getRange(a._fila, 4).setNumberFormat('@').setValue(a.clave);
  }
  if (a && a.clave !== hash_(a.id, pin)) {
    cache.put(k, String(fallas + 1), 900);
    throw new Error('Ese nombre ya está en uso y el PIN no coincide. Si sos nuevo, elegí otro apodo.');
  }
  if (!a) {
    const id = Utilities.getUuid().slice(0, 8);
    a = { id: id, grupo: cod, nombre: nom, alta: dia_(Date.now()), token: Utilities.getUuid() };
    agregar_('Alumnos', [id, cod, nom, hash_(id, pin), a.alta, a.token]);
  }
  return Object.assign({ token: a.token }, estado_(a));
}

function posta_(d) {
  const a = quien_(d.token), t = String(d.t), w = semanas_().find(x => x.t === t && x.n === Number(d.n)), n = Number(d.n), i = Number(d.i), ok = Number(d.ok), base = Math.floor(Number(d.base));
  const tope = 125;      // domingo (posta 1): marcar el texto, 100 fijos y sin preguntas; viernes y desafio: hasta 125 y 120
  if (!trimestres_().some(x => x.id === t)) throw new Error('TRIMESTRE'); // falta la fila en la hoja Trimestres: el celular guarda y reintenta
  if (!(w && Number.isInteger(i) && i >= 0 && i <= 7)) throw new Error('Posta inválida');
  if (!(Number.isInteger(ok) && ok >= 0 && ok <= 7 && base >= 0 && base <= tope && base >= ok * 10)) throw new Error('Puntaje inválido');
  const ahora = Date.now(), f = sumar_(w.ini, i);
  if (dia_(ahora) < f) throw new Error('ADELANTADA');
  if (!filas_('Resultados').some(r => r.alumno === a.id && r.trimestre === t && Number(r.leccion) === n && Number(r.posta) === i)) {
    const aTiempo = i === 7 || dia_(ahora - CFG.GRACIA_H * 36e5) <= f;
    const pts = aTiempo ? base + (ok === 7 ? CFG.PERFECTA : 0) : Math.floor(base / 2);
    const fall = (Array.isArray(d.fall) ? d.fall : []).filter(x => /^[0-5]\.[0-6]$/.test(x)).slice(0, 7).join(' ');
    agregar_('Resultados', [Utilities.formatDate(new Date(ahora), CFG.TZ, 'yyyy-MM-dd HH:mm'), a.id, a.grupo, a.nombre, t, n, i, ok, pts, aTiempo ? 'si' : 'no', fall]);
  }
  return estado_(a);
}

// ---------- puntajes ----------
function porAlumno_(res) { const m = {}; res.forEach(r => { (m[r.alumno] = m[r.alumno] || {})[r.trimestre + '-' + r.leccion + '-' + r.posta] = r; }); return m; }
function puntosSemana_(dias, alta, w, hoy) {
  let p = 0, faltas = 0;
  for (let i = 0; i < 8; i++) {
    const r = dias[w.t + '-' + w.n + '-' + i], f = sumar_(w.ini, i);
    if (r) p += Number(r.puntos);
    if (i < 7 && f >= alta && f < hoy && !(r && r.a_tiempo === 'si')) faltas++;
  }
  return Math.max(0, p - faltas * CFG.FALTA);
}
// la racha sigue de largo de un trimestre al otro
function racha_(dias, W, hoy) {
  const on = {}; W.forEach(w => { for (let i = 0; i < 7; i++) { const r = dias[w.t + '-' + w.n + '-' + i]; if (r && r.a_tiempo === 'si') on[sumar_(w.ini, i)] = 1; } });
  let f = on[hoy] ? hoy : sumar_(hoy, -1), c = 0;
  while (on[f]) { c++; f = sumar_(f, -1); }
  return c;
}
function estado_(a) {
  const ms = Date.now(), hoy = dia_(ms), W = semanas_(), k = actual_(W, hoy), w = W[k];
  const gente = filas_('Alumnos').filter(x => x.grupo === a.grupo), ids = {}; gente.forEach(x => ids[x.id] = 1);
  const todos = porAlumno_(filas_('Resultados').filter(r => ids[r.alumno])), r = {};
  gente.forEach(x => r[x.id] = racha_(todos[x.id] || {}, W, hoy));
  const tabla = ss => gente.map(x => ({ n: x.nombre, p: ss.reduce((s, y) => s + puntosSemana_(todos[x.id] || {}, x.alta, y, hoy), 0), r: r[x.id], me: x.id === a.id }))
    .sort((x, y) => y.p - x.p || y.r - x.r || x.n.localeCompare(y.n));
  const previo = W.slice(0, k).filter(x => x.t !== w.t).pop();
  const mios = todos[a.id] || {}, days = {};
  Object.keys(mios).forEach(q => days[q] = { on: mios[q].a_tiempo === 'si', ok: Number(mios[q].aciertos), pts: Number(mios[q].puntos) });
  const g = filas_('Grupos').find(x => x.codigo.trim().toUpperCase() === a.grupo);
  return {
    ok: true, ms: ms, nombre: a.nombre, grupo: g ? g.nombre : a.grupo, alta: a.alta, days: days,
    actual: tabla([w]),
    pasada: k > 0 ? tabla([W[k - 1]]) : null,
    trimestre: tabla(W.slice(0, k + 1).filter(x => x.t === w.t)),
    anterior: previo ? tabla(W.filter(x => x.t === previo.t)) : null
  };
}

// ---------- panel de maestros: solo lectura, un grupo, sin PIN ni sesiones de los chicos ----------
function maestro_(d) {
  const cod = String(d.grupo || '').trim().toUpperCase(), cl = String(d.clave || '').trim().toUpperCase();
  const g = filas_('Grupos').find(x => x.codigo.trim().toUpperCase() === cod), real = g ? g.clave_maestro.trim().toUpperCase() : '';
  if (real.length < 8 || cl !== real) throw new Error('CLAVE');
  const ms = Date.now(), hoy = dia_(ms), T = trimestres_(), W = semanas_(), k = actual_(W, hoy);
  const t = T.some(x => x.id === d.t) ? d.t : W[k].t, V = W.slice(0, k + 1).filter(x => x.t === t && x.ini <= hoy);
  const gente = filas_('Alumnos').filter(x => x.grupo === cod), ids = {}; gente.forEach(x => ids[x.id] = 1);
  const res = filas_('Resultados').filter(r => ids[r.alumno]), m = porAlumno_(res), ult = {};
  res.forEach(r => { if (!(ult[r.alumno] >= r.fecha_hora)) ult[r.alumno] = r.fecha_hora; });
  return {
    ok: true, hoy: hoy, grupo: g.nombre, t: t, trimestres: T.filter(x => x.inicio <= hoy || x.id === t),
    alumnos: gente.map(a => ({ id: a.id, n: a.nombre, alta: a.alta, racha: racha_(m[a.id] || {}, W, hoy), ult: ult[a.id] || '', sem: V.map(w => puntosSemana_(m[a.id] || {}, a.alta, w, hoy)) })),
    res: res.filter(r => r.trimestre === t).map(r => [r.alumno, Number(r.leccion), Number(r.posta), Number(r.aciertos), Number(r.puntos), r.a_tiempo === 'si' ? 1 : 0, r.falladas])
  };
}

// ---------- resumen para el docente ----------
function resumen() {
  const ss = SpreadsheetApp.getActive(), hoy = dia_(Date.now()), W = semanas_(), k = actual_(W, hoy), t = W[k].t, V = W.slice(0, k + 1).filter(x => x.t === t);
  const todos = filas_('Resultados'), res = todos.filter(r => r.trimestre === t), m = porAlumno_(todos);
  const cab = ['Grupo', 'Nombre', 'Racha', 'Trimestre'].concat(V.map(w => 'L' + w.n), ['Postas hechas', 'Última actividad']);
  const f = filas_('Alumnos').map(a => {
    const d = m[a.id] || {}, s = V.map(w => puntosSemana_(d, a.alta, w, hoy)), v = Object.keys(d).map(q => d[q]);
    return [a.grupo, a.nombre, racha_(d, W, hoy), s.reduce((x, y) => x + y, 0)].concat(s, [v.filter(r => r.trimestre === t).length, v.map(r => r.fecha_hora).sort().pop() || 'sin jugar']);
  }).sort((x, y) => x[0] < y[0] ? -1 : x[0] > y[0] ? 1 : y[3] - x[3]);
  poner_(ss, 'Resumen ' + t, [cab].concat(f)); // una hoja por trimestre: las anteriores quedan de archivo
  const c = {}; res.forEach(r => r.falladas.split(' ').filter(String).forEach(q => { const k = r.leccion + '|' + q; c[k] = (c[k] || 0) + 1; }));
  const DIAS = ['Sábado', 'Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes']; // el domingo no tiene preguntas
  poner_(ss, 'Dificiles ' + t, [['Lección', 'Día', 'Pregunta n.º', 'Veces fallada']].concat(
    Object.keys(c).sort((x, y) => c[y] - c[x]).slice(0, 50).map(k => { const p = k.split('|'), q = p[1].split('.'); return [Number(p[0]), DIAS[q[0]], Number(q[1]) + 1, c[k]]; })));
}
function poner_(ss, n, v) {
  const h = ss.getSheetByName(n) || ss.insertSheet(n); h.clearContents();
  h.getRange(1, 1, v.length, v[0].length).setValues(v); h.getRange(1, 1, 1, v[0].length).setFontWeight('bold'); h.setFrozenRows(1);
}
