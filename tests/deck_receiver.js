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
function load(search, { narrowMatches = false, shortMatches = false, preloadNotes = true } = {}) {
  const mediaListeners = [];
  const revealEvents = [];
  const scripts = [];
  const section = element();
  section.dataset.chapter = "Intro";
  const head = element();
  let config = null;
  const reveal = {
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
    ...(preloadNotes ? { RevealNotes: { id: "notes" } } : {}),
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
  };
}

async function main() {
  const preview = load("?receiver");
  const audience = load("");
  const phone = load("", { narrowMatches: true, preloadNotes: false });
  const phonePreloaded = load("", { narrowMatches: true, preloadNotes: true });
  const asyncDesktop = load("", { narrowMatches: false, preloadNotes: false });
  const asyncPreview = load("?receiver", { narrowMatches: true, preloadNotes: false });
  // A phone on its side (short coarse landscape) cannot open the speaker view either.
  const landscape = load("", { shortMatches: true, preloadNotes: false });
  const landscapePreview = load("?receiver", { shortMatches: true, preloadNotes: false });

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

  // Phone skips notes.js injection and registers no notes plugin.
  check(phone.scripts.length === 0, `phone injected ${phone.scripts.length} script(s), expected 0`);
  check(phone.getConfig()?.plugins?.length === 0, "phone registered a plugin, expected []");
  check(phonePreloaded.getConfig()?.plugins?.length === 0, "phone registered preloaded RevealNotes, expected []");
  check(landscape.scripts.length === 0, `landscape phone injected ${landscape.scripts.length} script(s), expected 0`);
  check(landscape.getConfig()?.plugins?.length === 0, "landscape phone registered a plugin, expected []");

  // Desktop and ?receiver inject notes.js and wait for onload before Reveal.initialize.
  for (const [name, run] of [["desktop", asyncDesktop], ["receiver", asyncPreview], ["landscape receiver", landscapePreview]]) {
    check(run.scripts.length === 1 && /notes\.js$/.test(run.scripts[0].src || ""), `${name} did not inject notes.js`);
    check(run.getConfig() === null, `${name} called Reveal.initialize before notes.js finished loading`);
    run.context.RevealNotes = { id: "notes" };
    run.scripts[0].onload();
    await new Promise((r) => setImmediate(r));
    const plugins = run.getConfig()?.plugins || [];
    check(plugins.length === 1 && plugins[0].id === "notes", `${name} did not register RevealNotes after onload`);
  }

  // A notes.js that fails to load still starts the deck, without the plugin.
  const broken = load("", { preloadNotes: false });
  const quiet = console.error;
  console.error = () => {};
  broken.scripts[0].onerror();
  await new Promise((r) => setImmediate(r));
  console.error = quiet;
  check(broken.getConfig() !== null, "desktop never called Reveal.initialize after notes.js failed to load");
  check(broken.getConfig()?.plugins?.length === 0, "desktop registered a plugin after notes.js failed to load");

  if (failures.length) {
    for (const message of failures) console.error(`FAIL: ${message}`);
    process.exit(1);
  }
  console.log("OK: speaker-view previews, phone notes skip, and async notes init order verified");
}

main();
