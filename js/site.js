/* ============================================================
   Silver Gan Israel — shared page script
   - Builds the header menu and footer on every page
   - Opens/closes the mobile menu
   - Adds the Search button (the search itself is in js/search.js)
   - Fills in editable text from the "Site Text" Google Sheet
   ============================================================ */

/* ---- SETTINGS (safe to edit) ---- */
const SITE = {
  name: "Silver Gan Israel",
  tagline: "Jewish Day Camp · Huntington Beach",
  phone: "949.381.5610",
  phoneHref: "tel:+19493815610",
  email: "",                       // e.g. "info@campsgi.com" — leave "" to hide
  address: "14401 Willow Lane, Huntington Beach, CA 92647",
  registerUrl: "https://www.ultracamp.com/clientlogin.aspx?idCamp=407&campCode=sgi",
  mailchimpAction: "https://camp.us9.list-manage.com/subscribe/post?u=303bf15ce8344b9add063e93e&id=238800e7a5",
  donateUrl: "https://www.ultracamp.com/donations/donationintention.aspx?idCamp=407&campCode=sgi",
  // Publish the "Site Text" tab to the web as CSV (File > Share > Publish to web)
  // and paste the link here. Leave "" and the text written in the pages is used.
  siteTextCsvUrl: "",
  facebook: "https://www.facebook.com/silverganisrael",
  instagram: "https://www.instagram.com/campsgi",
  // Countdown on the home page. Times are Pacific (PDT = UTC-7 in summer).
  campStart: "2027-06-21T09:15:00-07:00",
  campEnd:   "2027-08-13T15:30:00-07:00"
};

// Addresses start with "/" so they also work on the "page not found" page at any depth.
const MENU = [
  { href: "/about.html",    label: "About" },
  { href: "/dates.html",    label: "Dates & Hours" },
  { href: "/pricing.html",  label: "Tuition" },
  { href: "/tour.html",     label: "Book a Tour" },
  { href: "/contact.html",  label: "Contact" }
];

/* ---- Header & footer ---- */
function currentPage() {
  const p = location.pathname.split("/").pop();
  if (p === "") return "index.html";
  return p.includes(".") ? p : p + ".html";   // Cloudflare drops ".html" from addresses
}

function el(tag, attrs, text) {
  const n = document.createElement(tag);
  if (attrs) for (const k in attrs) n.setAttribute(k, attrs[k]);
  if (text != null) n.textContent = text;
  return n;
}

function buildHeader() {
  const slot = document.getElementById("site-header");
  if (!slot) return;
  const here = currentPage();

  const top = el("div", { class: "topbar" });
  const tw = el("div", { class: "wrap" });
  const left = el("span", null, "Summer 2027 registration is open · ");
  const reg = el("a", { href: SITE.registerUrl, target: "_blank", rel: "noopener" }, "Register now →");
  left.appendChild(reg);
  const right = el("span");
  right.appendChild(document.createTextNode("Call us: "));
  right.appendChild(el("a", { href: SITE.phoneHref }, SITE.phone));
  tw.append(left, right);
  top.appendChild(tw);

  const header = el("header", { class: "site-header" });
  const w = el("div", { class: "wrap" });
  const brand = el("a", { class: "brand", href: "/index.html", "aria-label": "Camp Silver Gan Israel home" });
  brand.appendChild(el("img", { src: "/img/sgi-logo-sm.png", alt: "Camp Silver Gan Israel", width: "360", height: "124" }));

  const toggle = el("button", { class: "menu-toggle", "aria-expanded": "false", "aria-controls": "main-nav" }, "☰ Menu");
  const nav = el("nav", { class: "nav", id: "main-nav", "aria-label": "Main" });
  const ul = el("ul");
  MENU.forEach(m => {
    const li = el("li");
    const a = el("a", { href: m.href }, m.label);
    if (m.href === "/" + here) a.setAttribute("aria-current", "page");
    li.appendChild(a);
    ul.appendChild(li);
  });
  const li = el("li");
  li.appendChild(el("a", { class: "btn", href: SITE.registerUrl, target: "_blank", rel: "noopener" }, "Register"));
  ul.appendChild(li);
  nav.appendChild(ul);

  toggle.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  });

  const search = el("button", { type: "button", class: "search-btn", "aria-label": "Search the website" });
  search.innerHTML = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><span>Search</span>';
  search.addEventListener("click", () => {
    nav.classList.remove("open");
    toggle.setAttribute("aria-expanded", "false");
    if (window.openSearch) window.openSearch();
  });

  w.append(brand, search, toggle, nav);
  header.appendChild(w);
  slot.replaceWith(top, header);
}

function buildFooter() {
  const slot = document.getElementById("site-footer");
  if (!slot) return;
  const f = el("footer", { class: "site-footer" });
  const w = el("div", { class: "wrap" });
  const g = el("div", { class: "footer-grid" });

  const c1 = el("div");
  c1.appendChild(el("h4", null, SITE.name + " Day Camp"));
  c1.appendChild(el("p", null, "Orange County's Jewish summer camp, full of adventure, creativity and Jewish pride on an 11-acre campus."));
  const contact = el("ul");
  const lp = el("li"); lp.appendChild(el("a", { href: SITE.phoneHref }, "📞 " + SITE.phone)); contact.appendChild(lp);
  if (SITE.email) { const le = el("li"); le.appendChild(el("a", { href: "mailto:" + SITE.email }, "✉️ " + SITE.email)); contact.appendChild(le); }
  contact.appendChild(el("li", null, "📍 " + SITE.address));
  c1.appendChild(contact);

  const col = (title, links) => {
    const c = el("div");
    c.appendChild(el("h4", null, title));
    const u = el("ul");
    links.forEach(([href, label, ext]) => {
      const li = el("li");
      const a = el("a", { href }, label);
      if (ext) { a.target = "_blank"; a.rel = "noopener"; }
      li.appendChild(a); u.appendChild(li);
    });
    c.appendChild(u);
    return c;
  };

  g.append(
    c1,
    col("Camp", [["/about.html", "About us"], ["/programs.html", "Programs"], ["/dates.html", "Dates & hours"], ["/pricing.html", "Tuition & aid"], ["/photos.html", "Photos"], ["/songs.html", "Camp songs"], ["https://7945075f.flowpaper.com/Booklet55x85incheswithLinks/#page=1", "Camp guide", true], ["https://www.ultracamp.com/store/productCategories.aspx?idCamp=407&campCode=sgi", "Camp store", true], ["https://www.hacds.org", "Hebrew Academy", true]]),
    col("Families", [[SITE.registerUrl, "Register / log in", true], ["/tour.html", "Book a tour"], ["/contact.html", "Contact us"], ["/faq.html", "FAQ"], ["/handbook.html", "Parent handbook"], ["/lunch.html", "Lunch menu"], ["/transportation.html", "Bus stops & times"], ["/events.html", "Family events"], ["/privacy.html", "Privacy"]]),
    col("Get involved", [["/staff.html", "Join our staff"], ["/refer.html", "Refer a family"], ["https://jcraftsoc.com", "JCrafts OC workshops", true], ["/support.html", "Chai Club & giving"], [SITE.donateUrl, "Donate to scholarships", true], ["https://www.google.com/maps/search/?api=1&query=Silver+Gan+Israel+Day+Camp+14401+Willow+Lane+Huntington+Beach", "Google reviews", true], ["https://www.yelp.com/biz/silver-gan-israel-day-camp-huntington-beach", "Yelp reviews", true]]
      .concat(SITE.facebook ? [[SITE.facebook, "Facebook", true]] : [])
      .concat(SITE.instagram ? [[SITE.instagram, "Instagram", true]] : []))
  );

  /* Newsletter sign-up (Mailchimp) */
  const news = el("div", { class: "newsletter" });
  const nt = el("div");
  nt.appendChild(el("h4", null, "Get our newsletter"));
  nt.appendChild(el("p", null, "Camp news, registration reminders and photos, straight to your inbox."));
  const nf = el("form", { action: SITE.mailchimpAction, method: "post", target: "_blank", class: "news-form" });
  nf.appendChild(el("label", { for: "nl-email", class: "hp" }, "Email"));
  nf.appendChild(el("input", { type: "email", name: "EMAIL", id: "nl-email", placeholder: "Your email", required: "", autocomplete: "email" }));
  const trap = el("div", { class: "hp", "aria-hidden": "true" });
  trap.appendChild(el("input", { type: "text", name: "b_303bf15ce8344b9add063e93e_238800e7a5", tabindex: "-1", value: "" }));
  nf.appendChild(trap);
  nf.appendChild(el("button", { class: "btn", type: "submit" }, "Sign up"));
  news.append(nt, nf);

  /* Accreditation, partners and grant: three matching cards */
  const partners = el("div", { class: "partners" });
  const card = (href, img, alt, w, h, text, ext) => {
    const c = el("a", ext ? { class: "aca", href, target: "_blank", rel: "noopener" } : { class: "aca", href });
    c.appendChild(el("img", { src: img, alt, width: w, height: h, loading: "lazy" }));
    c.appendChild(el("span", null, text));
    partners.appendChild(c);
  };
  card("/about.html#accreditation", "/img/aca-accredited.png", "American Camp Association Accredited", "150", "93", "Accredited by the American Camp Association");
  card("https://jewishcamp.org", "/img/fjc-logo.png", "Foundation for Jewish Camp", "600", "357", "Supported by the Foundation for Jewish Camp", true);
  card("https://www.jcfoc.org", "/img/jcfoc.png", "Jewish Community Foundation Orange County", "180", "117", "Partially funded by a grant from the Jewish Community Foundation Orange County", true);

  /* Supporter thank-you: a small line, not a banner */
  const sup = el("p", { class: "supporter-line" });
  sup.appendChild(document.createTextNode("Thank you to our supporter Susan Drew, Realtor\u00ae, Keller Williams Pacific Estates, who funds camp scholarships whenever a deal closes from her SGI ad. "));
  sup.appendChild(el("a", { href: "tel:+15628847861" }, "562-884-7861"));
  sup.appendChild(document.createTextNode(" \u00b7 "));
  sup.appendChild(el("a", { href: "/img/supporter-susan-drew.jpg", target: "_blank", rel: "noopener" }, "See her ad"));

  const bottom = el("div", { class: "footer-bottom" });
  bottom.appendChild(el("span", null, "© " + new Date().getFullYear() + " Silver Gan Israel Day Camp"));
  bottom.appendChild(el("span", null, "Huntington Beach, California"));

  w.append(news, g, partners, sup, bottom);
  f.appendChild(w);
  slot.replaceWith(f);
}

/* ---- Editable site text from Google Sheets ----
   Column A = key (never change), column D = text shown on the site. */
function parseCsv(text) {
  const rows = []; let row = [], cell = "", q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (c === '"' && text[i + 1] === '"') { cell += '"'; i++; }
      else if (c === '"') q = false;
      else cell += c;
    } else if (c === '"') q = true;
    else if (c === ",") { row.push(cell); cell = ""; }
    else if (c === "\n") { row.push(cell); rows.push(row); row = []; cell = ""; }
    else if (c !== "\r") cell += c;
  }
  if (cell || row.length) { row.push(cell); rows.push(row); }
  return rows;
}

function applyText(map) {
  document.querySelectorAll("[data-text]").forEach(n => {
    const v = map[n.getAttribute("data-text")];
    if (v && v.trim()) n.textContent = v;
  });
}

async function loadSiteText() {
  if (!SITE.siteTextCsvUrl || !document.querySelector("[data-text]")) return;
  const KEY = "sgi-site-text", MAX_AGE = 5 * 60 * 1000;
  try {
    const cached = JSON.parse(localStorage.getItem(KEY) || "null");
    if (cached && Date.now() - cached.t < MAX_AGE) { applyText(cached.map); return; }
  } catch (e) { /* storage unavailable — fetch instead */ }
  try {
    const res = await fetch(SITE.siteTextCsvUrl, { cache: "no-store" });
    if (!res.ok) return;
    const map = {};
    parseCsv(await res.text()).slice(1).forEach(r => { if (r[0]) map[r[0].trim()] = r[3] || ""; });
    applyText(map);
    try { localStorage.setItem(KEY, JSON.stringify({ t: Date.now(), map })); } catch (e) {}
  } catch (e) { /* keep the text written in the page */ }
}

/* ---- Countdown to camp ---- */
function startCountdown() {
  const box = document.querySelector("[data-countdown]");
  if (!box) return;
  const start = new Date(SITE.campStart).getTime();
  const end = new Date(SITE.campEnd).getTime();
  const out = k => box.querySelector('[data-cd="' + k + '"]');
  const label = box.querySelector(".cd-label");
  const units = box.querySelector(".cd-units");
  function tick() {
    const now = Date.now();
    if (now >= end) { box.hidden = true; return; }
    if (now >= start) { label.textContent = "Camp is in session. See you there! ☀️"; units.hidden = true; return; }
    let t = Math.floor((start - now) / 1000);
    const d = Math.floor(t / 86400); t -= d * 86400;
    const h = Math.floor(t / 3600); t -= h * 3600;
    const m = Math.floor(t / 60); const sec = t - m * 60;
    out("d").textContent = d; out("h").textContent = h;
    out("m").textContent = String(m).padStart(2, "0"); out("s").textContent = String(sec).padStart(2, "0");
    setTimeout(tick, 1000);
  }
  tick();
}

/* ---- "Follow along" links on the home page ---- */
function buildFollow() {
  const box = document.getElementById("follow-links");
  if (!box) return;
  const ICONS = {
    Facebook: '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#1877F2"/><path fill="#fff" d="M13.4 24v-8.5h2.8l.5-3.3h-3.3v-2.1c0-.9.5-1.8 1.9-1.8h1.5V5.5s-1.3-.2-2.6-.2c-2.7 0-4.4 1.6-4.4 4.5v2.4H7v3.3h2.8V24z"/></svg>',
    Instagram: '<svg viewBox="0 0 24 24" aria-hidden="true"><defs><radialGradient id="igg" cx="30%" cy="107%" r="150%"><stop offset="0" stop-color="#fdf497"/><stop offset=".05" stop-color="#fdf497"/><stop offset=".45" stop-color="#fd5949"/><stop offset=".6" stop-color="#d6249f"/><stop offset=".9" stop-color="#285AEB"/></radialGradient></defs><rect width="24" height="24" rx="6" fill="url(#igg)"/><rect x="5" y="5" width="14" height="14" rx="4" fill="none" stroke="#fff" stroke-width="1.8"/><circle cx="12" cy="12" r="3.3" fill="none" stroke="#fff" stroke-width="1.8"/><circle cx="16.3" cy="7.7" r="1.1" fill="#fff"/></svg>'
  };
  const links = [["Facebook", SITE.facebook], ["Instagram", SITE.instagram]].filter(x => x[1]);
  if (!links.length) { box.hidden = true; return; }
  box.appendChild(el("span", null, "Follow along all year"));
  const wrap = el("span", { class: "social-icons" });
  links.forEach(([label, url]) => {
    const a = el("a", { href: url, target: "_blank", rel: "noopener", class: "social-icon", "aria-label": "SGI on " + label, title: label });
    a.innerHTML = ICONS[label];
    wrap.appendChild(a);
  });
  box.appendChild(wrap);
}

/* ---- Promo video: loads YouTube only when someone presses play ---- */
function setupVideo() {
  document.querySelectorAll("[data-yt]").forEach(box => {
    const btn = box.querySelector(".video-play");
    if (!btn) return;
    btn.addEventListener("click", () => {
      const id = box.getAttribute("data-yt");
      const f = el("iframe", {
        src: "https://www.youtube-nocookie.com/embed/" + encodeURIComponent(id) + "?autoplay=1&rel=0",
        title: "Silver Gan Israel video",
        allow: "autoplay; encrypted-media; picture-in-picture; fullscreen",
        allowfullscreen: ""
      });
      box.replaceChildren(f);
    });
  });
}

/* ---- Search ---- */
function loadSearch() {
  document.body.appendChild(el("script", { src: "/js/search.js?v=202612291200" }));
}

// A search result links to "page.html#find=Heading". Go to that heading, and open it if it's a question.
function goToFound() {
  if (!location.hash.startsWith("#find=")) return;
  let want;
  try { want = decodeURIComponent(location.hash.slice(6)); } catch (e) { return; }
  const flat = s => s.replace(/\s+/g, " ").trim();
  const h = [...document.querySelectorAll("main h2, main h3, main summary")].find(n => flat(n.textContent) === flat(want));
  if (!h) return;
  if (h.tagName === "SUMMARY") h.parentElement.open = true;
  h.classList.add("found");
  setTimeout(() => h.classList.remove("found"), 2500);
  h.scrollIntoView({ block: "start" });
}

buildHeader();
buildFooter();
loadSearch();
goToFound();
window.addEventListener("load", goToFound);
window.addEventListener("hashchange", goToFound);
buildFollow();
setupVideo();
startCountdown();
loadSiteText();

/* ---- tawk.to live chat ---- */
(function () {
  window.Tawk_API = window.Tawk_API || {};
  window.Tawk_LoadStart = new Date();
  var s1 = document.createElement("script");
  s1.async = true;
  s1.src = "https://embed.tawk.to/6b2850a25415a143c8fffb56/1kaanlv5t";
  s1.charset = "UTF-8";
  s1.setAttribute("crossorigin", "*");
  document.body.appendChild(s1);
})();
