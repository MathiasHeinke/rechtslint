// rechtslint — Suche, Thema, Gesetzesliste. Keine Abhängigkeiten, kein Tracking.
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  // Thema: auto -> hell -> dunkel
  const root = document.documentElement;
  const themaKnopf = $('#thema');
  const setzeThema = (t) => {
    if (t === 'auto') { root.removeAttribute('data-thema'); localStorage.removeItem('thema'); }
    else { root.setAttribute('data-thema', t); localStorage.setItem('thema', t); }
    if (themaKnopf) themaKnopf.setAttribute('aria-label', 'Ansicht: ' + ({ auto: 'automatisch', hell: 'hell', dunkel: 'dunkel' })[t]);
    if (themaKnopf) themaKnopf.title = themaKnopf.getAttribute('aria-label');
  };
  if (themaKnopf) {
    setzeThema(localStorage.getItem('thema') || 'auto');
    themaKnopf.addEventListener('click', () => {
      const cur = localStorage.getItem('thema') || 'auto';
      setzeThema({ auto: 'hell', hell: 'dunkel', dunkel: 'auto' }[cur]);
    });
  }

  // Suchindex (einmal laden)
  let index = null;
  const ladeIndex = () => index || (index = fetch('/suche.json').then((r) => r.json()));
  const norm = (s) => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/ß/g, 'ss');

  const PAR = /^(?:(§|art\.?|artikel)\s*)?(\d+[a-z]?)\s+(.+)$|^(.+?)\s+(?:(§|art\.?|artikel)\s*)?(\d+[a-z]?)$/i;
  function suche(q, idx) {
    q = q.trim();
    if (!q) return idx.gesetze.slice(0, 0);
    const out = [];
    const nq = norm(q);
    // Paragraf: "bgb 823", "§ 823 bgb", "art 20 gg"
    const m = q.match(PAR);
    if (m) {
      const art = (m[1] || m[5] || '').toLowerCase();
      const num = (m[2] || m[6]).toLowerCase();
      const g = norm(m[3] || m[4]).replace(/^§\s*/, '');
      const treffer = idx.gesetze.filter((x) => norm(x[1]) === g || norm(x[1]).replace(/\s+/g, '') === g.replace(/\s+/g, '')).slice(0, 3);
      for (const t of treffer) {
        const artG = art.startsWith('art') || t[5] === 'art';
        const loc = artG ? 'art-' + num : num;
        out.push({ href: '/' + t[0] + '/' + loc, abk: t[1] + (artG ? ' Art. ' : ' § ') + num, t: t[2], art: 'Norm' });
      }
    }
    const wort = nq.split(/\s+/).filter(Boolean);
    const scored = [];
    for (const x of idx.gesetze) {
      const a = norm(x[1]), t = norm(x[2]);
      let s = 0;
      if (a === nq) s = 100;
      else if (a.startsWith(nq)) s = 80 - Math.min(a.length - nq.length, 20);
      else if (wort.every((w) => a.includes(w) || t.includes(w))) s = 40 + (t.startsWith(wort[0]) ? 10 : 0) + (x[4] > 50 ? 5 : 0);
      if (s) scored.push([s, x]);
    }
    scored.sort((p, q2) => q2[0] - p[0] || q2[1][4] - p[1][4]);
    for (const [, x] of scored.slice(0, 40)) out.push({ href: '/' + x[0], abk: x[1], t: x[2], art: x[3] || '' });
    const st = q.match(/^\/?([a-z]+\/[\w.~-]+\/[\w.~-]+)(?:\/|#)((?:abs|t)\d[\w-]*)$/i);
    if (st) out.unshift({ href: '/' + st[1] + '#' + st[2], abk: st[1] + '/' + st[2], t: 'Stelle', art: 'Stelle' });
    if (/^lk\d{2}$/i.test(q)) out.unshift({ href: '/lean/' + q.toUpperCase(), abk: q.toUpperCase(), t: 'Auffälligkeit (Lukas Kawerau)', art: 'Law as Code' });
    if (/^[vtakqfoVTAKQFO]\d{2}(-\d+)?$/.test(q)) out.unshift({ href: '/fehler/' + q.toUpperCase(), abk: q.toUpperCase(), t: 'Fehlercode', art: 'Befund' });
    return out;
  }

  // Suchdialog einmal je Seite erzeugen (nicht in jedes HTML geschrieben)
  const lupe = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>';
  document.body.insertAdjacentHTML('beforeend', `<dialog class="suche" id="suche" aria-label="Suche"><div class="suche-feld">${lupe}<input type="search" placeholder="Abkürzung, Titel oder Paragraf …" aria-label="Suchbegriff" autocomplete="off" spellcheck="false"></div><ul class="suche-liste" role="listbox"></ul><div class="suche-fuss"><span><span class="taste">↑</span> <span class="taste">↓</span> wählen</span><span><span class="taste">↵</span> öffnen</span><span><span class="taste">esc</span> schließen</span></div></dialog>`);
  const dlg = $('#suche');
  if (dlg) {
    const inp = $('input', dlg), liste = $('.suche-liste', dlg);
    let sel = 0, treffer = [];
    const zeichne = () => {
      liste.innerHTML = treffer.map((t, i) => `<li><a href="${esc(t.href)}" aria-selected="${i === sel}"><span class="abk">${esc(t.abk)}</span><span class="t">${esc(t.t)}</span><span class="art">${esc(t.art)}</span></a></li>`).join('')
        || (inp.value.trim() ? '<li class="leise" style="padding:10px">Nichts gefunden.</li>' : '<li class="leise" style="padding:10px">Abkürzung, Titel oder Paragraf, z. B. <code>bgb 823</code>, <code>art 20 gg</code>, <code>V01</code>.</li>');
      const a = liste.querySelector('[aria-selected="true"]'); if (a) a.scrollIntoView({ block: 'nearest' });
    };
    const oeffne = () => { dlg.showModal(); inp.select(); ladeIndex().then(() => zeichne()); };
    document.querySelectorAll('[data-suche]').forEach((b) => b.addEventListener('click', oeffne));
    document.addEventListener('keydown', (e) => {
      const tag = (e.target.tagName || '').toLowerCase();
      if ((e.key === '/' && !['input', 'textarea', 'select'].includes(tag)) || (e.key.toLowerCase() === 'k' && (e.metaKey || e.ctrlKey))) { e.preventDefault(); oeffne(); }
    });
    inp.addEventListener('input', async () => { const idx = await ladeIndex(); treffer = suche(inp.value, idx); sel = 0; zeichne(); });
    inp.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowDown') { e.preventDefault(); sel = Math.min(sel + 1, treffer.length - 1); zeichne(); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); sel = Math.max(sel - 1, 0); zeichne(); }
      else if (e.key === 'Enter' && treffer[sel]) { location.href = treffer[sel].href; }
      else if (e.key === 'Escape') { e.preventDefault(); dlg.close(); }
    });
    dlg.addEventListener('click', (e) => { if (e.target === dlg) dlg.close(); });
  }

  // Stellen: Adresse kopieren (volle URL mit Anker)
  document.addEventListener('click', (e) => {
    const b = e.target.closest('.stelle-kopie');
    if (!b) return;
    const st = b.dataset.stelle, i = st.lastIndexOf('/');
    const url = location.origin + '/' + st.slice(0, i) + '#' + st.slice(i + 1);
    const fertig = () => { b.dataset.ok = ''; b.textContent = 'kopiert'; setTimeout(() => { delete b.dataset.ok; b.textContent = 'kopieren'; }, 1600); };
    // synchron im Klick kopieren (geht auch dort, wo die Zwischenablage-API blockiert), sonst API, sonst anzeigen
    const t = document.createElement('textarea');
    t.value = url; t.setAttribute('readonly', ''); t.style.cssText = 'position:fixed;opacity:0;top:0;left:0';
    document.body.appendChild(t); t.select();
    let ok = false;
    try { ok = document.execCommand('copy'); } catch (_) { ok = false; }
    t.remove();
    if (ok) fertig();
    else if (navigator.clipboard) navigator.clipboard.writeText(url).then(fertig, () => prompt('Adresse', url));
    else prompt('Adresse', url);
  });

  // Rückkanal: vorbefüllte Links auf die Issue-Formulare des Repos (Feld-ids aus .github/ISSUE_TEMPLATE) und auf eine E-Mail.
  // Im HTML steht ein Link nach /mitmachen mit den Angaben in der Adresse; hier wird daraus der direkte Weg.
  const fuss = $('.fuss'), repo = fuss && fuss.dataset.repo, post = fuss && fuss.dataset.mail;
  const adresse = () => { const c = $('link[rel=canonical]'); return (c ? c.href : location.href.split('#')[0]) + location.hash; };
  const melde = (vorlage, titel, felder) => repo + '/issues/new?' + new URLSearchParams({ template: vorlage + '.yml', ...(titel ? { title: titel } : {}), ...felder });
  const meldeMail = (betreff, zeilen) => 'mailto:' + post + '?subject=' + encodeURIComponent(betreff) + '&body=' + encodeURIComponent(zeilen.join('\n') + '\n\n');
  // Vorlage -> [Titelanfang, Felder aus den Angaben]
  const VORLAGEN = {
    'befund-melden': ['Fehler', (p) => ({ stelle: p.stelle, seite: p.seite })],
    'befund-falsch': ['Einwand', (p) => ({ befund: p.befund || p.beitrag, seite: p.seite })],
    'aenderungsvorschlag': ['Vorschlag', (p) => ({ stelle: p.stelle, bezug: p.beitrag || p.befund, seite: p.seite })],
    'idee': ['Idee', () => ({})],
  };
  const voll = (o) => Object.fromEntries(Object.entries(o).filter(([, v]) => v));
  const link = (vorlage, p) => { const [t, f] = VORLAGEN[vorlage]; const worum = vorlage === 'befund-falsch' ? p.befund || p.beitrag : p.stelle; return melde(vorlage, worum ? t + ': ' + worum : '', voll(f(p))); };
  const mail = (p) => meldeMail('offenes Recht: ' + (p.befund || p.beitrag || p.stelle || 'Einreichung'), [p.stelle && 'Stelle: ' + p.stelle, p.befund && 'Befund: ' + p.befund, p.beitrag && 'Beitrag: ' + p.beitrag, 'Seite: ' + p.seite].filter(Boolean));
  if (repo) {
    window.offenesRecht = { link, mail };  // die Startseite baut damit den Vorschlag zu einem Regelwerk
    const KNOEPFE = { norm: [['befund-melden', 'Fehler melden'], ['aenderungsvorschlag', 'Änderung vorschlagen']], befund: [['befund-falsch', 'Einwand melden']],
      beitrag: [['befund-falsch', 'Einwand melden'], ['aenderungsvorschlag', 'Gegenvorschlag']] };
    document.querySelectorAll('a[data-melden]').forEach((el) => {
      const p = { ...Object.fromEntries(new URL(el.href).searchParams), seite: adresse() };
      el.outerHTML = KNOEPFE[el.dataset.melden].map(([v, t]) => `<a class="knopf" href="${esc(link(v, p))}" rel="noopener">${t}</a>`).join('')
        + `<a class="ohne-konto" href="${esc(mail(p))}">ohne Konto: per E-Mail</a>`;
    });
    // /mitmachen?stelle=…: die vier Wege kennen die Stelle schon
    const p = Object.fromEntries(new URLSearchParams(location.search));
    const wege = document.querySelectorAll('a[data-vorlage]');
    if (wege.length && (p.stelle || p.befund || p.beitrag)) {
      p.seite = location.origin + '/' + (p.befund ? 'fehler/' + p.befund : p.beitrag ? 'beitraege/' + p.beitrag : p.stelle);
      wege.forEach((el) => { el.href = link(el.dataset.vorlage, p); });
      const m = $('[data-mail]'); if (m) m.href = mail(p);
      const h = $('#vorbefuellt'); if (h) { h.textContent = 'Vorbefüllt für ' + (p.befund || p.beitrag || p.stelle); h.hidden = false; }
    }
  }

  // Gesetzesliste einer Ebene
  const tab = $('#gesetze');
  if (tab) {
    const f = $('#filter'), sort = $('#sortierung'), nurB = $('#nurbefunde'), zaehler = $('#zaehler'), mehrK = $('#mehr');
    let daten = [], grenze = 200;
    fetch(tab.dataset.quelle).then((r) => r.json()).then((d) => { daten = d.gesetze; male(); });
    const male = () => {
      const q = norm(f.value.trim()); const w = q.split(/\s+/).filter(Boolean);
      let r = daten.filter((g) => (!nurB.checked || g.befunde > 0) && w.every((x) => norm(g.abk).includes(x) || norm(g.titel).includes(x) || String(g.jahr || '').startsWith(x)));
      const s = sort.value;
      r.sort(s === 'jahr' ? (a, b) => (a.jahr || 9999) - (b.jahr || 9999) : s === 'befunde' ? (a, b) => b.befunde - a.befunde || b.normen - a.normen
        : s === 'umfang' ? (a, b) => b.woerter - a.woerter : (a, b) => a.abk.localeCompare(b.abk, 'de'));
      zaehler.textContent = r.length.toLocaleString('de-DE') + ' von ' + daten.length.toLocaleString('de-DE');
      tab.tBodies[0].innerHTML = r.slice(0, grenze).map((g) => `<tr><td><a href="/${esc(g.id)}" class="mono">${esc(g.abk)}</a></td><td>${esc(g.titel)}</td><td class="r opt">${g.jahr || ''}</td><td class="r opt">${g.normen.toLocaleString('de-DE')}</td><td class="r">${g.befunde ? '<a class="code" href="/' + esc(g.id) + '#befunde">' + g.befunde + '</a>' : '<span class="leise">–</span>'}</td></tr>`).join('');
      mehrK.hidden = r.length <= grenze;
    };
    [f, sort, nurB].forEach((x) => x.addEventListener('input', () => { grenze = 200; male(); }));
    mehrK.addEventListener('click', () => { grenze += 400; male(); });
    const p = new URLSearchParams(location.search); if (p.get('q')) f.value = p.get('q');
  }
})();
