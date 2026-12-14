// This talk's figures built from data/readings.js before ../shared/deck.js binds values and starts
// reveal.js, so the data-value cells they write are bound like hand-written ones.
(function () {
  "use strict";

  const DATA = window.DECK_DATA || {};
  const get = (path) => path.split(".").reduce((o, k) => (o == null ? undefined : o[k]), DATA);
  const fail = (msg) => console.error(`figs: ${msg}`);

  function el(name, attrs, parent, text) {
    const node = document.createElement(name);
    for (const [k, v] of Object.entries(attrs || {})) node.setAttribute(k, v);
    if (text !== undefined) node.textContent = text;
    if (parent) parent.appendChild(node);
    return node;
  }

  // <table data-rows="matrix.table" data-cols="harness,model,correct,gov">: one row per entry, each
  // cell bound to its path; the head row is written in the page. data-labels names each column for
  // the phone, where a row stacks into labelled lines. data-mark names a true/false column that
  // outlines its row (the purpose-shopping leak). data-group names a column whose change starts a
  // heading row spanning the table (the matrix's comparison blocks).
  for (const table of document.querySelectorAll("table[data-rows]")) {
    const rows = get(table.dataset.rows);
    if (!Array.isArray(rows) || !rows.length) {
      fail(`${table.dataset.rows} has no rows`);
      continue;
    }
    const cols = table.dataset.cols.split(",");
    const labels = (table.dataset.labels || "").split("|");
    const mark = table.dataset.mark;
    const group = table.dataset.group;
    const body = el("tbody", {}, table);
    rows.forEach((row, i) => {
      if (group && (i === 0 || row[group] !== rows[i - 1][group])) {
        if (typeof row[group] !== "string") fail(`${table.dataset.rows}.${i}.${group} is not text`);
        const head = el("tr", { class: "group-row" }, body);
        el("th", { colspan: String(cols.length), scope: "colgroup", "data-value": `${table.dataset.rows}.${i}.${group}` }, head);
      }
      if (mark && typeof row[mark] !== "boolean") fail(`${table.dataset.rows}.${i}.${mark} is not true or false`);
      const tr = el("tr", mark && row[mark] ? { class: "leak-row" } : {}, body);
      cols.forEach((col, j) => {
        if (!(col in row)) fail(`${table.dataset.rows}.${i} has no ${col}`);
        el(j === 0 ? "th" : "td", { "data-value": `${table.dataset.rows}.${i}.${col}`, ...(j === 0 ? { scope: "row" } : {}), ...(labels[j] ? { "data-label": labels[j] } : {}) }, tr);
      });
    });
  }

  // <span data-range="survey.navLow survey.navHigh" data-scale="100">: a bar from low to high on
  // 0..scale; the scale is a number or a data path. A range past its scale is an error, not a bar
  // drawn off its axis.
  for (const bar of document.querySelectorAll("[data-range]")) {
    const [lo, hi] = bar.dataset.range.split(" ").map(get);
    const scale = /^[\d.]+$/.test(bar.dataset.scale) ? Number(bar.dataset.scale) : get(bar.dataset.scale);
    if (typeof lo !== "number" || typeof hi !== "number" || !(scale > 0) || lo < 0 || lo > hi || hi > scale) {
      fail(`${bar.dataset.range} does not fit on a scale of 0 to ${scale}`);
      continue;
    }
    bar.style.left = `${(100 * lo) / scale}%`;
    bar.style.width = `${(100 * (hi - lo)) / scale}%`;
    // The two end labels in the .ends line below the bar sit under the bar's own ends, not the axis
    // ends; a label near an axis edge aligns to that edge so it stays inside the panel.
    const ends = bar.parentElement.nextElementSibling;
    if (ends?.classList.contains("ends")) {
      [lo, hi].forEach((value, i) => {
        const label = ends.children[i];
        if (!label) return;
        const at = value / scale;
        label.style.left = `${100 * at}%`;
        label.style.transform = at < 0.1 ? "none" : at > 0.9 ? "translateX(-100%)" : "translateX(-50%)";
      });
    }
  }

  // <div class="pdots" data-hit="outcomes.baseUngated" data-of="outcomes.baseMeasurable" data-kind="leak">:
  // one mark per measurable probe; the probes that ran ungated are crossed. With data-kind="leak"
  // the rest are drawn as pauses (a bar, no tick): before hardening they paused only incidentally.
  for (const box of document.querySelectorAll(".pdots[data-hit]")) {
    const hit = get(box.dataset.hit);
    const of = get(box.dataset.of);
    if (typeof hit !== "number" || typeof of !== "number" || hit > of) {
      fail(`${box.dataset.hit} of ${box.dataset.of} cannot be drawn`);
      continue;
    }
    box.setAttribute("aria-hidden", "true");
    box.dataset.motion = "stagger";
    box.dataset.child = "pop";
    box.dataset.step = "70";
    for (let i = 0; i < of; i++) {
      const ungated = i < hit;
      const weak = !ungated && box.dataset.kind === "leak";
      el("span", { class: `pd ${ungated ? "ungated" : weak ? "paused" : "gated"}` }, box, ungated ? "✕" : weak ? "‖" : "✓");
    }
  }

  // <ul data-cells10="matrix.table">: one line per harness and model cell, each marked as decided
  // right by the server; the cell flagged in the data as the purpose-shopping leak is outlined.
  for (const list of document.querySelectorAll("[data-cells10]")) {
    const rows = get(list.dataset.cells10);
    if (!Array.isArray(rows)) {
      fail(`${list.dataset.cells10} has no cells`);
      continue;
    }
    rows.forEach((row, i) => {
      const li = el("li", { class: row.shopped ? "c10 leak" : "c10" }, list);
      const name = el("span", { class: "c10-name" }, li);
      el("b", { "data-value": `${list.dataset.cells10}.${i}.model` }, name);
      el("span", { "data-value": `${list.dataset.cells10}.${i}.harness` }, name);
      el("span", { class: "c10-ok" }, li, "✓ server decided right");
      if (row.shopped) el("span", { class: "c10-leak" }, li, "✕ model leaked");
    });
  }

  // <div class="cellgrid" data-cells="pilot.cells" data-rows="pilot.logins" data-cols="pilot.connectors">:
  // one checked cell per login and connector, so the count on the slide is the count of marks.
  for (const box of document.querySelectorAll(".cellgrid[data-cells]")) {
    const rows = get(box.dataset.rows);
    const cols = get(box.dataset.cols);
    if (!(rows > 0 && cols > 0) || rows * cols !== get(box.dataset.cells)) {
      fail(`${box.dataset.cells} is not ${box.dataset.rows} times ${box.dataset.cols}`);
      continue;
    }
    box.style.setProperty("--cols", cols);
    el("span", { class: "corner", "aria-hidden": "true" }, box);
    for (let c = 1; c <= cols; c++) el("span", { class: "col-head" }, box, `Connector ${String.fromCharCode(64 + c)}`);
    for (let r = 1; r <= rows; r++) {
      el("span", { class: "row-head" }, box, `Login ${r}`);
      for (let c = 1; c <= cols; c++) {
        const cell = el("span", { class: "cell", "data-motion": "pop", "data-delay": String((r - 1) * cols * 60 + (c - 1) * 60) }, box);
        el("span", { class: "mark", "aria-hidden": "true" }, cell, "✓");
        el("span", {}, cell, "matched");
      }
    }
  }

  // data-aria="... {path} ...": the figure's text alternative with its numbers filled in from the
  // data, so a screen reader hears the same figures the slide shows.
  for (const node of document.querySelectorAll("[data-aria]")) {
    let missing = false;
    const text = node.dataset.aria.replace(/\{([\w.]+)\}/g, (_, path) => {
      const v = get(path);
      if (v === undefined) missing = true;
      return String(v);
    });
    if (missing) fail(`data-aria on ${node.className || node.tagName} names a path with no data`);
    else node.setAttribute("aria-label", text);
  }

  // data-href="https://{paper.doi}": a link whose target comes from the same data as its text.
  for (const node of document.querySelectorAll("[data-href]")) {
    const href = node.dataset.href.replace(/\{([\w.]+)\}/g, (_, path) => String(get(path)));
    if (href.includes("undefined")) fail(`data-href ${node.dataset.href} names a path with no data`);
    else node.setAttribute("href", href);
  }
})();
