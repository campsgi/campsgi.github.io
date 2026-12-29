/* ============================================================
   Silver Gan Israel — website search
   Reads the site's own pages when someone opens the search box, so
   edits to a page show up in search on their own. Nothing to update,
   unless you add a new page: then add its file name to PAGES.
   ============================================================ */
(function () {
  /* ---- SETTINGS (safe to edit) ---- */
  const POPULAR = ["Tuition", "Dates & hours", "Bus stops", "Lunch", "Swimming", "Scholarships", "Extended care"];

  const PAGES = ["index", "about", "programs", "dates", "pricing", "tour", "contact", "faq", "handbook",
    "lunch", "transportation", "events", "photos", "songs", "refer", "support", "staff", "privacy"];

  // Links that leave the website: [title, description, address, extra words that should find it]
  const LINKS = [
    ["Register / log in", "Sign up for camp or open your family account on UltraCamp.", SITE.registerUrl, "registration enroll signup account login payment pay balance"],
    ["Camp store", "Camp shirts, caps, water bottles and more.", "https://www.ultracamp.com/store/productCategories.aspx?idCamp=407&campCode=sgi", "swag shirt gear buy clothes"],
    ["Donate to scholarships", "Help a child come to camp.", SITE.donateUrl, "donation give giving"],
    ["Camp guide", "Flip through the camp booklet.", "https://7945075f.flowpaper.com/Booklet55x85incheswithLinks/#page=1", "brochure booklet"]
  ];

  // If someone types the first word, also look for the others.
  const ALSO = {
    price: ["tuition", "cost"], cost: ["tuition"], fee: ["tuition", "cost"], rate: ["tuition"], money: ["tuition"],
    aid: ["scholarship"], financial: ["scholarship"], grant: ["scholarship"],
    schedule: ["dates", "hours"], calendar: ["dates", "weeks"], time: ["hours"],
    aftercare: ["extended"], beforecare: ["extended"], transportation: ["bus"], busing: ["bus"],
    food: ["lunch"], nut: ["peanut"], allergy: ["peanut", "allergies"], pool: ["swim"], swimming: ["swim"],
    job: ["staff"], work: ["staff"], counselor: ["staff"], apply: ["staff"], application: ["staff"],
    phone: ["call"], address: ["willow"], location: ["willow"], map: ["willow"], visit: ["tour"],
    medicine: ["medication"], ill: ["sick"], donate: ["donation"], picture: ["photos"], enroll: ["register"],
    signup: ["register"], age: ["grade", "entering"], music: ["songs"], preschool: ["kiddy"]
  };
  const SKIP = new Set("a an and are at can do does for how i in is it me my of on or our the there to what when where who you your".split(" "));

  /* ---- Reading the pages ---- */
  const clean = s => s.replace(/\s+/g, " ").trim();
  const norm = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[\u2018\u2019']/g, "");
  const words = s => norm(s).split(/[^a-z0-9]+/).filter(Boolean);

  // Text with a space between blocks, so "Lunch" and "Menu" in separate boxes don't run together
  function textOf(node) {
    const out = [];
    (function walk(n) {
      if (n.nodeType === 3) { out.push(n.data); return; }
      if (n.nodeType !== 1 || /^(SCRIPT|STYLE|FORM|IFRAME|NOSCRIPT)$/.test(n.tagName) || n.getAttribute("aria-hidden") === "true") return;
      const inline = /^(A|B|I|EM|STRONG|SPAN|SMALL)$/.test(n.tagName);
      if (!inline) out.push(" ");
      n.childNodes.forEach(walk);
      if (!inline) out.push(" ");
    })(node);
    return clean(out.join(""));
  }

  function entry(title, text, href, where, extra, boost) {
    return { title, text, href, where, boost: boost || 0, tw: words(title), xw: words(text + " " + (extra || "")) };
  }

  function readPage(name, html) {
    const doc = new DOMParser().parseFromString(html, "text/html");
    const main = doc.querySelector("main");
    if (!main) return [];
    const page = name === "index" ? "Home" : clean(doc.title.split("|")[0]);
    const url = name === "index" ? "/" : "/" + name + ".html";
    const desc = doc.querySelector('meta[name="description"]');
    const list = [entry(page, desc ? clean(desc.content) : "", url, "", "", name === "index" ? 0 : 6)];
    const heads = [...main.querySelectorAll("h2, h3, summary")];
    const lead = [];
    // Everything between one heading and the next belongs to that heading
    const walker = doc.createTreeWalker(main, NodeFilter.SHOW_ELEMENT);
    const parts = new Map(heads.map(h => [h, []]));
    let cur = null;
    for (let n = walker.nextNode(); n;) {
      if (parts.has(n)) cur = n;
      const solid = !n.querySelector("h2, h3, summary");
      if (solid) {
        if (!parts.has(n)) (cur ? parts.get(cur) : lead).push(textOf(n));
        let next = walker.nextSibling();
        while (!next && walker.parentNode()) next = walker.nextSibling();
        n = next;
      } else n = walker.nextNode();
    }
    list[0].xw = list[0].xw.concat(words(lead.join(" ")));
    list[0].more = clean(lead.join(" "));
    heads.forEach(h => {
      const title = textOf(h), text = clean(parts.get(h).join(" "));
      if (title && text) list.push(entry(title, text, url + "#find=" + encodeURIComponent(title), page));
    });
    return list;
  }

  let index = null;
  function load() {
    if (!index) {
      index = Promise.all(PAGES.map(p =>
        fetch(p === "index" ? "/" : "/" + p + ".html")
          .then(r => r.ok ? r.text() : "").then(t => t ? readPage(p, t) : []).catch(() => [])
      )).then(all => {
        const list = all.flat();
        if (!list.length) { index = null; return []; }   // no connection: try again next time
        LINKS.forEach(l => { const e = entry(l[0], l[1], l[2], "", l[3], 6); e.ext = true; list.push(e); });
        return list;
      });
    }
    return index;
  }

  /* ---- Finding ---- */
  const stem = w => w.length > 4 && w.endsWith("ies") ? w.slice(0, -3) : w.length > 3 && w.endsWith("s") && !w.endsWith("ss") && !w.endsWith("us") ? w.slice(0, -1) : w;

  // Letters to add, drop, change or swap to turn one word into another
  function distance(a, b) {
    const d = [...Array(a.length + 1)].map((_, i) => [i]);
    for (let j = 1; j <= b.length; j++) d[0][j] = j;
    for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) {
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
    }
    return d[a.length][b.length];
  }

  function terms(query, list) {
    let q = words(query);
    const main = q.filter(w => !SKIP.has(w));
    if (main.length) q = main;
    let vocab = null;
    return q.map(w => {
      let s = stem(w);
      const known = t => ALSO[t] || list.some(e => e.tw.some(x => x.startsWith(t)) || e.xw.some(x => x.startsWith(t)));
      if (s.length > 4 && !known(s)) {                    // probably a typo: use the closest word on the site
        vocab = vocab || new Set(list.flatMap(e => e.tw.concat(e.xw)).concat(Object.keys(ALSO)));
        let best = null, bd = s.length > 7 ? 3 : 2;
        vocab.forEach(v => {
          if (v.length < 4 || Math.abs(v.length - w.length) > 2) return;
          const n = distance(w, v);
          if (n < bd) { bd = n; best = v; }
        });
        if (best) s = stem(best);
      }
      return { w: s, also: (ALSO[s] || []).map(stem) };
    });
  }

  function find(query, list) {
    const ts = terms(query, list);
    if (!ts.length) return { hits: [], marks: [] };
    const hit = (ws, t) => ws.some(x => x === t || stem(x) === t) ? 1 : t.length > 1 && ws.some(x => x.startsWith(t)) ? .7 : 0;
    const scored = [];
    list.forEach(e => {
      let score = 0, found = 0;
      ts.forEach(t => {
        const best = Math.max(hit(e.tw, t.w) * 12, hit(e.xw, t.w) * 4, ...t.also.map(a => Math.max(hit(e.tw, a) * 9, hit(e.xw, a) * 2)));
        if (best > 0) { found++; score += best; }
      });
      if (!found) return;
      if (norm(e.title).startsWith(norm(query.trim()))) score += 6;
      scored.push({ e, found, score: score + (score >= 6 * found ? e.boost : 0) });
    });
    // Prefer results with every word; loosen up only if there are none
    const most = Math.max(0, ...scored.map(s => s.found));
    const hits = scored.filter(s => s.found === most).sort((a, b) => b.score - a.score).slice(0, 12).map(s => s.e);
    return { hits, marks: ts.flatMap(t => [t.w, ...t.also]) };
  }

  /* ---- Showing ---- */
  function marked(node, text, marks) {
    const m = marks.filter(x => x.length > 1).map(x => x.replace(/[^a-z0-9]/g, "")).filter(Boolean);
    if (!m.length) { node.textContent = text; return node; }
    const re = new RegExp("\\b(?:" + m.join("|") + ")[a-z0-9]*", "gi");
    let at = 0;
    for (const x of text.matchAll(re)) {
      node.append(text.slice(at, x.index), el("mark", null, x[0]));
      at = x.index + x[0].length;
    }
    node.append(text.slice(at));
    return node;
  }

  function snippet(e, marks) {
    const MAX = 130;
    const re = marks.length ? new RegExp("\\b(?:" + marks.join("|") + ")", "i") : null;
    let text = e.text;
    if (re && e.more && !re.test(text) && re.test(e.more)) text = e.more;
    if (text.length <= MAX) return text;
    const pos = re ? text.search(re) : 0;
    let from = pos > 80 ? text.indexOf(" ", pos - 45) + 1 : 0;
    let to = from + MAX >= text.length ? text.length : text.lastIndexOf(" ", from + MAX);
    return (from ? "…" : "") + text.slice(from, to) + (to < text.length ? "…" : "");
  }

  const ICON = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>';
  const box = el("dialog", { class: "search-box", "aria-label": "Search the website" });
  const form = el("form", { class: "search-top", role: "search" });
  form.innerHTML = ICON;
  const input = el("input", { type: "search", placeholder: "Search the website", "aria-label": "Search the website", autocomplete: "off", enterkeyhint: "search" });
  const close = el("button", { type: "button", class: "search-x", "aria-label": "Close search" }, "×");
  form.append(input, close);
  const status = el("p", { class: "hp", role: "status" });
  const out = el("div", { class: "search-list" });
  box.append(form, status, out);
  document.body.appendChild(box);

  function showPopular() {
    status.textContent = "";
    const chips = el("div", { class: "search-chips" });
    POPULAR.forEach(p => {
      const b = el("button", { type: "button" }, p);
      b.addEventListener("click", () => { input.value = p; show(); });
      chips.appendChild(b);
    });
    out.replaceChildren(el("p", { class: "search-label" }, "Popular searches"), chips);
  }

  let turn = 0;
  async function show() {
    const q = input.value, mine = ++turn;
    if (words(q).join("").length < 2) { showPopular(); return; }
    const wait = setTimeout(() => { if (mine === turn) out.replaceChildren(el("p", { class: "search-label" }, "Searching…")); }, 250);
    const list = await load();
    clearTimeout(wait);
    if (mine !== turn) return;                            // they kept typing
    const { hits, marks } = find(q, list);
    out.scrollTop = 0;
    if (!hits.length) {
      const p = el("p", { class: "search-none" }, list.length ? "Nothing found for “" + q.trim() + "”. Try another word, or call us at " : "Search isn't loading right now. Please try again, or call us at ");
      p.append(el("a", { href: SITE.phoneHref }, SITE.phone), ".");
      out.replaceChildren(p);
      status.textContent = "No results";
      return;
    }
    status.textContent = hits.length + (hits.length === 1 ? " result" : " results");
    out.replaceChildren(...hits.map(e => {
      const a = el("a", e.ext ? { class: "search-hit", href: e.href, target: "_blank", rel: "noopener" } : { class: "search-hit", href: e.href });
      const t = marked(el("b"), e.title, marks);
      a.appendChild(t);
      if (e.where) a.appendChild(el("small", null, e.where));
      a.appendChild(marked(el("span"), snippet(e, marks), marks));
      a.addEventListener("click", () => box.close());
      return a;
    }));
  }

  input.addEventListener("input", show);
  form.addEventListener("submit", ev => {
    ev.preventDefault();
    const first = out.querySelector(".search-hit");
    if (matchMedia("(pointer: coarse)").matches) input.blur();   // phones: put the keyboard away to show results
    else if (first) first.click();
  });
  box.addEventListener("keydown", ev => {
    if (ev.key !== "ArrowDown" && ev.key !== "ArrowUp") return;
    const all = [input, ...out.querySelectorAll("a, button")];
    const to = all[all.indexOf(document.activeElement) + (ev.key === "ArrowDown" ? 1 : -1)];
    if (to) { ev.preventDefault(); to.focus(); }
  });
  close.addEventListener("click", () => box.close());
  box.addEventListener("click", ev => { if (ev.target === box) box.close(); });
  box.addEventListener("close", () => document.documentElement.classList.remove("searching"));

  window.openSearch = function () {
    if (box.open) return;
    input.value = "";
    showPopular();
    document.documentElement.classList.add("searching");
    box.showModal();
    input.focus();
    load();
  };
})();
