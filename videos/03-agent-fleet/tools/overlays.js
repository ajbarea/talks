// Overlays for video 03, one function per scene: t is seconds into the scene in the cut.
// Each returns the HTML for that instant, so render.py can skip frames that do not change.
const c = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ease = x => 1 - Math.pow(1 - c(x), 3);
const p = (t, at, d = 0.4) => ease((t - at) / d);
const r = x => Math.round(x * 1000) / 1000;
const face = n => `<i class="face f${n}"></i>`;
// A box that rises 24 px and fades in at `at`.
const box = (t, at, x, y, w, html, cls = '', style = '') => {
  const k = p(t, at);
  return k <= 0 ? '' : `<div class="box ${cls}" style="left:${r(x)}px;top:${r(y + 24 * (1 - k))}px;width:${w}px;opacity:${r(k)};${style}">${html}</div>`;
};
const badge = (kind, text) => `<b class="badge ${kind}">${text}</b>`;
const term = (t, at, x, y, name, w = 330) => box(t, at, x, y, w,
  `<div class="dots"><s></s><s></s><s></s><em>${name}</em></div><div class="term">$ <u style="opacity:${Math.floor(t * 2) % 2}"></u></div>`, 'win');

// One face per agent, the same in every scene; 1 is the orchestrator.
const WHO = { 'app-a': 2, 'docs-site': 3, api: 4, web: 5, tests: 6, 'app-b': 7 };
const of = label => face(WHO[label.split(' ')[0]]);

const SCENES = {
  s1: t => term(t, 0.55, 70, 70, 'app-a') + term(t, 0.95, 1210, 60, 'docs-site') + term(t, 1.35, 90, 320, 'api')
    + term(t, 1.75, 1540, 180, 'web') + term(t, 2.15, 1210, 300, 'tests'),
  s2: t => {
    const xs = [840, 1190, 1540], at = 3.7;
    let h = '<svg width="1920" height="1080">';
    xs.forEach((x, i) => { const k = p(t, at + i * 0.15, 0.6), x2 = x + 150, y2 = 640;
      if (k > 0) h += `<line x1="1340" y1="395" x2="${r(1340 + (x2 - 1340) * k)}" y2="${r(395 + (y2 - 395) * k)}"/>`; });
    h += '</svg>' + box(t, 0.35, 1080, 220, 520, `${face(1)}<div><h2>orchestrator</h2><p>keeps the to-do list</p></div>`, 'row big');
    xs.forEach((x, i) => {
      const live = t >= 7.0 + i * 0.12;
      h += box(t, at + 0.35 + i * 0.15, x, 640, 300, `${live ? face(i + 2) : '<i class="face empty"></i>'}<div><h3>${['app-a', 'docs-site', 'api'][i]}</h3><p>${live ? 'fresh agent' : 'new task'}</p></div>`, 'row' + (live ? ' blue' : ''));
      const k = c((t - (4.6 + i * 0.4)) / 0.9), e = k * k * (3 - 2 * k), bx = 1340 + (x + 150 - 1340) * e, by = 395 + 215 * e;
      if (k > 0 && k < 1) h += `<div class="note" style="left:${r(bx - 52)}px;top:${r(by - 24)}px">brief</div>`;
    });
    return h;
  },
  s3: t => [0, 1, 2].map(i => {
    const n = ['app-a', 'docs-site', 'api'][i], b = ['fix-login', 'new-page', 'add-tests'][i], k = p(t, 1.95 + i * 0.35);
    return box(t, 0.35 + i * 0.12, 850 + i * 345, 300, 320, `${face(i + 2)}<h3>${n}</h3><div class="folder" style="opacity:${r(k)};transform:scale(${r(0.9 + 0.1 * k)})"><svg viewBox="0 0 24 24"><path d="M2 6h7l2 2h11v11H2z"/></svg>${n} / ${b}</div>`, 'col');
  }).join('') + box(t, 5.15, 850, 760, 1010, '<b>git worktree</b> = a separate copy of the code on its own branch', 'cap'),
  s4: t => {
    const from = [[1210, 60], [1540, 180], [1210, 300], [1560, 440], [1230, 560]], k = c((t - 1.9) / 0.9), e = k * k * (3 - 2 * k);
    return Object.keys(WHO).slice(0, 5).map((n, i) => term(t, 0.2 + i * 0.12, from[i][0] + (1560 - from[i][0]) * e, from[i][1] + (30 + i * 172 - from[i][1]) * e, n, 320)).join('')
      + box(t, 2.75, 660, 975, 860, '<b>Claude Code</b> sessions, running in the background', 'cap');
  },
  s5: t => {
    const k = p(t, 2.9), fill = 62 * p(t, 3.3, 1.6);
    return box(t, 0.45, 1240, 170, 600, `<h2>klepsydra</h2>${t >= 1.25 ? badge('blue', 'open source') : ''}`, 'row big between')
      + (k > 0 ? `<div class="usage" style="transform:translateY(${r(-90 * (1 - k))}px)"><s style="width:${r(fill)}%"></s></div>` : '') + box(t, 4.5, 60, 72, 210, 'usage used', 'cap tight')
      + ['orange', 'blue', 'green', 'blue', 'green'].map((ring, i) => box(t, 6.35 + i * 0.13, 1240 + i * 126, 330, 96, face(i + 2), `plain ${ring} ring`)).join('');
  },
  s6: t => {
    let h = ''; const k = c((t - 0.95) / 0.8);
    if (k > 0 && k < 1) h += `<div class="ripple" style="left:${r(900 - 260 * k)}px;top:${r(560 - 260 * k)}px;width:${r(520 * k)}px;height:${r(520 * k)}px;opacity:${r(1 - k)}"></div>`;
    const cards = [['app-a / fix-login', 'tests pass, opening the pull request', 'blue', 'working'], ['docs-site / new-page', 'which title do you prefer?', 'orange', 'needs you'], ['api / add-tests', 'merged, all checks green', 'green', 'done'],
      ['web / dark-mode', 'comparing the two themes', 'blue', 'working'], ['tests / speed-up', 'the suite now runs in parallel', 'green', 'done'], ['app-b / search', 'reading the index code', 'blue', 'working']];
    const on = [t >= 4.6 && t < 5.45, t >= 5.45 && t < 6.75, t >= 6.75];
    cards.forEach((q, i) => {
      const at = 1.7 + i * 0.1, x = 850 + (i % 3) * 345, y = 230 + Math.floor(i / 3) * 330;
      h += box(t, at, x, y, 325, `<div class="top">${of(q[0])}<span class="${on[0] ? 'hot' : ''}">${badge(q[2], q[3])}</span></div><h4 class="${on[1] ? 'hot' : ''}">${q[0]}</h4><p class="${on[2] ? 'hot' : ''}">${q[1]}</p>`, 'card', `transform:perspective(900px) rotateX(${r(70 * (1 - p(t, at, 0.5)))}deg)`);
    });
    return h;
  },
  s7: t => [['orange', '! needs you', 2.64, ['docs-site', 'web']], ['blue', '… working', 4.74, ['app-a', 'api']], ['green', '✓ done', 6.62, ['tests', 'app-b']]].map(([k, l, at, f], i) => {
    const lit = t >= at, y = 215 + i * 215;
    return f.map((n, j) => box(t, 0.3 + i * 0.35 + j * 0.1, 1190 + j * 345, y, 330, `${of(n)}<div><h3>${n}</h3><p>${['has a question', 'writing code', 'merged'][i]}</p></div>`, 'row ' + (lit ? k + ' glow' : ''))).join('')
      + (lit ? `<div class="box plain" style="left:930px;top:${y + 26}px;width:250px;opacity:${r(p(t, at, 0.3))}">${badge(k + ' xl', l)}</div>` : '');
  }).join(''),
  s8: t => {
    const back = t >= 4.95, k = c((t - 3.3) / 1.4), m = 150 * (k * k * (3 - 2 * k)), hh = 12 + Math.floor((30 + m) / 60), mm = Math.floor((30 + m) % 60);
    const clock = `<svg class="clock" viewBox="0 0 100 100"><circle cx="50" cy="50" r="44"/><line x1="50" y1="50" x2="50" y2="18" transform="rotate(${r((30 + m) * 6)} 50 50)"/><line class="hr" x1="50" y1="50" x2="50" y2="28" transform="rotate(${r((30 + m) / 2)} 50 50)"/></svg>`;
    return box(t, 0.9, 1240, 150, 600, `${of('web')}<div><h2>web / dark-mode</h2><p>${back ? 'resumed' : 'usage limit: resets at 3:00 PM'}</p></div>`, 'row big ' + (back ? 'blue glow' : 'dim'))
      + box(t, 2.4, 1240, 350, 600, `${clock}<div><h2>${hh > 12 ? hh - 12 : hh}:${String(mm).padStart(2, '0')} PM</h2><p>background service</p></div>`, 'row big');
  },
  s9: t => {
    const k = c((t - 4.15) / 0.8), e = k * k * (3 - 2 * k), x = 860 + 560 * e, y = 470 - 60 * Math.sin(Math.PI * k);
    return box(t, 0.45, 850, 230, 400, `${face(2)}<div><h3>app-a</h3><p>wrote the change</p></div>`, 'row')
      + box(t, 2.4, 1410, 230, 420, `${of('app-b')}<div><h3>reviewer</h3><p>another agent</p></div><svg class="lens" viewBox="0 0 24 24"><circle cx="10" cy="10" r="6"/><line x1="15" y1="15" x2="21" y2="21"/></svg>`, 'row' + (k >= 1 ? ' blue glow' : ''))
      + box(t, 0.7, x, y, 380, '<h3>pull request</h3><p>+48 −12 · app-a / fix-login</p>', 'card pr')
      + box(t, 5.95, 850, 760, 980, 'the reviewer did not write this code', 'cap');
  },
  s10: t => [['runs the main claim', 2.45], ['traces what uses the code', 4.3], ['checks a list of known bug types', 6.4]].map(([l, at], i) =>
    box(t, at, 900, 260 + i * 190, 880, `<svg class="tick" viewBox="0 0 24 24"><path d="M4 13l5 5L20 6" style="stroke-dashoffset:${r(26 * (1 - p(t, at + 0.2, 0.5)))}"/></svg><h2>${l}</h2>`, 'row big')).join(''),
  s11: t => {
    const shut = c((t - 4.25) / 0.16), stop = t >= 4.41, k = c((t - 3.5) / 0.9), red = t >= 5.7;
    const x = 2000 - 400 * p(t, 0.6, 0.7) - 160 * k * k + (stop ? 26 * Math.exp(-(t - 4.41) * 9) : 0), g = p(t, 0.45);
    const line = (w, bad) => `<s class="${bad && red ? 'bad' : ''}" style="width:${w}%"></s>`;
    return box(t, 3.2, 1240, 60, 600, `<h2>techne</h2>${badge('blue', 'open source')}`, 'row big between')
      + `<div class="box card code ${red ? 'redc' : ''}" style="left:${r(x)}px;top:300px;width:330px"><h3>commit</h3>${line(82)}${line(64)}${line(90, 1)}${line(48)}</div>`
      + `<div class="gate ${stop ? 'shut' : ''}" style="opacity:${r(g)}"><s style="height:${r(60 + 140 * shut)}px"></s><s style="height:${r(60 + 140 * shut)}px"></s></div>`
      + box(t, 2.0, 1240, 670, 600, 'a check in code', 'cap');
  },
  s12: t => {
    const red = t >= 0.9; let h = '<div class="lights" style="opacity:' + r(p(t, 0, 0.3)) + '">';
    for (let i = 0; i < 8; i++) h += `<s class="${red && i === 5 ? 'red' : ''}"></s>`;
    return h + '</div>' + box(t, 1.0, 1360, 375, 470, '<h3>check failed on GitHub</h3>', 'card redc') + box(t, 3.75, 1360, 485, 470, `<div class="row0">${of('app-b')}<div><h3>cause found</h3><p>a renamed setting in one test</p></div></div>`, 'card')
      + box(t, 5.3, 850, 700, 980, `<h2>Needs you</h2><p class="li">Pick a title for the new page</p><p class="li new" style="opacity:${r(p(t, 6.85))}">One check is still red: tests</p>`, 'card orange');
  },
  s13: t => box(t, 0.45, 1290, 130, 540, ['tokens used|1,240,000|1.25', 'lines changed|3,150|1.75', 'blocked actions|14|2.4'].map(s => {
      const [l, v, at] = s.split('|'), n = Math.round(+v.replace(/,/g, '') * p(t, +at, 0.9));
      return `<div class="tot"><span>${l}</span><strong>${n.toLocaleString('en-US')}</strong></div>`; }).join('') + '<small>example numbers</small>', 'card')
    + box(t, 5.4, 1290, 560, 540, `<svg class="lock" viewBox="0 0 24 24"><path d="M7 11V8a5 5 0 0 1 10 0v3" transform="translate(0 ${r(-3 * (1 - p(t, 5.7, 0.25)))})"/><rect x="5" y="11" width="14" height="10" rx="2"/></svg><h3>stays on this machine</h3>`, 'row green'),
  s14: t => [['Which title?', 5.3, 'docs-site'], ['Merge this one?', 5.9, 'web'], ['Start the next task?', 6.5, 'tests']].map(([q, at, who], i) => {
    const ok = t >= at;
    return box(t, 1.5 + i * 0.25, 120 + i * 570, 850, 540, `${of(who)}<div><h3>${q}</h3>${badge(ok ? 'green' : 'orange', ok ? '✓ answered' : '! needs you')}</div>`, 'row ' + (ok ? 'green' : 'orange'));
  }).join(''),
  s15: t => box(t, 0.35, 150, 850, 790, `<div><h2>klepsydra</h2><p>github.com/ajbarea/klepsydra</p></div>`, 'row big')
    + box(t, 0.65, 980, 850, 790, `<div><h2>techne</h2><p>github.com/ajbarea/techne</p></div>`, 'row big')
    + box(t, 6.9, 1330, 690, 440, 'Comment below', 'cap pill'),
};
window.draw = (s, t) => { document.getElementById('o').innerHTML = SCENES[s](t); };
window.html = (s, t) => SCENES[s](t);
