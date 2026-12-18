/* ============================================================
   Silver Gan Israel — form sender
   Sends every <form data-form="TabName"> to the Google Sheet
   through the Apps Script web app below.
   ============================================================ */

// Paste the Apps Script web app URL here (ends in /exec).
// When you change the script later, use Deploy > Manage deployments > Edit,
// NOT "New deployment" — a new deployment changes this URL.
const FORMS_ENDPOINT = "https://script.google.com/macros/s/AKfycbzIa46tH5NKNXTVqN2hPerdDB67rjAUWsLtKiCIn-sqsmzS8QU0P9mnZHXl85hwoima0Q/exec";

function formToObject(form) {
  const data = {};
  new FormData(form).forEach((value, key) => {
    if (key in data) data[key] = data[key] + ", " + value;   // checkbox groups
    else data[key] = value;
  });
  data._form = form.getAttribute("data-form");
  data._page = location.pathname;
  return data;
}

function setStatus(form, kind, message) {
  const box = form.querySelector("[data-status]");
  if (!box) return;
  box.className = "form-status show " + kind;
  box.textContent = message;            // plain text only
}

document.querySelectorAll("form[data-form]").forEach(form => {
  form.addEventListener("submit", async e => {
    e.preventDefault();
    const btn = form.querySelector("[type=submit]");
    const data = formToObject(form);

    // Honeypot: real people never fill this in.
    if (data.website) { setStatus(form, "ok", form.getAttribute("data-thanks") || "Thank you!"); form.reset(); return; }
    delete data.website;

    if (!FORMS_ENDPOINT) {
      setStatus(form, "err", "This form isn't connected yet. Please call us at 949.381.5610.");
      return;
    }

    btn.disabled = true;
    setStatus(form, "wait", "Sending…");
    try {
      const res = await fetch(FORMS_ENDPOINT, { method: "POST", body: JSON.stringify(data) });
      const out = await res.json();
      if (!out.ok) throw new Error(out.error || "failed");
      setStatus(form, "ok", form.getAttribute("data-thanks") || "Thank you! We'll be in touch soon.");
      form.reset();
    } catch (err) {
      setStatus(form, "err", "Sorry — something went wrong. Please try again, or call us at 949.381.5610.");
    } finally {
      btn.disabled = false;
    }
  });
});
