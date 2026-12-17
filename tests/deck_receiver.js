// Runs shared/deck.js against a stub DOM and checks what a speaker-view preview (?receiver) registers.
// A preview is never a phone: it must not reload when the window crosses a phone line, and must not build the rail.
// Run with: node tests/deck_receiver.js
"use strict";

const fs = require("fs");
const path = require("path");
const vm = require("vm");

const SOURCE = fs.readFileSync(path.join(__dirname, "..", "shared", "deck.js"), "utf8");

function element() {
  const node = {
    dataset: {},
    children: [],
    style: { setProperty() {} },
    classList: { add() {}, remove() {} },
    setAttribute() {},
    addEventListener() {},
    appendChild(child) {
      this.children.push(child);
      return child;
    },
    querySelector: () => null,
    querySelectorAll: () => [],
    getClientRects: () => [{}],
    getBoundingClientRect: () => ({ top: 0, bottom: 0 }),
  };
  return node;
}

// Loads deck.js with the given query string and reports what it registered.
function load(search, { narrowMatches = false, shortMatches = false } = {}) {
  const mediaListeners = [];
  const revealEvents = [];
  const scripts = [];
  const section = element();
  section.dataset.chapter = "Intro";
  const head = element();
  let config = null;
  const plugins = [];
  const reveal = {
    registerPlugin: (plugin) => plugins.push(plugin),
    initialize: (options) => {
      config = options;
      return { then: (fn) => fn() };
    },
    on: (name) => revealEvents.push(name),
    getIndices: () => ({ h: 0, v: 0 }),
    getCurrentSlide: () => null,
    getScale: () => 1,
    getSlides: () => [],
    getTotalSlides: () => 0,
  };
  const context = {
    window: { DECK_DATA: {} },
    location: { search, hash: "" },
    innerWidth: shortMatches ? 844 : 1280,
    innerHeight: shortMatches ? 390 : 720,
    console,
    Reveal: reveal,
    MutationObserver: class {
      observe() {}
    },
    matchMedia: (q) => ({
      matches: q === "(max-width: 600px)" ? narrowMatches : q.startsWith("(max-height: 500px)") ? shortMatches : false,
      addEventListener: (type, fn) => mediaListeners.push(type),
    }),
    document: {
      head,
      documentElement: element(),
      querySelectorAll: (sel) => (sel.includes("section[data-chapter]") ? [section] : []),
      querySelector: () => element(),
      createElement: (tag) => {
        const el = element();
        if (tag === "script") scripts.push(el);
        return el;
      },
      createElementNS: () => element(),
    },
  };
  vm.runInNewContext(SOURCE, context);
  return {
    mediaListeners,
    revealEvents,
    scripts,
    context,
    getConfig: () => config,
    plugins,
  };
}

function main() {
  const preview = load("?receiver");
  const audience = load("");
  const phone = load("", { narrowMatches: true });
  // A phone on its side (short coarse landscape) cannot open the speaker view either.
  const landscape = load("", { shortMatches: true });
  const print = load("?print-pdf");

  const failures = [];
  const check = (ok, message) => {
    if (!ok) failures.push(message);
  };

  check(preview.mediaListeners.length === 0, `speaker-view preview registered ${preview.mediaListeners.length} viewport reload listener(s), expected 0`);
  check(!preview.revealEvents.includes("resize"), "speaker-view preview built the chapter rail (Reveal resize hook registered), expected none");
  // The audience deck reloads when the screen crosses either line: narrow portrait, or a phone on its side.
  check(audience.mediaListeners.length === 2, `audience deck registered ${audience.mediaListeners.length} viewport listener(s), expected 2`);
  check(audience.revealEvents.includes("resize"), "audience deck did not build the chapter rail, expected it");
  check(typeof audience.getConfig().keyboard?.[79] === "function", "audience deck's O key does not open the slide grid");
  check(preview.getConfig().keyboard === undefined, "speaker-view preview bound the slide grid's O key, expected none");

  // Only a desktop audience deck fetches notes.js: phones, previews and print exports never open the speaker view.
  for (const [name, run] of [["phone", phone], ["landscape phone", landscape], ["speaker-view preview", preview], ["print export", print]]) {
    check(run.scripts.length === 0, `${name} injected ${run.scripts.length} script(s), expected 0`);
  }
  for (const run of [phone, landscape, preview, print, audience]) {
    check(!run.getConfig()?.plugins?.length, "Reveal.initialize got a plugin list; notes.js registers itself when it loads");
  }

  // The desktop deck starts reveal.js at once, then registers RevealNotes when notes.js arrives.
  check(audience.getConfig() !== null, "desktop waited on notes.js before Reveal.initialize");
  check(audience.scripts.length === 1 && /notes\.js$/.test(audience.scripts[0].src || ""), "desktop did not inject notes.js");
  check(audience.plugins.length === 0, "desktop registered a plugin before notes.js loaded");
  audience.context.RevealNotes = { id: "notes" };
  audience.scripts[0].onload();
  check(audience.plugins.length === 1 && audience.plugins[0].id === "notes", "desktop did not register RevealNotes after onload");

  // A notes.js that fails to load leaves the deck running, without the plugin.
  const broken = load("");
  const logged = [];
  const quiet = console.error;
  console.error = (m) => logged.push(m);
  broken.scripts[0].onerror();
  broken.scripts[0].onload();
  console.error = quiet;
  check(broken.getConfig() !== null && broken.plugins.length === 0, "desktop registered a plugin after notes.js failed");
  check(logged.length === 2, `a failed notes.js load logged ${logged.length} error(s), expected 2`);

  if (failures.length) {
    for (const message of failures) console.error(`FAIL: ${message}`);
    process.exit(1);
  }
  console.log("OK: speaker-view previews, phone notes skip, and async notes init order verified");
}

main();
