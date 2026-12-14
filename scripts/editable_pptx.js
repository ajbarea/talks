// Read by scripts/editable_pptx.py once the slide is shown: list what slide i draws, in pptx pixels
// (the 1920x1080 view at 1.5 view pixels to one; a pptx pixel is 1/96 in).
(i) => {
  const s = document.querySelectorAll('.reveal .slides > section')[i];
  // The pptx slide is the whole 1920x1080 view, Reveal's margin included; k turns slide-canvas
  // sizes (computed styles) into pptx pixels.
  const scale = 1.5, k = Reveal.getScale() / scale;
  const P = (r) => ({x: r.left / scale, y: r.top / scale, w: r.width / scale, h: r.height / scale});
  const rgba = (c) => {
    const m = (c || '').match(/[\d.]+/g);
    if (!m || m.length < 3) return null;
    const a = m.length > 3 ? +m[3] : 1;
    return a < 0.05 ? null : [+m[0], +m[1], +m[2], a];
  };
  const skip = (el) => el.closest('aside.notes, .rail, .deck-home, .deck-fullscreen');
  // What CSS draws in ::before and ::after (a checkbox, a rule under a title, the arrow of a back
  // link) becomes a real span with the pseudo-element's computed style, so the passes below read
  // it like any element; the pseudo-element itself is then switched off. counter() is taken as
  // the item's place among its siblings.
  const said = (el, content) => [...content.matchAll(/"((?:[^"\\]|\\.)*)"|attr\(([\w-]+)\)|counters?\(/g)]
    .map((m) => (m[1] !== undefined ? m[1].replace(/\\(.)/g, '$1')
      : m[2] ? el.getAttribute(m[2]) || ''
      : String([...el.parentElement.children].filter((c) => c.tagName === el.tagName).indexOf(el) + 1)))
    .join('');
  if (!document.getElementById('pptx-pseudo-off')) {
    const off = document.createElement('style');
    off.id = 'pptx-pseudo-off';
    off.textContent = '[data-pptx-before]::before, [data-pptx-after]::after { content: none !important; }';
    document.head.appendChild(off);
  }
  for (const el of [...s.querySelectorAll('*')]) {
    if (skip(el) || el.closest('svg') || el.hasAttribute('data-pptx-pseudo')) continue;
    for (const which of ['before', 'after']) {
      const cs = getComputedStyle(el, '::' + which);
      if (!cs.content || cs.content === 'none' || cs.content === 'normal' || cs.display === 'none') continue;
      const span = document.createElement('span');
      for (const prop of cs) span.style.setProperty(prop, cs.getPropertyValue(prop));
      span.setAttribute('data-pptx-pseudo', '');
      span.textContent = said(el, cs.content);
      el.setAttribute('data-pptx-' + which, '');
      if (which === 'before') el.prepend(span); else el.append(span);
    }
  }
  const visible = (cs) => cs.visibility !== 'hidden' && cs.display !== 'none' && +cs.opacity > 0.05;
  // Opacity is not inherited, so a part under a transparent wrapper counts the wrapper's too.
  const opaque = (el) => {
    let o = 1;
    for (let a = el; a && a !== s.parentElement; a = a.parentElement) o *= +getComputedStyle(a).opacity;
    return o > 0.05;
  };
  const shown = (el) => {
    const r = el.getBoundingClientRect();
    return visible(getComputedStyle(el)) && opaque(el) && r.width > 0 && r.height > 0;
  };
  const fam = (cs) => (/mono/i.test(cs.fontFamily) ? 'mono' : 'sans');
  const face = (cs) => cs.fontFamily.split(',')[0].replace(/["']/g, '').trim();
  // Shapes stack in document order, as the page paints them; outlines paint over every shape.
  const order = new Map([...s.querySelectorAll('*')].map((el, n) => [el, n]));
  const z = (el) => order.get(el) || 0;
  // A link inside the deck ("#/faq-probes") becomes a jump to that slide; only web and mail links
  // are kept as addresses, so no local file path reaches the file.
  const link = (a) => {
    if (!a) return {};
    const raw = a.getAttribute('href') || '';
    if (raw.startsWith('#/')) return {jump: raw.slice(2).split('/')[0]};
    return /^(https?:|mailto:)/.test(raw) ? {href: raw} : {};
  };
  const out = {
    bg: rgba(getComputedStyle(s).backgroundColor) || rgba(getComputedStyle(document.body).backgroundColor),
    items: [],
    // Reveal hides the notes, so innerText gives no line breaks: a list's items each get a line.
    notes: ((n) => (n ? [...n.querySelectorAll('li')].map((li) => li.textContent.trim()).join('\n')
      || n.textContent.trim() : ''))(s.querySelector('aside.notes')),
  };
  // A gradient or image fill keeps its first colour, so a striped "redacted" cell stays marked.
  const fillOf = (cs) => rgba(cs.backgroundColor) || rgba((cs.backgroundImage.match(/rgba?\([^)]*\)/) || [])[0]);

  // Boxes: fills, borders (pptx strokes sit on the edge's centre line, CSS borders inside it).
  for (const el of s.querySelectorAll('*')) {
    if (skip(el) || el.closest('svg') || !shown(el)) continue;
    const cs = getComputedStyle(el);
    const r = P(el.getBoundingClientRect());
    const ow = parseFloat(cs.outlineWidth) || 0;
    if (ow > 0 && cs.outlineStyle !== 'none' && rgba(cs.outlineColor)) {
      const o = ((parseFloat(cs.outlineOffset) || 0) + ow / 2) * k;
      out.items.push({kind: 'box', x: r.x - o, y: r.y - o, w: r.w + 2 * o, h: r.h + 2 * o, z: 1e6 + z(el),
        fill: null, radius: 0, line: {w: ow * k, c: rgba(cs.outlineColor), dash: cs.outlineStyle}});
    }
    const fill = fillOf(cs);
    const sides = ['Top', 'Right', 'Bottom', 'Left'].map((side) => ({
      side, w: (parseFloat(cs['border' + side + 'Width']) || 0) * k, c: rgba(cs['border' + side + 'Color']),
      style: cs['border' + side + 'Style']}));
    const live = sides.filter((d) => d.w > 0 && d.c && d.style !== 'none');
    if (!fill && !live.length) continue;
    const radius = Math.min(parseFloat(cs.borderTopLeftRadius) * k || 0, Math.min(r.w, r.h) / 2);
    const uniform = live.length === 4 && live.every((d) => d.w === live[0].w && d.c.join() === live[0].c.join()
      && d.style === live[0].style);
    if (uniform) {
      const t = live[0].w / 2;
      out.items.push({kind: 'box', x: r.x + t, y: r.y + t, w: r.w - 2 * t, h: r.h - 2 * t, z: z(el), fill, radius,
        line: {w: live[0].w, c: live[0].c, dash: live[0].style}});
      continue;
    }
    if (fill) out.items.push({kind: 'box', ...r, z: z(el), fill, radius, line: null});
    for (const d of live) {
      const t = d.w;
      const at = {Top: [r.x, r.y, r.w, t], Bottom: [r.x, r.y + r.h - t, r.w, t],
                  Left: [r.x, r.y, t, r.h], Right: [r.x + r.w - t, r.y, t, r.h]}[d.side];
      out.items.push({kind: 'edge', x: at[0], y: at[1], w: at[2], h: at[3], z: z(el) + 0.5, lw: t, c: d.c, dash: d.style});
    }
  }

  // Text: each block's runs, skipping text inside a nested block, which gets its own box.
  // A chip (an inline box with its own fill or border) keeps its text inside it, so it is a block here.
  const chip = (cs) => fillOf(cs) || ['Top', 'Left'].some((side) =>
    parseFloat(cs['border' + side + 'Width']) > 0 && cs['border' + side + 'Style'] !== 'none');
  const inlineish = (el) => {
    const cs = getComputedStyle(el);
    return /^inline/.test(cs.display) && cs.display !== 'inline-grid' && !chip(cs);
  };
  const blockOf = (node) => {
    let a = node.parentElement;
    while (a && a !== s && inlineish(a)) a = a.parentElement;
    return a;
  };
  // Is a <br> the next thing drawn after text node t (climbing out of the inline elements it ends)?
  const brAfter = (t, b) => {
    for (let n = t; n && n !== b; n = n.parentElement) {
      let x = n.nextSibling;
      while (x && x.nodeType === 3 && !x.textContent.trim()) x = x.nextSibling;
      if (x) return x.nodeName === 'BR';
    }
    return false;
  };
  // A list item's marker, which the page draws outside the text: a bullet, or the item's number.
  const marker = (li) => {
    const type = getComputedStyle(li).listStyleType;
    if (type === 'none' || !li.parentElement) return '';
    if (/^(decimal|decimal-leading-zero)$/.test(type)) {
      const items = [...li.parentElement.children].filter((c) => c.tagName === 'LI');
      return (li.parentElement.start || 1) + items.indexOf(li) + '. ';
    }
    return '• ';
  };
  const blocks = new Map();
  const walker = document.createTreeWalker(s, NodeFilter.SHOW_TEXT);
  for (let t = walker.nextNode(); t; t = walker.nextNode()) {
    const p = t.parentElement;
    if (!p || skip(p) || p.closest('svg, script, style') || !shown(p)) continue;
    const b = blockOf(t);
    if (!t.textContent.trim() && !blocks.has(b)) continue;
    if (!blocks.has(b)) blocks.set(b, []);
    blocks.get(b).push(t);
  }
  // A slide body grown by deck.js carries a CSS zoom that computed font sizes leave out.
  const zoomOf = (el) => el.currentCSSZoom ?? 1;
  for (const [b, texts] of blocks) {
    const range = document.createRange();
    let L = 1e9, T = 1e9, R = -1e9, B = -1e9;
    const runs = [];
    let prev = null;
    for (const t of texts) {
      range.selectNodeContents(t);
      const rects = [...range.getClientRects()];
      for (const q of rects) {
        L = Math.min(L, q.left); T = Math.min(T, q.top); R = Math.max(R, q.right); B = Math.max(B, q.bottom);
      }
      const cs = getComputedStyle(t.parentElement);
      let txt = t.textContent.replace(/\s+/g, ' ');
      // Spans laid side by side with a margin or gap and no space between them: keep a space.
      const gap = prev && rects.length && Math.abs(rects[0].top - prev.top) < 4
        && rects[0].left - prev.right > 0.15 * parseFloat(cs.fontSize) * zoomOf(t.parentElement) * Reveal.getScale();
      if (gap && !/\s$/.test(runs[runs.length - 1].t) && !/^\s/.test(txt)) txt = ' ' + txt;
      if (!runs.length && b.tagName === 'LI') txt = marker(b) + txt.trimStart();
      if (rects.length) prev = rects[rects.length - 1];
      runs.push({t: txt, size: parseFloat(cs.fontSize) * k * zoomOf(t.parentElement), sup: !!t.parentElement.closest('sup'),
        w: +cs.fontWeight, i: cs.fontStyle === 'italic', c: rgba(cs.color), f: fam(cs), fn: face(cs),
        u: /underline/.test(cs.textDecorationLine), ...link(t.parentElement.closest('a')), br: brAfter(t, b)});
    }
    if (L > R) continue;
    const cs = getComputedStyle(b);
    const box = P({left: L, top: T, width: R - L, height: B - T});
    const lh = parseFloat(cs.lineHeight) * k * zoomOf(b);
    const one = box.h < (lh || parseFloat(cs.fontSize) * k * zoomOf(b) * 1.2) * 1.6 && !runs.some((r) => r.br);
    out.items.push({kind: 'text', ...box, z: z(b), runs, align: cs.textAlign, lh: lh || null, one});
  }

  // SVG: drawn natively when it holds text and only parts drawn here (rects, circles, ellipses,
  // straight lines, text); anything else (curves, polygons, <use>, images) makes it a picture.
  const STRAIGHT = /^M\s*([\d.-]+)[ ,]([\d.-]+)\s*L\s*([\d.-]+)[ ,]([\d.-]+)\s*$/;
  const native = (el) => /^(rect|circle|ellipse|line|text|tspan|g|defs|marker|title|desc)$/.test(el.tagName)
    || (el.tagName === 'path' && STRAIGHT.test(el.getAttribute('d') || ''));
  let shots = 0;
  // Images, canvases, videos and embedded pages go in as pictures of themselves.
  for (const media of s.querySelectorAll('img, canvas, video, iframe')) {
    if (skip(media) || !shown(media)) continue;
    media.setAttribute('data-shot', String(shots));
    out.items.push({kind: 'pic', ...P(media.getBoundingClientRect()), z: z(media), shot: shots++});
  }
  for (const svg of s.querySelectorAll('svg')) {
    if (skip(svg) || !shown(svg) || svg.parentElement.closest('svg')) continue;
    const r = P(svg.getBoundingClientRect());
    const parts = [...svg.querySelectorAll('*')].filter((el) => !el.closest('defs, marker'));
    if (!parts.some((el) => el.tagName === 'text' && shown(el)) || !parts.every(native)) {
      svg.setAttribute('data-shot', String(shots));
      out.items.push({kind: 'pic', ...r, z: z(svg), shot: shots++});
      continue;
    }
    const unit = (svg.getBoundingClientRect().width / scale) / (svg.viewBox.baseVal.width || r.w || 1);
    for (const el of parts) {
      if (!/^(rect|circle|ellipse|line|path|text)$/.test(el.tagName)) continue;
      const cs = getComputedStyle(el);
      // A horizontal or vertical line has a zero-height or zero-width box, so lines skip the size test.
      if (el.tagName === 'line' || el.tagName === 'path' ? !visible(cs) : !shown(el)) continue;
      const q = P(el.getBoundingClientRect());
      const sw = (parseFloat(cs.strokeWidth) || 0) * unit;
      const stroke = cs.stroke === 'none' ? null : rgba(cs.stroke);
      const fill = cs.fill === 'none' ? null : rgba(cs.fill);
      const dash = cs.strokeDasharray !== 'none' ? 'dash' : 'solid';
      const ctm = el.getScreenCTM();
      if (el.tagName === 'text') {
        out.items.push({kind: 'text', ...q, z: 2e6 + z(el), runs: [{t: el.textContent, size: parseFloat(cs.fontSize) * unit,
          w: +cs.fontWeight, i: cs.fontStyle === 'italic', c: fill, f: fam(cs), fn: face(cs)}],
          align: cs.textAnchor === 'middle' ? 'center' : cs.textAnchor === 'end' ? 'right' : 'left',
          rot: Math.round(Math.atan2(ctm.b, ctm.a) * 180 / Math.PI), lh: null, one: true});
      } else if (el.tagName === 'line' || el.tagName === 'path') {
        const d = el.tagName === 'line'
          ? `M${el.x1.baseVal.value},${el.y1.baseVal.value} L${el.x2.baseVal.value},${el.y2.baseVal.value}`
          : el.getAttribute('d') || '';
        const m = d.match(STRAIGHT);
        if (!m || !stroke) continue;
        const pt = (x, y) => {
          const p = svg.createSVGPoint(); p.x = +x; p.y = +y;
          const g = p.matrixTransform(ctm);
          return [g.x / scale, g.y / scale];
        };
        const [x1, y1] = pt(m[1], m[2]), [x2, y2] = pt(m[3], m[4]);
        out.items.push({kind: 'line', x1, y1, x2, y2, z: z(el), lw: sw, c: stroke, dash, arrow: !!el.getAttribute('marker-end')});
      } else {
        const rx = el.tagName === 'rect' ? (parseFloat(el.getAttribute('rx')) || 0) * unit : 0;
        // The box is the fill's; an SVG stroke is centred on that edge, as pptx draws it.
        out.items.push({kind: el.tagName === 'rect' ? 'box' : 'oval', x: q.x, y: q.y, w: q.w, h: q.h, z: z(el),
          fill, radius: rx, line: stroke && sw > 0 ? {w: sw, c: stroke, dash} : null});
      }
    }
  }
  return out;
}
