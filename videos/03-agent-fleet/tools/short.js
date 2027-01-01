// Overlays for the Short (1080x1920), after overlays.js: t is seconds into the scene in the cut.
// Nothing sits over the face (y 330 to 760), above y 135 or below y 1320, where a phone covers it,
// and the cards from y 790 down stop by x 955, left of YouTube's buttons.
const CARDS = [['docs-site', 'asks you'], ['web', 'asks you'], ['app-a', 'writing code'], ['api', 'writing code'], ['tests', 'merged'], ['app-b', 'merged']];
const ROWS = [['orange', '! needs you'], ['blue', '… working'], ['green', '✓ done']];
const smooth = k => k * k * (3 - 2 * k);
const head = (t, at, html, w = 760) => box(t, at, (1080 - w) / 2, 140, w, html, 'row mid');
// A caption of the spoken words, a few at a time: [from, to, text].
const say = (t, lines) => lines.filter(([a, b]) => t >= a && t < b).map(([, , s]) => `<div class="say"><b>${s}</b></div>`).join('');

// Times come from AT[scene], written from each take's words, so a retake moves the numbers only.
Object.assign(SCENES, {
  S1: t => term(t, 0.1, 24, 150, 'app-a', 300) + term(t, 0.5, 756, 150, 'docs-site', 300) + term(t, 0.9, 24, 420, 'api', 300)
    + term(t, 1.3, 756, 420, 'web', 300) + term(t, 1.7, 390, 900, 'tests', 300) + say(t, AT.S1.say),
  S2: t => {
    const { card, brief, folder } = AT.S2;
    return head(t, 0.3, `${face(1)}<div><h2>orchestrator</h2><p>keeps the to-do list</p></div>`)
      + [0, 1, 2].map(i => {
        const n = ['app-a', 'docs-site', 'api'][i], b = ['fix-login', 'new-page', 'add-tests'][i], x = 24 + i * 314, k = p(t, folder + i * 0.25);
        const q = c((t - brief - i * 0.3) / 0.8), e = smooth(q), from = [190, 890, 890][i], to = x + 151;
        // The notes run down the sides, and only turn in once they are below the chin.
        const ny = 300 + 560 * e, nx = from + (to - from) * smooth(c((e - 0.75) / 0.25));
        return box(t, card + i * 0.12, x, 860, 303, `${face(i + 2)}<h3>${n}</h3><div class="folder" style="opacity:${r(k)};transform:scale(${r(0.9 + 0.1 * k)})"><svg viewBox="0 0 24 24"><path d="M2 6h7l2 2h11v11H2z"/></svg>${n} / ${b}</div>`, 'col')
          + (q > 0 && q < 1 ? `<div class="note" style="left:${r(nx - 52)}px;top:${r(ny)}px">brief</div>` : '');
      }).join('') + say(t, AT.S2.say);
  },
  // The counting hand is up at the right, from x 730: every card stays left of it.
  S3: t => {
    const { name, grid, lit } = AT.S3, sort = smooth(c((t - lit[0] + 0.5) / 0.5)), mix = [3, 0, 4, 1, 5, 2];
    return head(t, name, `<h2>klepsydra</h2>${badge('blue', 'open source')}`, 620)
      + CARDS.map(([n, s], i) => {
        const row = Math.floor(i / 2), m = mix[i], on = t >= lit[row];
        const x = (24 + (m % 2) * 354) * (1 - sort) + (230 + (i % 2) * 250) * sort;
        const y = 790 + (Math.floor(m / 2) * (1 - sort) + row * sort) * 140;
        return box(t, grid + i * 0.08, x, y, r(345 - 102 * sort), `${of(n)}<div><h3>${n}</h3><p>${s}</p></div>`, 'row slim tiny ' + (on ? ROWS[row][0] + ' glow' : ''));
      }).join('')
      + ROWS.map(([k, l], i) => t >= lit[i] ? `<div class="box plain" style="left:24px;top:${r(808 + i * 140)}px;width:200px;opacity:${r(p(t, lit[i], 0.3))}">${badge(k + ' lg', l)}</div>` : '').join('')
      + say(t, AT.S3.say);
  },
  S4: t => {
    const { pr, check, commit, gate } = AT.S4, k = smooth(c((t - pr - 0.7) / 0.8)), out = 1 - p(t, commit - 0.35, 0.3);
    const ok = t >= check, shut = c((t - gate) / 0.16), stop = t >= gate + 0.16, red = t >= gate + 0.6;
    const x = 1100 - 400 * p(t, commit, 0.6) - 150 * c((t - gate + 0.6) / 0.76) ** 2 + (stop ? 24 * Math.exp(-(t - gate - 0.16) * 9) : 0);
    const line = (w, bad) => `<s class="${bad && red ? 'bad' : ''}" style="width:${w}%"></s>`;
    return (out > 0 ? `<div style="opacity:${r(out)}">` + box(t, pr - 0.3, 40, 800, 445, `${face(2)}<div><h3>app-a</h3><p>wrote the change</p></div>`, 'row')
      + box(t, pr, 500, 800, 445, `${of('app-b')}<div><h3>reviewer</h3><p>another agent</p></div>`, 'row' + (ok ? ' green glow' : ''))
      + box(t, pr + 0.2, 45 + 460 * k, 985 - 30 * Math.sin(Math.PI * k), 430, `<div class="top"><h3>pull request</h3>${ok ? badge('green', '✓ reviewed') : ''}</div><p>+48 −12 · app-a / fix-login</p>`, 'card pr') + '</div>' : '')
      + (t >= commit - 0.1 ? `<div class="box card code ${red ? 'redc' : ''}" style="left:${r(x)}px;top:850px;width:380px"><h3>commit</h3>${line(82)}${line(64)}${line(90, 1)}${line(48)}</div>`
        + `<div class="gate ${stop ? 'shut' : ''}" style="left:480px;top:790px;opacity:${r(p(t, commit - 0.1))}"><s style="height:${r(60 + 140 * shut)}px"></s><s style="height:${r(60 + 140 * shut)}px"></s></div>`
        + box(t, commit + 0.2, 40, 930, 400, 'a check in code', 'cap') : '') + say(t, AT.S4.say);
  },
  S5: t => box(t, AT.S5.ask, 340, 150, 400, 'Comment below', 'cap pill')
    + ['app-a', 'docs-site', 'api'].map((n, i) => term(t, AT.S5.loop + i * 0.3, [24, 756, 24][i], [150, 150, 420][i], n, 300)).join('') + say(t, AT.S5.say),
});
