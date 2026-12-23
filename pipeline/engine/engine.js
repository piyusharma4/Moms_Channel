// Deterministic scene engine: window.seek(t) draws the frame for time t (seconds).
// Everything is a pure function of t, so frame-by-frame capture is exact and repeatable.
// Input: window.SCENES (see pipeline/README.md for the schema).
(function () {
  const S = window.SCENES;
  const W = S.width || 1920, H = S.height || 1080;
  const stage = document.getElementById('stage');
  stage.style.width = W + 'px'; stage.style.height = H + 'px';
  // optional per-video CSS (e.g. vertical Shorts move captions/brand into the phone safe zone)
  if (S.css) { const st = document.createElement('style'); st.textContent = S.css; document.head.appendChild(st); }
  const C = { blue: 'var(--blue)', red: 'var(--red)', green: 'var(--green)', orange: 'var(--orange)', purple: 'var(--purple)', ink: 'var(--ink)' };
  const col = c => C[c] || c || 'var(--ink)';
  const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const ease = { out: p => 1 - Math.pow(1 - p, 3), back: p => { const c = 1.9; return 1 + (c + 1) * Math.pow(p - 1, 3) + c * Math.pow(p - 1, 2); } };
  const prog = (t, t0, d) => clamp((t - t0) / d);
  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  // **word** -> blue bold, __word__ -> red
  const fmt = s => String(s).replace(/\*\*(.+?)\*\*/g, '<b style="color:var(--blue)">$1</b>').replace(/__(.+?)__/g, '<b style="color:var(--red)">$1</b>');

  // chrome: brand, topic chip, progress bar, captions
  // brand: channel name + Ma'am's avatar (pipeline/engine/brand/avatar.png) in the top-right corner.
  // S.brandLogo: another image path (relative to stage.html), or false for the name alone.
  const brand = el('div', null, `<span class="bname">${S.brand || ''}</span>`); brand.id = 'brand';
  const logo = S.brandLogo === false ? null : el('img'); if (logo) { logo.src = S.brandLogo || 'brand/avatar.png'; brand.appendChild(logo); }
  const chip = el('div', null, S.topic || ''); chip.id = 'chip'; if (!S.topic) chip.style.display = 'none';
  const bar = el('div'); bar.id = 'prog'; if (S.hideProgress) bar.style.display = 'none';
  const cap = el('div'); cap.id = 'caption';

  // split captions into short chunks (<= maxWords) with time proportional to characters
  const chunks = [];
  for (const c of S.captions || []) {
    // mark **bold** and __red__ per word so a phrase survives being split across chunks
    let bold = false, red = false; const words = c.text.split(/\s+/).map(w => {
      const open = w.startsWith('**'), close = /\S\*\*[^\w*]*$/.test(w);
      const ropen = w.startsWith('__'), rclose = /\S__[^\w_]*$/.test(w);
      const core = w.replace(/\*\*|__/g, ''); const b = bold || open, r = red || ropen;
      if (open) bold = true; if (close) bold = false; if (ropen) red = true; if (rclose) red = false;
      return b ? `<b>${core}</b>` : r ? `<i>${core}</i>` : core; });
    const max = S.captionWords || 8;
    const n = Math.ceil(words.length / max); const per = Math.ceil(words.length / n);
    const parts = []; for (let i = 0; i < words.length; i += per) parts.push(words.slice(i, i + per).join(' '));
    const len = p => p.replace(/<[^>]+>/g, '').length; const total = parts.reduce((a, p) => a + len(p), 0); let t = c.s;
    parts.forEach(p => { const d = (c.e - c.s) * len(p) / total; chunks.push({ s: t, e: t + d, text: p }); t += d; });
  }

  const scenes = S.scenes.map(sc => {
    const root = el('div', 'scene'); root.dataset.id = sc.id || ''; stage.appendChild(root);
    const items = sc.items.map(it => build(it, root));
    return { sc, root, items };
  });
  stage.append(brand, chip, bar, cap);

  function place(node, it) {
    node.style.left = it.x + 'px'; node.style.top = it.y + 'px';
    if (it.w) node.style.width = it.w + 'px';
    node.dataset.anchor = it.anchor || (['card', 'rule', 'table', 'journal', 'jbox', 'question', 'cashbook', 'sheet', 'txns', 'qlist', 'sum'].includes(it.type) ? 'tl' : 'c');
    // for pipeline/check_layout.js: a readable name, and an opt-out for overlaps that are on purpose
    node.dataset.label = it.type + ': ' + String(it.text || it.title || it.label || '').replace(/<[^>]+>|\*\*|__/g, '').slice(0, 48);
    if (it.overlapOK) node.dataset.ok = '1';
  }

  function build(it, root) {
    let n, parts = {};
    switch (it.type) {
      case 'text': {
        n = el('div', 'item');
        const span = el('span', 'txt t-' + (it.font || 'hand'), fmt(it.text));
        span.style.fontSize = (it.size || 60) + 'px'; span.style.color = col(it.color);
        const hl = el('div', 'hlbar'); span.appendChild(hl);
        n.appendChild(span); parts = { span, hl }; break;
      }
      case 'image': { // a picture (src relative to stage.html), e.g. Ma'am's avatar on a thumbnail; round: true for a circle with a white ring
        n = el('div', 'item image'); const im = el('img'); im.src = it.src || 'brand/avatar.png'; n.appendChild(im);
        const sz = it.size || 300; im.style.width = sz + 'px'; im.style.height = (it.h || sz) + 'px';
        if (it.round) n.classList.add('round'); break;
      }
      case 'emoji': n = el('div', 'item', it.text); n.style.fontSize = (it.size || 120) + 'px'; n.style.fontFamily = "'Noto Color Emoji'"; break;
      case 'stamp': n = el('div', 'item stamp', fmt(it.text)); n.style.setProperty('--c', col(it.color || 'red')); n.style.fontSize = (it.size || 46) + 'px'; break;
      case 'card': {
        n = el('div', 'item card'); n.style.setProperty('--c', col(it.color)); n.style.height = (it.h || 520) + 'px';
        n.append(el('div', 'icon', it.icon || ''), el('div', 'title', it.title), el('div', 'sub', it.sub || ''));
        parts.lines = (it.lines || []).map(l => { const d = el('div', 'line', fmt(l.text)); n.appendChild(d); return { d, t: l.t }; });
        parts.glow = el('div', 'glow'); n.appendChild(parts.glow); break;
      }
      case 'rule': {
        n = el('div', 'item rule'); n.style.setProperty('--c', col(it.color));
        const lab = el('div', 'lab', it.label);
        const mk = (en, gl) => { const c = el('div', 'col'); const g = el('div', 'gl', fmt(gl || '')); c.append(el('div', 'en', en), g); return { c, g }; };
        const dr = mk(it.dr, it.drGloss), cr = mk(it.cr, it.crGloss);
        n.append(lab, dr.c, cr.c); parts = { lab, dr, cr, glow: el('div', 'glow') }; n.appendChild(parts.glow); break;
      }
      case 'table': {
        n = el('div', 'item'); const tb = el('table', 'tbl'); const tr = el('tr');
        it.cols.forEach((h, i) => { const th = el('th', null, h); if (it.colW) th.style.width = it.colW[i] + 'px'; tr.appendChild(th); });
        tb.appendChild(tr);
        parts.cells = [];
        it.rows.forEach(r => { const row = el('tr'); r.forEach(([txt, t, c]) => { const sp = el('span', null, fmt(txt)); if (c) sp.style.color = col(c); const td = el('td'); td.appendChild(sp); row.appendChild(td); parts.cells.push({ sp, t }); }); tb.appendChild(row); });
        n.appendChild(tb); break;
      }
      case 'jbox': {
        // titled journal entry box: rows write in, can be struck out (common account) and highlighted.
        // The title shares the header line with the Dr./Cr. labels; it.fs sets the row font size (rows shrink to fit if needed).
        n = el('div', 'item jbox'); n.style.setProperty('--c', col(it.color || 'ink'));
        if (it.fs) n.style.setProperty('--fs', it.fs + 'px');
        if (it.amtw) n.style.setProperty('--amtw', it.amtw + 'px'); // Dr./Cr. column width
        const hd = el('div', 'jb-row jb-hd'); hd.append(el('div', 'jb-title', fmt(it.title || '')), el('div', null, 'Dr. (₹)'), el('div', null, 'Cr. (₹)')); n.appendChild(hd);
        parts.rows = (it.rows || []).map(r => { const row = el('div', 'jb-row');
          row.append(el('div', null, (r.indent ? '&nbsp;&nbsp;&nbsp;' : '') + fmt(r.text)), el('div', null, r.dr || ''), el('div', null, r.cr || ''));
          const st = el('div', 'jb-strike'); row.appendChild(st); n.appendChild(row); return { row, st, r }; });
        if (it.narration) { parts.narr = el('div', 'jb-narr', fmt(it.narration.text)); parts.narrT = it.narration.t; n.appendChild(parts.narr); }
        parts.glow = el('div', 'glow'); n.appendChild(parts.glow);
        break;
      }
      case 'question': {
        // the exam question, set apart: yellow card, big printed text, example badge, and a red chip naming the mistake
        n = el('div', 'item qcard');
        const badge = el('div', 'q-badge', `<span>${it.label || 'Ex.'}</span><b>${it.num ?? ''}</b>`);
        parts.text = el('div', 'q-text', fmt(it.text)); parts.galti = el('div', 'q-galti', fmt(it.galti || ''));
        if (!it.galti) parts.galti.style.display = 'none';
        parts.glow = el('div', 'glow'); n.append(badge, parts.text, parts.galti, parts.glow);
        break;
      }
      case 'journal': {
        n = el('div', 'item journal'); const hd = el('div', 'hd'); ['Particulars', 'Dr. (₹)', 'Cr. (₹)'].forEach(h => hd.appendChild(el('div', null, h))); n.appendChild(hd);
        parts.rows = it.rows.map(r => { const row = el('div', 'row'); row.append(el('div', null, (r.indent ? '&nbsp;&nbsp;&nbsp;&nbsp;' : '') + fmt(r.text)), el('div', null, r.dr || ''), el('div', null, r.cr || '')); n.appendChild(row); return { row, t: r.t }; });
        if (it.narration) { parts.narr = el('div', 'narr', it.narration.text); parts.narrT = it.narration.t; n.appendChild(parts.narr); }
        break;
      }
      case 'cashbook': {
        n = el('div', 'item cb'); if (it.w) n.style.width = it.w + 'px';
        const top = el('div', 'cb-top'); top.append(el('div', 'cb-dr', 'Dr.'), el('div', 'cb-title', it.title || 'Cash Book'), el('div', 'cb-cr', 'Cr.')); n.appendChild(top);
        const DBL = !!it.double; if (DBL) n.classList.add('cb2'); const MID = DBL ? 5 : 4; // double column: Date, Particulars, L.F., Cash, Bank on each side
        const head = el('div', 'cb-row cb-head');
        parts.head = (it.head || (DBL ? ['Date', 'Particulars', 'L.F.', 'Cash (₹)', 'Bank (₹)', '', 'Date', 'Particulars', 'L.F.', 'Cash (₹)', 'Bank (₹)']
          : ['Date', 'Receipts', 'L.F.', 'Amount (₹)', '', 'Date', 'Payments', 'L.F.', 'Amount (₹)'])).map((h, i) => { const d = el('div', i === MID ? 'cb-mid' : null, h); head.appendChild(d); return d; });
        n.appendChild(head);
        const cr = (it.cr || []).slice(); if (it.bal) cr.push(Object.assign({ bal: true }, it.bal));
        const N = Math.max(it.rows || 0, (it.dr || []).length, cr.length);
        parts.cells = [];
        const cellset = (row, e, side) => {
          const cs = DBL ? [el('div', 'c-date', e ? (e.date || '') : ''), el('div', 'c-part', e ? fmt(e.part) : ''), el('div', 'c-lf', e ? (e.lf || '') : ''),
                            el('div', 'c-amt', e ? (e.cash || '') : ''), el('div', 'c-amt c-bank', e ? (e.bank || '') : '')]
            : [el('div', 'c-date', e ? (e.date || '') : ''), el('div', 'c-part', e ? fmt(e.part) : ''), el('div', 'c-lf', ''), el('div', 'c-amt', e ? e.amt : '')];
          cs.forEach(c => row.appendChild(c));
          if (e) parts.cells.push({ cs, e, side });
        };
        for (let i = 0; i < N; i++) { const row = el('div', 'cb-row'); cellset(row, (it.dr || [])[i], 'dr'); row.appendChild(el('div', 'cb-mid')); cellset(row, cr[i], 'cr'); n.appendChild(row); }
        if (it.totals) { const row = el('div', 'cb-row cb-tot');
          const vals = DBL ? ['', '', '', it.totals.drCash, it.totals.drBank, '', '', '', '', it.totals.crCash, it.totals.crBank] : ['', '', '', it.totals.dr, '', '', '', '', it.totals.cr];
          const amt = DBL ? [3, 4, 9, 10] : [3, 8];
          vals.forEach((v, i) => row.appendChild(el('div', i === MID ? 'cb-mid' : (amt.includes(i) ? 'c-amt tot' : null), v))); n.appendChild(row); parts.tot = row; }
        if (it.bd) { const row = el('div', 'cb-row'); cellset(row, it.bd, 'dr'); row.appendChild(el('div', 'cb-mid')); cellset(row, null, 'cr'); n.appendChild(row); }
        break;
      }
      case 'sheet': {
        // free-column ruled sheet (petty cash book, any columnar book). cols: [{h, w, a: 'l'|'r'|'c', c: colour, t: header lights up}], w in px or omitted = 1fr
        // rows: [{c: [cell texts], t, ct: {col: time}, hl: [[s,e]], chl: {col: [[s,e]]}, kind: 'tot'|'bal'}]; group: {from, to, text, t} = a band above some columns
        n = el('div', 'item sheet'); n.style.width = it.w + 'px'; const grid = it.cols.map(c => c.w ? c.w + 'px' : 'minmax(0,1fr)').join(' ');
        if (it.fs) n.style.setProperty('--fs', it.fs + 'px'); if (it.rh) n.style.setProperty('--rh', it.rh + 'px');
        if (it.title) n.appendChild(el('div', 'sh-title', fmt(it.title)));
        const mkRow = cls => { const r = el('div', 'sh-row' + cls); r.style.gridTemplateColumns = grid; n.appendChild(r); return r; };
        if (it.group) { const r = mkRow(' sh-group'); const g = el('div', null, it.group.text); g.style.gridColumn = `${it.group.from + 1} / ${it.group.to + 2}`; r.appendChild(g); parts.group = g; }
        const hd = mkRow(' sh-head'); parts.head = it.cols.map(c => { const d = el('div', null, c.h); d.style.background = col(c.bg || '#263a6b'); hd.appendChild(d); return d; });
        parts.rows = []; const N = Math.max(it.minRows || 0, it.rows.length);
        for (let i = 0; i < N; i++) { const r = it.rows[i], row = mkRow(r && r.kind ? ' sh-' + r.kind : '');
          const cs = it.cols.map((c, j) => { const d = el('div', 'a-' + (c.a || 'l')), sp = el('span', null, r && r.c[j] ? fmt(r.c[j]) : ''); d.style.color = col(c.c || 'ink'); d.appendChild(sp); row.appendChild(d); return { d, sp }; });
          if (r) parts.rows.push({ row, cs, r }); }
        break;
      }
      case 'txns': {
        n = el('div', 'item txns'); if (it.w) n.style.width = it.w + 'px';
        parts.cards = it.items.map(x => {
          const c = el('div', 'txn'); const v = el('div', 'verdict ' + (x.side || ''), fmt(x.verdict || ''));
          c.append(el('div', 'tdate', x.date), el('div', 'ttext', fmt(x.text)), el('div', 'tamt', x.amt ? '₹' + x.amt : ''), v);
          n.appendChild(c); return { c, v, x };
        });
        break;
      }
      case 'qlist': {
        n = el('div', 'item qlist'); if (it.w) n.style.width = it.w + 'px';
        if (it.title) n.appendChild(el('div', 'qtitle', fmt(it.title)));
        const grid = el('div', 'qgrid'); if (it.perCol) grid.style.gridTemplateRows = `repeat(${it.perCol}, auto)`; n.appendChild(grid);
        parts.rows = it.items.map(x => { const r = el('div', 'qrow'); r.append(el('div', 'qd', x.date), el('div', 'qt', fmt(x.text)), el('div', 'qa', x.amt)); const hb = el('div', 'qhl'); r.appendChild(hb); grid.appendChild(r); return { r, hb, x }; });
        break;
      }
      case 'sum': {
        n = el('div', 'item sum'); if (it.title) n.appendChild(el('div', 'stitle', fmt(it.title)));
        parts.vals = it.items.map((x, i) => { const r = el('div', 'srow', '<span class="op">' + (x.op ?? (i ? '+' : '')) + '</span>' + x.v); n.appendChild(r); return { r, t: x.t }; });
        parts.line = el('div', 'sline'); n.appendChild(parts.line);
        parts.total = el('div', 'srow stot', '<span class="op">=</span>' + it.total.v); n.appendChild(parts.total);
        break;
      }
      default: throw new Error('unknown item type ' + it.type);
    }
    place(n, it); root.appendChild(n);
    return { it, n, parts };
  }

  function hlLevel(it, t) { // 0..1 highlight strength from it.hl = [[s,e],...]
    let v = 0; for (const [s, e] of it.hl || []) v = Math.max(v, Math.min(ease.out(prog(t, s, 0.35)), 1 - prog(t, e, 0.3))); return v;
  }

  function drawItem(o, t) {
    const { it, n, parts } = o; const p = prog(t, it.t, it.dur || 0.5);
    let a = t >= it.t ? 1 : 0; if (it.out != null) a *= 1 - prog(t, it.out, 0.3);
    const anchor = n.dataset.anchor === 'c' ? 'translate(-50%,-50%) ' : '';
    let tf = anchor, op = a;
    const h = hlLevel(it, t);
    switch (it.type) {
      case 'text': {
        const wp = it.write === false ? 1 : prog(t, it.t, it.dur || Math.min(2.2, 0.25 + 0.045 * String(it.text).length));
        const edge = wp * 110 - 10;
        n.style.webkitMaskImage = wp >= 1 ? 'none' : `linear-gradient(to right, #000 ${edge}%, transparent ${edge + 10}%)`;
        parts.hl.style.transform = `scaleX(${h})`;
        tf += `scale(${1 + 0.03 * h})`; break;
      }
      case 'emoji': { const bp = ease.back(p); tf += `scale(${bp}) translateY(${Math.sin(t * 2.2 + it.x) * 8}px) rotate(${Math.sin(t * 1.3) * 4}deg)`; op = a * clamp(p * 3); break; }
      case 'image': { const bp = ease.back(p); tf += `scale(${bp}) rotate(${it.rot || 0}deg)`; op = a * clamp(p * 3); break; }
      case 'stamp': { const s = 1 + (it.slam ?? 1.2) * (1 - ease.out(prog(t, it.t, 0.28))); tf += `rotate(${it.rot || -6}deg) scale(${s})`; op = a * clamp(p * 4); break; }
      case 'card': case 'rule': {
        const bp = ease.back(prog(t, it.t, 0.55)); tf += `translateY(${(1 - bp) * 60}px) rotate(${(it.tilt || 0)}deg) scale(${1 + 0.025 * h})`; op = a * clamp(p * 2.5);
        parts.glow.style.opacity = h;
        if (parts.lines) parts.lines.forEach(l => { const lp = prog(t, l.t, 0.35); l.d.style.opacity = lp; l.d.style.transform = `translateX(${(1 - ease.out(lp)) * -30}px)`; });
        if (it.type === 'rule') {
          [[parts.dr, it.drT], [parts.cr, it.crT]].forEach(([c, tt]) => { const cp = prog(t, tt, 0.4); c.c.style.opacity = cp; c.c.style.transform = `scale(${0.97 + 0.03 * ease.out(cp)})`; });
          parts.dr.g.style.opacity = prog(t, it.drGlossT ?? 1e9, 0.4); parts.cr.g.style.opacity = prog(t, it.crGlossT ?? 1e9, 0.4);
        }
        break;
      }
      case 'table': {
        const bp = ease.out(prog(t, it.t, 0.45)); tf += `translateY(${(1 - bp) * 40}px)`; op = a * bp;
        parts.cells.forEach(c => { const cp = prog(t, c.t, 0.35); c.sp.style.opacity = cp; c.sp.style.transform = `scale(${0.6 + 0.4 * ease.back(cp)})`; });
        break;
      }
      case 'cashbook': {
        const bp = ease.out(prog(t, it.t, 0.5)); tf += `translateY(${(1 - bp) * 40}px)`; op = a * bp;
        parts.cells.forEach(({ cs, e }) => {
          const rp = prog(t, e.t, 0.7);
          cs.forEach((c, i) => { c.style.opacity = rp; c.style.webkitMaskImage = rp >= 1 ? 'none' : `linear-gradient(to right,#000 ${rp * 120 - 20}%,transparent ${rp * 120}%)`; });
          const flash = t >= e.t ? Math.max(1 - prog(t, e.t + 0.6, 1.6), hlLevel(e, t)) : 0;
          cs.forEach(c => c.style.background = flash > 0.01 ? `rgba(255,224,0,${0.55 * flash})` : '');
        });
        if (parts.tot) { const tp = prog(t, it.totals.t, 0.5); parts.tot.style.opacity = tp; }
        if (it.headT) parts.head.forEach((d, i) => { const MID = it.double ? 5 : 4; if (i === MID) return; const ht = it.headT[i < MID ? i : i - 1]; const hp = prog(t, ht, 0.35);
          d.style.color = `rgba(255,255,255,${hp})`; d.style.filter = t >= ht && t < ht + 1.5 ? `brightness(${1 + 0.5 * (1 - prog(t, ht + 0.4, 1.1))})` : ''; });
        break;
      }
      case 'sheet': {
        const bp = ease.out(prog(t, it.t, 0.5)); tf += `translateY(${(1 - bp) * 40}px)`; op = a * bp;
        if (parts.group) parts.group.style.opacity = prog(t, it.group.t ?? it.t, 0.4);
        parts.head.forEach((d, j) => { const c = it.cols[j], ht = c.t ?? -1e9; d.style.opacity = 0.12 + 0.88 * prog(t, ht, 0.35);
          d.style.filter = t >= ht && t < ht + 1.5 ? `brightness(${1 + 0.6 * (1 - prog(t, ht + 0.4, 1.1))})` : ''; });
        parts.rows.forEach(({ cs, r }) => cs.forEach(({ d, sp }, j) => {
          if (!r.c[j]) { const lv = Math.max(hlLevel(r, t), hlLevel({ hl: (r.chl || {})[j] }, t)); d.style.background = lv > 0.01 ? `rgba(255,224,0,${0.55 * lv})` : ''; return; }
          const ct = (r.ct || {})[j] ?? r.t, cp = prog(t, ct, 0.6);
          sp.style.opacity = cp > 0 ? 1 : 0; sp.style.webkitMaskImage = cp >= 1 ? 'none' : `linear-gradient(to right,#000 ${cp * 120 - 20}%,transparent ${cp * 120}%)`;
          const lv = Math.max(t >= ct ? 1 - prog(t, ct + 0.6, 1.6) : 0, hlLevel(r, t), hlLevel({ hl: (r.chl || {})[j] }, t));
          d.style.background = lv > 0.01 ? `rgba(255,224,0,${0.55 * lv})` : '';
        }));
        break;
      }
      case 'txns': {
        const bp = ease.out(prog(t, it.t, 0.4)); op = a * bp;
        let cur = -1; parts.cards.forEach((c, i) => { if (t >= c.x.t) cur = i; });
        parts.cards.forEach((c, i) => {
          if (i !== cur) { c.c.style.display = 'none'; return; }
          c.c.style.display = ''; const cp = ease.out(prog(t, c.x.t, 0.45));
          c.c.style.transform = `scale(${0.94 + 0.06 * cp})`; // pop in place (a sideways slide spilled past the box for a frame) c.c.style.opacity = clamp(prog(t, c.x.t, 0.25));
          const vp = prog(t, c.x.vt ?? 1e9, 0.35); c.v.style.opacity = vp; c.v.style.transform = `scale(${0.6 + 0.4 * ease.back(vp)})`;
        });
        break;
      }
      case 'qlist': {
        const bp = ease.out(prog(t, it.t, 0.5)); tf += `translateY(${(1 - bp) * 40}px)`; op = a * bp;
        parts.rows.forEach(({ r, hb, x }) => { const hp = hlLevel(x, t); hb.style.transform = `scaleX(${hp})`; r.style.opacity = x.done && t >= x.done ? 0.45 : 1; });
        break;
      }
      case 'sum': {
        const bp = ease.out(prog(t, it.t, 0.4)); op = a * bp;
        parts.vals.forEach(v => { const vp = prog(t, v.t, 0.35); v.r.style.opacity = vp; v.r.style.transform = `translateX(${(1 - ease.out(vp)) * 30}px)`; });
        parts.line.style.transform = `scaleX(${ease.out(prog(t, it.total.t - 0.3, 0.3))})`;
        const tp = prog(t, it.total.t, 0.4); parts.total.style.opacity = tp; parts.total.style.transform = `scale(${0.7 + 0.3 * ease.back(tp)})`;
        break;
      }
      case 'jbox': {
        const bp = ease.out(prog(t, it.t, 0.45)); tf += `translateY(${(1 - bp) * 40}px) scale(${1 + 0.015 * h})`; op = a * bp;
        if (!parts.fitted && window.__fitOK) { // shrink the rows once if a long account name would overflow (only after fonts load: an early draw in a fallback font used to shrink the first box for good)
          let k = 1; for (const { row } of parts.rows) for (const c of row.children) if (c.scrollWidth > c.clientWidth + 1) k = Math.min(k, c.clientWidth / c.scrollWidth);
          if (k < 1) n.style.setProperty('--fs', Math.floor(parseFloat(getComputedStyle(n).getPropertyValue('--fs')) * k * 0.97) + 'px');
          parts.fitted = true;
        }
        parts.rows.forEach(({ row, st, r }) => {
          const rp = prog(t, r.t ?? it.t, 0.6), sp = ease.out(prog(t, r.strike ?? 1e9, 0.4)), rh = hlLevel(r, t);
          row.style.opacity = rp; for (const c of row.children) if (c !== st) c.style.opacity = 1 - 0.6 * sp;
          row.style.webkitMaskImage = rp >= 1 ? 'none' : `linear-gradient(to right,#000 ${rp * 110 - 10}%,transparent ${rp * 110}%)`;
          st.style.transform = `scaleX(${sp})`; row.style.background = rh ? `rgba(255,224,0,${0.55 * rh})` : '';
        });
        if (parts.narr) parts.narr.style.opacity = prog(t, parts.narrT, 0.5);
        parts.glow.style.opacity = h;
        break;
      }
      case 'question': {
        const bp = ease.back(prog(t, it.t, 0.5)); tf += `translateY(${(1 - bp) * -40}px) scale(${1 + 0.015 * h})`; op = a * clamp(p * 2.5);
        const pulse = t >= it.t ? 1 - prog(t, it.t + 0.6, 1.4) : 0; // glows as it lands, and again on it.hl (when she re-reads it)
        parts.glow.style.opacity = Math.max(h, pulse);
        const gp = prog(t, it.gt ?? 1e9, 0.35); parts.galti.style.opacity = gp; parts.galti.style.transform = `scale(${0.6 + 0.4 * ease.back(gp)})`;
        break;
      }
      case 'journal': {
        const bp = ease.out(prog(t, it.t, 0.45)); tf += `translateY(${(1 - bp) * 40}px)`; op = a * bp;
        parts.rows.forEach(r => { const rp = prog(t, r.t, 0.6); r.row.style.opacity = rp; r.row.style.webkitMaskImage = rp >= 1 ? 'none' : `linear-gradient(to right,#000 ${rp * 110 - 10}%,transparent ${rp * 110}%)`; });
        if (parts.narr) parts.narr.style.opacity = prog(t, parts.narrT, 0.5);
        break;
      }
    }
    n.style.opacity = op; n.style.transform = tf;
  }

  window.seek = function (t) {
    for (const s of scenes) {
      const { start, end } = s.sc;
      if (t < start - 0.01 || t > end + 0.01) { s.root.style.display = 'none'; continue; }
      s.root.style.display = '';
      const a = Math.min(ease.out(prog(t, start, 0.4)), 1 - prog(t, end - 0.3, 0.3));
      s.root.style.opacity = a; s.root.style.transform = `translateY(${(1 - a) * 18}px)`;
      for (const o of s.items) drawItem(o, t);
    }
    bar.style.width = (100 * t / S.duration) + '%';
    const c = chunks.find(c => t >= c.s && t < c.e + 0.25);
    cap.style.display = c ? '' : 'none'; if (c && cap.dataset.k !== c.text) { cap.dataset.k = c.text; cap.innerHTML = fmt(c.text); }
  };
  window.seek(0);
  window.__ready = Promise.all([document.fonts.ready, ...[...document.images].map(i => i.decode().catch(() => {}))]).then(() => { window.__fitOK = true; return true; });
})();
