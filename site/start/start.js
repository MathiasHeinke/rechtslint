// Startseite: Zahlen zählen sofort hoch, die 3D-Szene lädt erst nach dem ersten Bild.
// Ohne WebGL, bei "weniger Bewegung" und auf schwachen Geräten bleibt das Ersatzbild stehen.
const B = document.getElementById('buehne');
const ruhig = matchMedia('(prefers-reduced-motion: reduce)').matches;
const de = new Intl.NumberFormat('de-DE');
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

function zaehle(el, dauer = 1500) {
  const ziel = +el.dataset.z;
  if (ruhig || !ziel || el.dataset.fertig) return;
  el.dataset.fertig = 1;
  el.style.minWidth = el.offsetWidth + 'px';
  const t0 = performance.now();
  const schritt = t => {
    const p = Math.min(1, (t - t0) / dauer);
    el.textContent = de.format(Math.round(ziel * (1 - Math.pow(1 - p, 4))));
    if (p < 1) requestAnimationFrame(schritt);
  };
  requestAnimationFrame(schritt);
}
const seher = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { zaehle(e.target); seher.unobserve(e.target); }
}), { threshold: .5 });
document.querySelectorAll('.sek [data-z]').forEach(el => seher.observe(el));
const pultZaehlen = () => B.querySelectorAll('.werte [data-z]').forEach(el => zaehle(el, 1900));

// Ohne Szene (kein WebGL, weniger Bewegung, schwaches Gerät) führt ein tiefer Link wie /#bgb zum Regelwerk selbst
function ohneSzene() {
  pultZaehlen();
  const h = decodeURIComponent(location.hash.slice(1));
  if (/^[\w.~-]+$/.test(h) && !document.getElementById(h)) fetch('/bund/' + h + '/index.json', { method: 'HEAD' }).then(r => { if (r.ok) location.replace('/bund/' + h); }).catch(() => {});
}

function webgl() {
  try { return !!document.createElement('canvas').getContext('webgl2'); } catch { return false; }
}
const schwach = navigator.connection?.saveData || navigator.deviceMemory <= 2 || navigator.hardwareConcurrency <= 2;
const ladeBild = u => new Promise((ok, nein) => { const i = new Image(); i.onload = () => ok(i); i.onerror = nein; i.src = u; });

if (B && !ruhig && !schwach && webgl()) {
  const los = () => Promise.all([
    import('./three.min.js'),
    fetch('/start/szene.json').then(r => r.json()),
    ladeBild('/start/erde-' + (innerWidth >= 1100 ? '4k' : '2k') + '.jpg'),
  ]).then(([T, D, bild]) => szene(T, D, bild)).catch(e => { console.warn('Szene nicht geladen', e); B.classList.remove('laeuft', 'flug'); ohneSzene(); });
  'requestIdleCallback' in window ? requestIdleCallback(los, { timeout: 900 }) : setTimeout(los, 150);
} else if (B) ohneSzene();

function szene(T, D, bild) {
  const C = document.getElementById('welt'), info = document.getElementById('info'), tipp = document.getElementById('tipp'), skip = document.getElementById('skip');
  const mobil = matchMedia('(max-width: 820px)');
  const R = new T.WebGLRenderer({ canvas: C, antialias: true, powerPreference: 'high-performance' });
  R.setPixelRatio(Math.min(devicePixelRatio, mobil.matches ? 1.75 : 2));
  const S = new T.Scene();
  S.background = new T.Color(0x040405);
  const K = new T.PerspectiveCamera(40, 1, 0.003, 1400);
  const RAD = Math.PI / 180, clamp = (x, a, b) => Math.min(b, Math.max(a, x));
  const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
  const P = (lat, lon, r = 1) => {
    const ph = (90 - lat) * RAD, th = (lon + 180) * RAD;
    return new T.Vector3(-r * Math.sin(ph) * Math.cos(th), r * Math.cos(ph), r * Math.sin(ph) * Math.sin(th));
  };
  const km = D.karte;
  const ort = (x, y, r = 1) => P(km.lat0 - y / km.s, km.lon0 + x / (km.s * km.kos), r);
  const Y = new T.Vector3(0, 1, 0);

  // ---- Weltraum: Sterne, Sonne, Bahnen der inneren Planeten (Radien im wahren Verhältnis)
  {
    const n = 2800, a = new Float32Array(n * 3), v = new T.Vector3();
    for (let i = 0; i < n; i++) { v.randomDirection().multiplyScalar(900); a.set([v.x, v.y, v.z], i * 3); }
    const g = new T.BufferGeometry();
    g.setAttribute('position', new T.BufferAttribute(a, 3));
    S.add(new T.Points(g, new T.PointsMaterial({ color: 0xdcd8cc, size: 1.5, sizeAttenuation: false, transparent: true, opacity: .85 })));
  }
  const sonne = P(16, 50).normalize(), AE = 120, sonnePos = sonne.clone().multiplyScalar(AE);
  const leinwand = mal => { const c = document.createElement('canvas'); c.width = c.height = 256; mal(c.getContext('2d')); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t; };
  const glut = new T.Sprite(new T.SpriteMaterial({
    map: leinwand(x => { const g = x.createRadialGradient(128, 128, 0, 128, 128, 128); g.addColorStop(0, '#fff'); g.addColorStop(.07, 'rgba(255,240,190,.95)'); g.addColorStop(.25, 'rgba(255,196,60,.2)'); g.addColorStop(1, 'rgba(255,170,0,0)'); x.fillStyle = g; x.fillRect(0, 0, 256, 256); }),
    blending: T.AdditiveBlending, depthWrite: false, transparent: true }));
  glut.scale.setScalar(95); glut.position.copy(sonnePos); S.add(glut);
  const ebene = Y.clone().addScaledVector(sonne, -sonne.y).normalize();  // Normale der Bahnebene
  const u = sonne.clone().negate(), w = new T.Vector3().crossVectors(ebene, u);
  const aufBahn = (r, a) => sonnePos.clone().addScaledVector(u, Math.cos(a) * r).addScaledVector(w, Math.sin(a) * r);
  const bahnMat = new T.LineBasicMaterial({ color: 0xffcc00, transparent: true, opacity: .3 });
  const raum = new T.Group(); S.add(raum);
  [[.387, 2.1, .5], [.723, 5.2, .8], [1, 0, 0], [1.524, .9, .65]].forEach(([r, a, gr]) => {
    const pts = []; for (let i = 0; i <= 256; i++) pts.push(aufBahn(AE * r, i / 256 * 2 * Math.PI));
    raum.add(new T.Line(new T.BufferGeometry().setFromPoints(pts), bahnMat));
    if (gr) { const p = new T.Mesh(new T.SphereGeometry(gr, 16, 12), new T.MeshBasicMaterial({ color: 0xb9a56a })); p.position.copy(aufBahn(AE * r, a)); raum.add(p); }
  });
  const ecken = (farbe, dick) => new T.Sprite(new T.SpriteMaterial({
    map: leinwand(x => { x.strokeStyle = farbe; x.lineWidth = dick; for (const [a, b] of [[40, 40], [216, 40], [40, 216], [216, 216]]) { x.beginPath(); x.moveTo(a + (a < 128 ? 44 : -44), b); x.lineTo(a, b); x.lineTo(a, b + (b < 128 ? 44 : -44)); x.stroke(); } }),
    sizeAttenuation: false, transparent: true, depthTest: false }));
  const marke = ecken('#ffcc00', 7);  // rahmt im Anflug die Erde
  marke.scale.setScalar(.085); S.add(marke);
  const rahmen = ecken('#ffffff', 13);  // rahmt später die gewählte Säule
  rahmen.scale.setScalar(.05); rahmen.material.opacity = 0; S.add(rahmen);

  // ---- Erde: erst Foto, dann Kristall
  const tex = new T.Texture(bild);
  tex.colorSpace = T.SRGBColorSpace; tex.anisotropy = R.capabilities.getMaxAnisotropy(); tex.needsUpdate = true;
  const erdeMat = new T.ShaderMaterial({
    uniforms: { t: { value: tex }, sonne: { value: sonne }, k: { value: 0 } },
    vertexShader: 'varying vec2 vUv; varying vec3 vN; void main(){ vUv = uv; vN = normalize(mat3(modelMatrix) * normal); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: `uniform sampler2D t; uniform vec3 sonne; uniform float k; varying vec2 vUv; varying vec3 vN;
void main(){
  vec3 c = texture2D(t, vUv).rgb;
  float licht = smoothstep(-.2, .55, dot(normalize(vN), sonne));
  vec3 tag = c * (.025 + 1.2 * licht);
  float l = dot(c, vec3(.3, .59, .11));
  vec3 kristall = (vec3(.022, .021, .02) + l * l * vec3(.75, .58, .26)) * (.35 + .65 * licht);
  gl_FragColor = vec4(mix(tag, kristall, k), 1.);
  #include <colorspace_fragment>
}` });
  S.add(new T.Mesh(new T.SphereGeometry(1, 128, 80), erdeMat));
  const gitterMat = new T.LineBasicMaterial({ color: 0xffcc00, transparent: true, opacity: 0, depthWrite: false });
  S.add(new T.LineSegments(new T.WireframeGeometry(new T.IcosahedronGeometry(1.0009, 14)), gitterMat));
  const blau = new T.Color(0x4a98ff), gold = new T.Color(0xc98f00);
  const atmMat = new T.ShaderMaterial({
    uniforms: { f: { value: blau.clone() } }, side: T.BackSide, blending: T.AdditiveBlending, transparent: true, depthWrite: false,
    vertexShader: 'varying vec3 vN; void main(){ vN = normalize(normalMatrix * normal); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'uniform vec3 f; varying vec3 vN; void main(){ float i = pow(.7 - dot(vN, vec3(0., 0., 1.)), 3.4); gl_FragColor = vec4(f * i * .62, 1.); }' });
  S.add(new T.Mesh(new T.SphereGeometry(1.085, 64, 48), atmMat));
  S.add(new T.HemisphereLight(0xfff3d0, 0x140d00, 1.0));
  const dl = new T.DirectionalLight(0xffffff, 2.6); dl.position.copy(sonne); S.add(dl);

  // ---- Deutschland: Länderplatten, Grenzen, je Regelwerk eine Säule
  const DE = new T.Group(); DE.visible = false; S.add(DE);
  const H0 = 1.0016;
  const linMat = new T.LineBasicMaterial({ color: 0xffcc00, transparent: true, opacity: 0 });    // Umriss Deutschlands
  const innenMat = new T.LineBasicMaterial({ color: 0xffe58a, transparent: true, opacity: 0 });  // Grenzen zwischen den Ländern, nur in der Länder-Ansicht
  const landMeshes = [], kanten = new Map();
  // vier gedeckte Töne, Nachbarn nie gleich; Sachsen-Anhalt als Prototyp in Gold
  const TON = [0x33302a, 0x4a4433, 0x3f3a2d, 0x5a523c], TON_NR = { ni: 0, sh: 1, hh: 2, mv: 2, bb: 1, be: 3, hb: 2, nw: 1, he: 2, th: 1, sn: 0, by: 3, bw: 0, rp: 3, sl: 1 };
  const drin = (p, ring) => { let d = false; for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) { const a = ring[i], b = ring[j]; if ((a.y > p.y) !== (b.y > p.y) && p.x < (b.x - a.x) * (p.y - a.y) / (b.y - a.y) + a.x) d = !d; } return d; };
  const laender = D.laender.map((L, li) => {
    const st = L.kz === 'st';
    const mat = new T.MeshPhongMaterial({ color: 0x0c0c0f, shininess: 20, transparent: true, opacity: 0, side: T.DoubleSide });
    const ringe = L.ringe.map(r => { const pts = []; for (let i = 0; i < r.length; i += 2) pts.push(new T.Vector2(r[i], -r[i + 1])); return pts; });
    const gross = ringe.reduce((a, b) => b.length > a.length ? b : a);
    const loch = ringe.filter(r => r !== gross && drin(r[0], gross));  // ein anderes Land liegt darin
    for (const pts of ringe) {
      for (let i = 0; i < pts.length; i++) {
        const a = pts[i], b = pts[(i + 1) % pts.length], ka = a.x.toFixed(2) + ',' + a.y.toFixed(2), kb = b.x.toFixed(2) + ',' + b.y.toFixed(2), k = ka < kb ? ka + '|' + kb : kb + '|' + ka, e = kanten.get(k);
        if (e) e.n++; else kanten.set(k, { a, b, n: 1 });
      }
      if (loch.includes(pts)) continue;
      const form = new T.Shape(pts);
      if (pts === gross) for (const l of loch) form.holes.push(new T.Path(l));
      const geo = new T.ShapeGeometry(form), pos = geo.attributes.position;
      for (let i = 0; i < pos.count; i++) { const v = ort(pos.getX(i), -pos.getY(i), H0); pos.setXYZ(i, v.x, v.y, v.z); }
      geo.computeVertexNormals();
      const m = new T.Mesh(geo, mat); m.userData.land = li; DE.add(m); landMeshes.push(m);
    }
    const ton = new T.Color(st ? 0xd9ad00 : TON[TON_NR[L.kz] ?? 0]);
    return { ...L, mat, ton, hell: st ? ton : ton.clone().multiplyScalar(1.55), glut: new T.Color(st ? 0x5a4600 : 0x000000), gross: gross.length };
  });
  for (const [innen, mat] of [[false, linMat], [true, innenMat]]) {
    const p = []; for (const e of kanten.values()) if ((e.n > 1) === innen) p.push(ort(e.a.x, -e.a.y, H0 + .00025), ort(e.b.x, -e.b.y, H0 + .00025));
    DE.add(new T.LineSegments(new T.BufferGeometry().setFromPoints(p), mat));
  }
  const G = D.g, N = G.id.length;
  const radius = km.abstand / km.s * RAD * .47;
  const hoehe = i => .0007 + .00036 * Math.pow(G.n[i], .62);
  const sg = new T.CylinderGeometry(.42, 1, 1, 6, 1); sg.translate(0, .5, 0);
  const saeulen = new T.InstancedMesh(sg, new T.MeshPhongMaterial({ flatShading: true, shininess: 100, specular: 0x9a7a18, emissive: 0x1f1604 }), N);
  saeulen.frustumCulled = false; DE.add(saeulen);
  const fuss = [], dreh = [], farbe = [], spaet = new Float32Array(N);
  // Viertel: Sachgebiete des Fundstellennachweises A, drei Goldtöne im Wechsel, grau ohne Zuordnung
  const V = D.viertel, ton = {}, vName = {};
  V.forEach((v, j) => { ton[v.h] = v.h ? [0xffcc00, 0xe6a700, 0xffdd66][j % 3] : 0x7d745c; vName[v.h] = v.kurz; });
  const schilder = document.getElementById('schilder');
  schilder.innerHTML = V.map((v, j) => `<button type="button" class="schild${v.h ? '' : ' grau'}" data-v="${j}" tabindex="-1" title="${esc(v.kurz)}"><i>${v.h || '–'}</i><b>${esc(v.kurz)}</b><span>${de.format(v.n)}</span></button>`).join('');
  const landschilder = document.getElementById('landschilder');
  landschilder.innerHTML = laender.map((L, li) => `<button type="button" class="schild ${L.kz === 'st' ? 'proto' : 'offen'}" data-l="${li}" tabindex="-1" title="${esc(L.name)}"><i>${L.kz.toUpperCase()}</i><b>${esc(L.name)}</b></button>`).join('');
  const sv = new T.Vector3(), SCHILD_ORT = { bb: [378, 180], ni: [228, 234], sh: [212, 62] };  // wo die Mitte des Landes ein Nachbarschild träfe
  // Schilder weichen einander aus: die großen zuerst, wer nicht mit Namen passt, zeigt nur Nummer oder Kürzel
  function schildSatz(schild, schildOrt, rang) {
    const kurz = schild.map(() => false), sx = [], sy = [];
    let mass = null;
    const messen = () => { mass = schild.map(e => { const k = e.classList.contains('kurz'); e.classList.remove('kurz'); const w = e.offsetWidth; e.classList.add('kurz'); const m = { w, k: e.offsetWidth, h: e.offsetHeight }; e.classList.toggle('kurz', k); return m; }); };
    addEventListener('resize', () => { mass = null; });
    return () => {
      const b = C.clientWidth, h = C.clientHeight;
      if (!mass) messen();
      const voll = [];
      if (!info.hidden && info.offsetWidth) { const r = info.getBoundingClientRect(), o = B.getBoundingClientRect(); voll.push([r.left - o.left, r.top - o.top, r.right - o.left, r.bottom - o.top]); }
      for (let j = 0; j < schild.length; j++) { sv.copy(schildOrt[j]).project(K); sx[j] = (sv.x + 1) / 2 * b; sy[j] = (1 - sv.y) / 2 * h; }
      // erst jedes Kürzel an seinen Platz, dann darf ein Name nur dorthin wachsen, wo er kein Kürzel und keinen Namen verdeckt
      const feld = schild.map((_, j) => [sx[j] - mass[j].k / 2, sy[j] - mass[j].h / 2, sx[j] + mass[j].k / 2, sy[j] + mass[j].h / 2]);
      for (const j of rang) {
        const m = mass[j], luft = kurz[j] ? 7 : 1, x0 = sx[j] - m.w / 2 - luft, x1 = sx[j] + m.w / 2 + luft, y0 = sy[j] - m.h / 2 - luft, y1 = sy[j] + m.h / 2 + luft;
        const lang = voll.concat(feld.filter((_, i) => i !== j)).every(r => x1 < r[0] || x0 > r[2] || y1 < r[1] || y0 > r[3]);
        if (lang === kurz[j]) { kurz[j] = !lang; schild[j].classList.toggle('kurz', !lang); }
        if (lang) feld[j] = [x0 + luft, y0 + luft, x1 - luft, y1 - luft];
        schild[j].style.transform = `translate(${sx[j].toFixed(1)}px, ${sy[j].toFixed(1)}px) translate(-50%, -50%)`;
      }
    };
  }
  const viertelStellen = schildSatz([...schilder.children], V.map(v => ort(v.x, v.y, H0 + .011)), V.map((_, j) => j).sort((a, b) => V[b].n - V[a].n));
  const landStellen = schildSatz([...landschilder.children], laender.map(L => { const m = SCHILD_ORT[L.kz] || L.m; return ort(m[0], m[1], H0 + .004); }),
    laender.map((_, j) => j).sort((a, b) => (laender[b].kz === 'st') - (laender[a].kz === 'st') || laender[b].gross - laender[a].gross));
  const m4 = new T.Matrix4(), ma = new T.Vector3(), q0 = new T.Quaternion();
  const cx = km.w / 2, cy = km.h / 2, weit = Math.hypot(cx, cy);
  for (let i = 0; i < N; i++) {
    const p = ort(G.x[i], G.y[i], H0); fuss.push(p);
    dreh.push(new T.Quaternion().setFromUnitVectors(Y, p.clone().normalize()).multiply(q0.setFromAxisAngle(Y, (i * 2.399) % 6.283).clone()));
    const f = new T.Color(G.l[i] + G.b[i] > 0 ? 0xe3000f : ton[G.h[i]]).multiplyScalar(.7 + .3 * ((i * 7919) % 100) / 100);
    farbe.push(f); saeulen.setColorAt(i, f);
    spaet[i] = Math.hypot(G.x[i] - cx, G.y[i] - cy) / weit;
  }
  const stell = (i, f) => { const r = radius * Math.max(1e-6, Math.min(1, f * 14)); m4.compose(fuss[i], dreh[i], ma.set(r, Math.max(1e-6, hoehe(i) * f), r)); saeulen.setMatrixAt(i, m4); };
  for (let i = 0; i < N; i++) stell(i, 0);

  // ---- Kamera: Flug, danach freie Sicht auf Deutschland
  const ziel = P(51.0, 10.3, 1.0), oben = ziel.clone().normalize();
  const nord = Y.clone().addScaledVector(oben, -oben.y).normalize(), ost = new T.Vector3().crossVectors(nord, oben).normalize();
  const pose = (az, el, d) => ziel.clone()
    .addScaledVector(nord, -Math.cos(el) * Math.cos(az) * d).addScaledVector(ost, Math.cos(el) * Math.sin(az) * d).addScaledVector(oben, Math.sin(el) * d);
  const nah = () => mobil.matches ? .39 : .27;
  const mitte = ziel.clone();
  let blickZ = mitte;  // wohin die Kamera sieht: die Mitte, nach einem tiefen Link die gewählte Säule
  const EL_BUND = 36 * RAD, EL_LAND = 49 * RAD, hash0 = decodeURIComponent(location.hash.slice(1));
  // ein tiefer Link auf eine Säule oder ein Viertel beginnt beim Bund, sonst beginnt die Karte bei den Ländern
  const beimBund = !!hash0 && !document.getElementById(hash0) && (G.id.includes(hash0) || V.some(v => 'viertel-' + v.h === hash0));
  let az = -.12, el = beimBund ? EL_BUND : EL_LAND, dist = nah(), azZ = az, elZ = el, distZ = dist;
  const endPos = pose(az, el, dist), endDir = endPos.clone().normalize(), rEnd = endPos.length();
  const startDir = sonne.clone().multiplyScalar(-.5).addScaledVector(ebene, .5).addScaledVector(w, .72).normalize();
  const qGes = new T.Quaternion().setFromUnitVectors(startDir, endDir), qT = new T.Quaternion(), blick0 = sonnePos.clone().multiplyScalar(.42), bl = new T.Vector3();
  const R0 = 250;
  function flug(t) {
    const e = t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
    const r = Math.exp(Math.log(R0) + (Math.log(rEnd) - Math.log(R0)) * e);
    K.position.copy(startDir).applyQuaternion(qT.identity().slerp(qGes, e)).multiplyScalar(r);
    K.up.copy(ebene).lerp(oben, smooth(.25, .9, t)).normalize();
    K.lookAt(bl.copy(blick0).lerp(ziel, smooth(0, .55, t)));
    marke.material.opacity = smooth(6, 40, r);
    bahnMat.opacity = .3 * smooth(3, 30, r);
    return r;
  }
  let schub = 0;  // offene Tafel rechts: die Karte rückt am Schreibtisch ein Stück nach links
  function ausschnitt() {
    const b = B.clientWidth, h = B.clientHeight;
    if (mobil.matches) K.setViewOffset(b, h, 0, -h * .082, b, h); else K.setViewOffset(b, h, -b * (.15 - schub), -h * .055, b, h);
    K.updateProjectionMatrix();
  }
  function groesse() {
    const b = B.clientWidth, h = B.clientHeight;
    R.setSize(b, h, false);
    K.aspect = b / h; K.fov = mobil.matches ? 50 : 40;
    ausschnitt();
  }
  new ResizeObserver(groesse).observe(B); groesse();

  // ---- Zustand und Bedienung
  let modus = 'bund', mf = 0, lf = 0, auto = false, warte = 2600, letzt = 0, frei = false, beruehrt = false, wachs0 = 0, ruht = false, gewaehlt = -1, schwebt = null, zieht = null, zeiger = null;
  const strahl = new T.Raycaster(), mv = new T.Vector2(), weiss = new T.Color(0xffffff);
  function treffer(x, y) {
    const r = C.getBoundingClientRect();
    mv.set((x - r.left) / r.width * 2 - 1, -((y - r.top) / r.height) * 2 + 1);
    strahl.setFromCamera(mv, K);
    if (modus === 'bund') { const h = strahl.intersectObject(saeulen)[0]; return h ? { art: 'g', i: h.instanceId } : null; }
    const h = strahl.intersectObjects(landMeshes)[0];
    return h ? { art: 'l', i: h.object.userData.land } : null;
  }
  const faerbeSaeule = i => { if (i >= 0) { saeulen.setColorAt(i, i === gewaehlt || (schwebt?.art === 'g' && schwebt.i === i) ? weiss : farbe[i]); saeulen.instanceColor.needsUpdate = true; } };
  function schweben(h) {
    const alt = schwebt; schwebt = h;
    if (alt?.art === 'g') faerbeSaeule(alt.i);
    if (h?.art === 'g') faerbeSaeule(h.i);
    C.style.cursor = h ? 'pointer' : '';
    if (!h) { tipp.hidden = true; return; }
    tipp.innerHTML = h.art === 'g' ? `<b>${esc(G.abk[h.i])}</b> · ${de.format(G.n[h.i])} Vorschriften · ${esc(vName[G.h[h.i]])}`
      : `<b>${esc(laender[h.i].name)}</b> · ${laender[h.i].kz === 'st' ? 'Prototyp' : 'noch nicht erfasst'}`;
    tipp.hidden = false;
  }
  // Tiefe Links: /#bgb wählt eine Säule, /#viertel-4 ein Viertel. Die Tafel schreibt ihre Adresse in die Zeile des Browsers.
  const merke = h => { if (!h && document.getElementById(location.hash.slice(1))) return; try { history.replaceState(null, '', h ? '#' + h : location.pathname + location.search); } catch { /* egal */ } };
  const mit = (h, stelle) => `<p class="mit">${stelle && D.mit ? `<a href="/mitmachen?stelle=${encodeURI(stelle)}" data-stelle="${esc(stelle)}" rel="noopener">Vorschlag zu diesem Regelwerk</a>` : ''}<button type="button" data-link="${esc(h)}">Link kopieren</button></p>`;
  function oeffne(h) {
    if (!h || document.getElementById(h)) return false;
    const v = /^viertel-(\d)$/.exec(h), j = v ? V.findIndex(x => x.h === +v[1]) : -1, i = v ? -1 : G.id.indexOf(h);
    if (j >= 0) zeigeViertel(j); else if (i >= 0) zeigeGesetz(i); else return false;
    return true;
  }
  const zeile = (dt, dd, r) => `<div><dt>${dt}</dt><dd${r ? ' class="r"' : ''}>${dd}</dd></div>`;
  const zu = '<button class="zu" type="button" aria-label="Schließen">×</button>';
  function zeigeGesetz(i) {
    const alt = gewaehlt; gewaehlt = i; faerbeSaeule(alt); faerbeSaeule(i);
    info.className = 'info';
    info.innerHTML = `${zu}<p class="info-kopf">Regelwerk des Bundes</p><p class="info-abk">${esc(G.abk[i])}</p><h3>${esc(G.titel[i])}</h3>`
      + (D.funde[G.id[i]] || []).map(f => `<a class="fundk" href="${esc(f.url)}"><i>bestätigt</i><b>„${esc(f.treffer)}“</b><span>${esc(f.ort)} · ${esc(f.was)}</span></a>`).join('') + '<dl>'
      + zeile('Vorschriften', de.format(G.n[i])) + zeile('Verweise', de.format(G.v[i]))
      + zeile('Befunde, Kandidaten', de.format(G.k[i])) + zeile('gelesen · bestätigt', `${G.l[i]} · ${G.b[i]}`, G.l[i] + G.b[i] > 0)
      + zeile('Pflichten, Kandidaten', de.format(G.p[i]))
      + `<div class="sg"><dt>Sachgebiet</dt><dd>${esc(vName[G.h[i]])}${G.f[i] ? ` · FNA ${esc(G.f[i])}` : G.h[i] ? ' · genähert' : ''}</dd></div>`
      + `</dl><a class="auf" href="/bund/${encodeURI(G.id[i])}">Gesetz öffnen →</a>` + mit(G.id[i], 'bund/' + G.id[i]);
    info.hidden = false; B.classList.add('wahl'); merke(G.id[i]);
  }
  function zeigeViertel(j) {
    const v = V[j], alt = gewaehlt; gewaehlt = -1; faerbeSaeule(alt);
    info.className = 'info';
    info.innerHTML = `${zu}<p class="info-kopf">${v.h ? 'Sachgebiet ' + v.h : 'Noch ohne Sachgebiet'}</p><p class="info-abk">${esc(v.kurz)}</p>`
      + `<h3>${v.h ? esc(v.name) : 'Für diese Regelwerke fand der automatische Abgleich mit dem Fundstellennachweis A keinen Eintrag.'}</h3>`
      + `<dl>${zeile('Regelwerke', de.format(v.n))}${zeile('Vorschriften', de.format(v.normen))}</dl><ol>`
      + v.top.map(i => `<li><button type="button" data-i="${i}">${esc(G.abk[i])}<span>${de.format(G.n[i])}</span></button></li>`).join('') + '</ol>' + mit('viertel-' + v.h);
    info.hidden = false; B.classList.add('wahl'); merke('viertel-' + v.h);
  }
  function zeigeLand(li) {
    const L = laender[li], st = L.kz === 'st';
    auto = false; info.className = 'info';
    info.innerHTML = `${zu}<p class="info-kopf">Land</p><p class="info-abk">${esc(L.name)}</p>` + (st
      ? `<h3>Prototyp für das Landesrecht</h3><dl>${zeile('Regelwerke', de.format(D.st.gesetze))}${zeile('Vorschriften', de.format(D.st.normen))}</dl><a class="auf" href="/st">Landesrecht öffnen →</a>`
      : `<p class="txt">Landesrecht noch nicht erfasst. Das Bundesrecht gilt hier wie überall.</p><a class="auf" href="/bund">Bundesrecht öffnen →</a>`);
    info.hidden = false; B.classList.add('wahl');
  }
  function zeigeVorgabe() {
    const alt = gewaehlt; gewaehlt = -1; faerbeSaeule(alt);
    if (blickZ !== mitte) { blickZ = mitte; distZ = nah(); B.classList.remove('nahsicht'); }
    info.className = 'info vor'; B.classList.remove('wahl'); if (frei) merke('');
    if (modus === 'laender') {
      info.innerHTML = `<p class="info-kopf">16 Länder</p><p class="txt">Sachsen-Anhalt ist der Prototyp. Die übrigen 15 Länder sind noch nicht erfasst.</p><a class="auf" href="/st">Sachsen-Anhalt öffnen →</a>`;
    } else {
      info.innerHTML = '<p class="info-kopf">Die Viertel</p><p class="hinweis">Die Viertel sind Sachgebiete, keine Regionen.</p><ol class="schluessel">' + V.map((v, j) => `<li><button type="button" data-v="${j}" data-nr="${v.h || '–'}">${esc(v.kurz)}<span>${de.format(v.n)}</span></button></li>`).join('') + '</ol>';
    }
    info.hidden = false;
  }
  info.addEventListener('click', e => {
    const teil = e.target.closest('[data-link]'), vor = e.target.closest('[data-stelle]');
    if (teil) {
      const u = location.origin + '/#' + teil.dataset.link, ok = () => { teil.textContent = 'Kopiert'; setTimeout(() => { teil.textContent = 'Link kopieren'; }, 1600); };
      navigator.clipboard ? navigator.clipboard.writeText(u).then(ok, () => prompt('Adresse', u)) : prompt('Adresse', u);
      return;
    }
    // der Vorschlag geht mit vorbefüllter Stelle ins Formular des Repos (Regel in statisch/app.js)
    if (vor && window.offenesRecht) vor.href = window.offenesRecht.link('aenderungsvorschlag', { stelle: vor.dataset.stelle, seite: location.origin + '/' + vor.dataset.stelle });
    const k = e.target.closest('[data-i]'), v = e.target.closest('[data-v]');
    if (k) zeigeGesetz(+k.dataset.i); else if (v) zeigeViertel(+v.dataset.v); else if (e.target.closest('.zu')) zeigeVorgabe();
  });
  schilder.addEventListener('click', e => { const v = e.target.closest('[data-v]'); if (v && frei) zeigeViertel(+v.dataset.v); });
  landschilder.addEventListener('click', e => { const l = e.target.closest('[data-l]'); if (l && frei) zeigeLand(+l.dataset.l); });
  const knoepfe = [...B.querySelectorAll('[data-modus]')];
  // Bund oder Länder. Aus der Länder-Ansicht wachsen die Säulen neu von der Mitte nach außen.
  function schalte(m, selbst) {
    if (selbst) auto = false;
    if (m !== modus) {
      modus = m; ruht = false; schweben(null); B.classList.toggle('laenderan', m === 'laender');
      knoepfe.forEach(x => x.setAttribute('aria-pressed', x.dataset.modus === m));
      if (m === 'bund' && mf > .98) { mf = 0; wachs0 = performance.now(); }
      elZ = m === 'bund' ? EL_BUND : EL_LAND;
    }
    zeigeVorgabe();
  }
  knoepfe.forEach(k => k.addEventListener('click', () => schalte(k.dataset.modus, true)));
  B.querySelectorAll('[data-zoom]').forEach(k => k.addEventListener('click', () => { distZ = clamp(distZ * (k.dataset.zoom > 0 ? .78 : 1.28), .15, .7); beruehrt = true; }));
  C.addEventListener('wheel', e => { if (e.ctrlKey && frei) { e.preventDefault(); distZ = clamp(distZ * Math.exp(e.deltaY * .01), .15, .7); beruehrt = true; } }, { passive: false });
  C.addEventListener('pointerdown', e => { zieht = { x: e.clientX, y: e.clientY, az: azZ, el: elZ, weg: 0 }; try { C.setPointerCapture(e.pointerId); } catch { /* egal */ } });
  C.addEventListener('pointermove', e => {
    if (zieht) {
      const dx = e.clientX - zieht.x, dy = e.clientY - zieht.y;
      zieht.weg = Math.max(zieht.weg, Math.hypot(dx, dy));
      if (frei && zieht.weg > 5) {
        azZ = zieht.az - dx * .006; beruehrt = true;
        if (e.pointerType === 'mouse') elZ = clamp(zieht.el + dy * .004, 16 * RAD, 82 * RAD);
        schweben(null);
      }
    } else if (e.pointerType === 'mouse') zeiger = { x: e.clientX, y: e.clientY };
  });
  const loslassen = e => {
    if (zieht && zieht.weg <= 5 && frei && e.type === 'pointerup') {
      const h = treffer(e.clientX, e.clientY);
      if (h?.art === 'g') zeigeGesetz(h.i); else if (h?.art === 'l') zeigeLand(h.i);
    }
    zieht = null;
  };
  C.addEventListener('pointerup', loslassen); C.addEventListener('pointercancel', loslassen);
  C.addEventListener('pointerleave', () => { zeiger = null; schweben(null); });

  // ---- Ablauf
  // Ein tiefer Link zeigt seine Tafel sofort, der Flug ist kurz und endet auf der Säule
  const tief = decodeURIComponent(location.hash.slice(1)), schon = sessionStorage.getItem('flug'), mitZiel = oeffne(tief), DAUER = mitZiel ? 3200 : schon ? 4200 : 9500;
  const hin = () => { if (gewaehlt >= 0) { blickZ = fuss[gewaehlt]; distZ = mobil.matches ? .2 : .13; beruehrt = true; B.classList.add('nahsicht'); } };
  // Ohne tiefen Link beginnt die Karte bei den 16 Ländern und schaltet nach der Ankunft einmal selbst auf den Bund um
  if (!beimBund) { modus = 'laender'; mf = lf = 1; auto = true; B.classList.add('laenderan'); knoepfe.forEach(x => x.setAttribute('aria-pressed', x.dataset.modus === modus)); }
  addEventListener('hashchange', () => {
    const h = decodeURIComponent(location.hash.slice(1));
    if (!frei || !(G.id.includes(h) || /^viertel-\d$/.test(h))) return;
    if (modus !== 'bund') schalte('bund', true);
    if (oeffne(h)) hin();
  });
  let t0 = 0, sichtbar = true, fertig = false;
  new IntersectionObserver(es => { sichtbar = es[0].isIntersecting; }).observe(B);
  skip.hidden = false;
  skip.addEventListener('click', () => { t0 = performance.now() - DAUER; });
  B.classList.add('laeuft', 'flug');
  function ankunft() {
    fertig = frei = true; skip.hidden = true;
    B.classList.remove('flug'); B.classList.add('da');
    try { sessionStorage.setItem('flug', '1'); } catch { /* egal */ }
    pultZaehlen();
    if (mitZiel && oeffne(tief)) hin(); else zeigeVorgabe();
  }
  function bildlauf(jetzt) {
    requestAnimationFrame(bildlauf);
    if (!sichtbar || document.hidden) return;
    if (!t0) t0 = jetzt;
    const t = clamp((jetzt - t0) / DAUER, 0, 1);
    let k = 1;
    if (!fertig) {
      flug(t);
      k = smooth(.66, .94, t);
      if (t >= .8 && !wachs0) wachs0 = jetzt;
      if (t >= 1) ankunft();
    } else {
      if (auto && (warte -= Math.min(50, jetzt - letzt)) <= 0) {
        auto = false; schalte('bund');
        const s = B.querySelector('.schalter'); s.classList.add('puls'); setTimeout(() => s.classList.remove('puls'), 1800);
      }
      if (!beruehrt) azZ = -.12 + Math.sin((jetzt - t0 - DAUER) * .00013) * .3;
      az += (azZ - az) * .07; el += (elZ - el) * .07; dist += (distZ - dist) * .07;
      ziel.lerp(blickZ, .045);
      K.position.copy(pose(az, el, dist)); K.up.copy(oben); K.lookAt(ziel);
      marke.material.opacity = 0;
      const an = gewaehlt >= 0 && modus === 'bund';
      rahmen.material.opacity += ((an ? 1 : 0) - rahmen.material.opacity) * .12;
      if (an) rahmen.position.copy(fuss[gewaehlt]).multiplyScalar(1 + hoehe(gewaehlt) * .5);
    }
    erdeMat.uniforms.k.value = k;
    gitterMat.opacity = .16 * k;
    atmMat.uniforms.f.value.copy(blau).lerp(gold, k);
    DE.visible = k > 0;
    letzt = jetzt;
    // Länderplatten: in der Länder-Ansicht je Land ein Ton und die Grenzen dazwischen, beim Bund treten sie zurück
    const mfZ = modus === 'laender' ? 1 : 0;
    lf += (mfZ - lf) * .08;
    linMat.opacity = .75 * k; innenMat.opacity = k * lf;
    laender.forEach((L, li) => {
      L.mat.color.set(0x0c0c0f).lerp(mfZ && schwebt?.art === 'l' && schwebt.i === li ? L.hell : L.ton, lf);
      L.mat.emissive.set(0x000000).lerp(L.glut, lf);
      L.mat.opacity = .93 * k;
    });
    // Säulen wachsen von der Mitte nach außen; in der Länder-Ansicht ziehen sie sich ganz zurück
    saeulen.visible = mf < .998;
    if (wachs0 && !ruht) {
      mf += (mfZ - mf) * .09;
      const z = (jetzt - wachs0) / 1000;
      let alle = Math.abs(mfZ - mf) < .002;
      if (alle) mf = mfZ;
      for (let i = 0; i < N; i++) {
        const p = clamp((z - spaet[i] * 1.5) / .9, 0, 1);
        if (p < 1) alle = false;
        stell(i, (1 - Math.pow(1 - p, 3)) * (1 - mf));
      }
      saeulen.instanceMatrix.needsUpdate = true;
      if (alle) { ruht = true; saeulen.computeBoundingSphere(); }
    }
    if (frei && zeiger && !zieht) { const h = treffer(zeiger.x, zeiger.y); if (h?.art !== schwebt?.art || h?.i !== schwebt?.i) schweben(h); }
    const schubZ = fertig && !mobil.matches && B.classList.contains('wahl') ? .065 : 0;
    if (Math.abs(schubZ - schub) > .0004) { schub += (schubZ - schub) * .09; ausschnitt(); }
    if (fertig) (modus === 'bund' ? viertelStellen : landStellen)();
    if (schwebt && zeiger) { const r = B.getBoundingClientRect(); tipp.style.left = zeiger.x - r.left + 'px'; tipp.style.top = zeiger.y - r.top + 'px'; }
    R.render(S, K);
  }
  requestAnimationFrame(bildlauf);
}
