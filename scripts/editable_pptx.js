// Read by scripts/editable_pptx.py: show slide i whole, then list what it draws, in pptx pixels
// (the 1920x1080 view at 1.5 view pixels to one; a pptx pixel is 1/96 in).
(i) => {
  const slides = [...document.querySelectorAll('.reveal .slides > section')];
  const s = slides[i];
  Reveal.slide(i, 0);
  while (Reveal.nextFragment()) {}
  for (const f of s.querySelectorAll('.fragment')) f.classList.add('visible');
  // The pptx slide is the whole 1920x1080 view, Reveal's margin included, at 1.5 view pixels to
  // a pptx pixel; k turns slide-canvas sizes (computed styles) into pptx pixels.
  const scale = 1.5, k = Reveal.getScale() / scale;
  const frame = {left: 0, top: 0};
  const P = (r) => ({x: r.left / scale, y: r.top / scale, w: r.width / scale, h: r.height / scale});
  const rgba = (c) => { const m = c.match(/[\d.]+/g); if (!m) return null;
    const a = m.length > 3 ? +m[3] : 1; return a < 0.05 ? null : [+m[0], +m[1], +m[2], a]; };
  const skip = (el) => el.closest('aside.notes, .rail, .deck-home, .deck-fullscreen');
  const shown = (el) => { const cs = getComputedStyle(el); const r = el.getBoundingClientRect();
    return cs.visibility !== 'hidden' && cs.display !== 'none' && +cs.opacity > 0.05 && r.width > 0 && r.height > 0; };
  const fam = (cs) => /mono/i.test(cs.fontFamily) ? 'mono' : 'sans';
  const out = {bg: rgba(getComputedStyle(s).backgroundColor) || rgba(getComputedStyle(document.body).backgroundColor),
               items: [], notes: (s.querySelector('aside.notes') || {}).innerText || ''};
  const z = (el) => { let n = 0; for (let a = el; a && a !== s; a = a.parentElement) n++; return n; };
  // Boxes: fills, borders, rounded corners.
  for (const el of s.querySelectorAll('*')) {
    if (skip(el) || el.closest('svg') || !shown(el) || el === s) continue;
    const cs = getComputedStyle(el);
    const fill = rgba(cs.backgroundColor);
    const sides = ['Top', 'Right', 'Bottom', 'Left'].map((k) => ({
      w: parseFloat(cs['border' + k + 'Width']) || 0, c: rgba(cs['border' + k + 'Color']),
      style: cs['border' + k + 'Style']}));
    const live = sides.filter((d) => d.w > 0 && d.c && d.style !== 'none');
    const ow = parseFloat(cs.outlineWidth) || 0;
    if (ow > 0 && cs.outlineStyle !== 'none' && rgba(cs.outlineColor)) {  // an outline: a frame drawn just outside the box
      const r = P(el.getBoundingClientRect()), o = (ow + (parseFloat(cs.outlineOffset) || 0)) * k;
      out.items.push({kind: 'box', x: r.x - o, y: r.y - o, w: r.w + 2 * o, h: r.h + 2 * o, z: z(el) + 0.6, fill: null, radius: 0,
        line: {w: ow * k, c: rgba(cs.outlineColor), dash: cs.outlineStyle}});
    }
    if (!fill && !live.length) continue;
    const r = P(el.getBoundingClientRect());
    const radius = parseFloat(cs.borderTopLeftRadius) || 0;
    const uniform = live.length === 4 && live.every((d) => d.w === live[0].w && d.c.join() === live[0].c.join());
    out.items.push({kind: 'box', ...r, z: z(el), fill, radius: Math.min(radius, Math.min(r.w, r.h) / 2),
      line: uniform ? {w: live[0].w * k, c: live[0].c, dash: live[0].style} : null});
    if (!uniform) {
      ['Top', 'Right', 'Bottom', 'Left'].forEach((side, j) => { const d = sides[j]; const t = d.w * k;
        // A border sits inside its box: the bar's outer edge is the box's edge.
        const at = {Top: [r.x, r.y, r.w, 0], Bottom: [r.x, r.y + r.h - t, r.w, 0], Left: [r.x, r.y, 0, r.h], Right: [r.x + r.w - t, r.y, 0, r.h]};
        if (d.w > 0 && d.c && d.style !== 'none') { const [x, y, w, h] = at[side];
          out.items.push({kind: 'edge', x, y, w, h, z: z(el) + 0.5, lw: d.w * k, c: d.c, dash: d.style}); } });
    }
  }
  // Text: each block's runs, skipping text inside a nested block, which gets its own box.
  // A chip (an inline box with its own fill or border) keeps its text inside it, so it is a block here.
  const chip = (cs) => rgba(cs.backgroundColor) || ['Top', 'Left'].some((k) => parseFloat(cs['border' + k + 'Width']) > 0 && cs['border' + k + 'Style'] !== 'none');
  const inlineish = (el) => { const cs = getComputedStyle(el);
    return /^inline/.test(cs.display) && cs.display !== 'inline-grid' && !chip(cs); };
  const blockOf = (node) => { let a = node.parentElement; while (a && a !== s && inlineish(a)) a = a.parentElement; return a; };
  // Is a <br> the next thing drawn after text node t (climbing out of the inline elements it ends)?
  const brAfter = (t, b) => { for (let n = t; n && n !== b; n = n.parentElement) {
    let x = n.nextSibling; while (x && x.nodeType === 3 && !x.textContent.trim()) x = x.nextSibling;
    if (x) return x.nodeName === 'BR'; } return false; };
  const blocks = new Map();
  const walker = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
  for (let t = walker.nextNode(); t; t = walker.nextNode()) {
    const p = t.parentElement;
    if (!p || skip(p) || p.closest('svg, script, style') || !t.textContent.trim() && !blocks.has(blockOf(t))) continue;
    if (!shown(p)) continue;
    const b = blockOf(t);
    if (!blocks.has(b)) blocks.set(b, []);
    blocks.get(b).push(t);
  }
  for (const [b, texts] of blocks) {
    const range = document.createRange();
    let L = 1e9, T = 1e9, R = -1e9, B = -1e9;
    const runs = [];
    let prev = null;
    for (const t of texts) {
      range.selectNodeContents(t);
      const rects = [...range.getClientRects()];
      for (const q of rects) { L = Math.min(L, q.left); T = Math.min(T, q.top); R = Math.max(R, q.right); B = Math.max(B, q.bottom); }
      const cs = getComputedStyle(t.parentElement);
      let txt = t.textContent.replace(/\s+/g, ' ');
      // Spans laid side by side with a margin or gap and no space between them: keep a space.
      if (prev && rects.length && Math.abs(rects[0].top - prev.top) < 4 && rects[0].left - prev.right > 0.15 * parseFloat(cs.fontSize) * scale * k
          && !/\s$/.test(runs[runs.length - 1].t) && !/^\s/.test(txt)) txt = ' ' + txt;
      if (!runs.length && b.tagName === 'LI' && getComputedStyle(b).listStyleType === 'disc') txt = '\u2022\u2002' + txt.trimStart();
      if (rects.length) prev = rects[rects.length - 1];
      runs.push({t: txt, size: parseFloat(cs.fontSize) * k, sup: !!t.parentElement.closest('sup'), w: +cs.fontWeight, i: cs.fontStyle === 'italic',
        c: rgba(cs.color), f: fam(cs), u: /underline/.test(cs.textDecorationLine), href: (t.parentElement.closest('a') || {}).href || null,
        br: brAfter(t, b)});
    }
    if (L > R) continue;
    const cs = getComputedStyle(b);
    const box = P({left: L, top: T, width: R - L, height: B - T});
    const lh = parseFloat(cs.lineHeight);
    const fs = parseFloat(cs.fontSize) * k;
    const lhk = isNaN(lh) ? null : lh * k;
    const one = box.h < (lhk || fs * 1.2) * 1.6 && !runs.some((r) => r.br);
    out.items.push({kind: 'text', ...box, z: z(b) + 0.7, runs, align: cs.textAlign, lh: lhk, one});
  }
  // SVG: drawn natively when it holds text; otherwise a picture.
  let shots = 0;
  for (const svg of s.querySelectorAll('svg')) {
    if (skip(svg) || !shown(svg) || svg.parentElement.closest('svg')) continue;
    const r = P(svg.getBoundingClientRect());
    const texts = [...svg.querySelectorAll('text')].filter(shown);
    const curved = [...svg.querySelectorAll('path')].some((q) => !q.closest('defs, marker') &&
      !/^M\s*[\d.-]+[ ,][\d.-]+\s*L\s*[\d.-]+[ ,][\d.-]+\s*$/.test(q.getAttribute('d') || ''));
    if (!texts.length || curved) { svg.setAttribute('data-shot', String(shots)); out.items.push({kind: 'pic', ...r, z: z(svg), shot: shots++}); continue; }
    for (const el of svg.querySelectorAll('rect, circle, ellipse, line, path, text')) {
      const straight = el.tagName === 'line' || el.tagName === 'path';
      if (el.closest('defs, marker')) continue;
      if (straight ? getComputedStyle(el).display === 'none' || getComputedStyle(el).visibility === 'hidden' || +getComputedStyle(el).opacity < 0.05 : !shown(el)) continue;
      const cs = getComputedStyle(el); const q = P(el.getBoundingClientRect());
      const sw = (parseFloat(cs.strokeWidth) || 0) * (svg.getBoundingClientRect().width / scale) / (svg.viewBox.baseVal.width || r.w);
      const stroke = cs.stroke === 'none' ? null : rgba(cs.stroke);
      const fill = cs.fill === 'none' ? null : rgba(cs.fill);
      const dash = cs.strokeDasharray !== 'none' ? 'dash' : 'solid';
      if (el.tagName === 'text') {
        const fs = parseFloat(cs.fontSize) * (svg.getBoundingClientRect().width / scale) / (svg.viewBox.baseVal.width || r.w);
        out.items.push({kind: 'text', ...q, z: 1000 + z(el), runs: [{t: el.textContent, size: fs, w: +cs.fontWeight, i: cs.fontStyle === 'italic',
          c: fill, f: fam(cs)}], align: cs.textAnchor === 'middle' ? 'center' : cs.textAnchor === 'end' ? 'right' : 'left',
          rot: el.getAttribute('transform') && /rotate/.test(el.getAttribute('transform')) ? -90 : 0, lh: null, one: true});
      } else if (el.tagName === 'line' || el.tagName === 'path') {
        const d = el.tagName === 'line' ? `M${el.x1.baseVal.value},${el.y1.baseVal.value} L${el.x2.baseVal.value},${el.y2.baseVal.value}` : el.getAttribute('d') || '';
        const m = d.match(/^M\s*([\d.-]+)[ ,]([\d.-]+)\s*L\s*([\d.-]+)[ ,]([\d.-]+)\s*$/);
        if (!m || !stroke) continue;
        const ctm = el.getScreenCTM(); const pt = (x, y) => { const p = svg.createSVGPoint(); p.x = +x; p.y = +y; const g = p.matrixTransform(ctm);
          return [(g.x - frame.left) / scale, (g.y - frame.top) / scale]; };
        const [x1, y1] = pt(m[1], m[2]), [x2, y2] = pt(m[3], m[4]);
        out.items.push({kind: 'line', x1, y1, x2, y2, z: 500 + z(el), lw: sw, c: stroke, dash, arrow: !!el.getAttribute('marker-end')});
      } else {
        const rx = parseFloat(el.getAttribute('rx') || 0) * q.w / (el.width ? el.width.baseVal.value || q.w : q.w);
        out.items.push({kind: el.tagName === 'rect' ? 'box' : 'oval', ...q, z: 500 + z(el), fill, radius: rx,
          line: stroke && sw > 0 ? {w: sw, c: stroke, dash} : null});
      }
    }
  }
  return out;
}
