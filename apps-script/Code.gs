/**
 * Silver Gan Israel — website forms → this Google Sheet
 *
 * Book a Tour  → "Tours" tab
 * Contact      → "Messages" tab
 * (Tabs are created automatically the first time someone submits.)
 * You also get an email for every new tour request or message.
 *
 * Changing this later: Deploy > Manage deployments > pencil icon > Version: New version > Deploy.
 * Never use "New deployment" again — that changes the web address and the forms stop working.
 */

const NOTIFY_EMAIL = "sender@campsgi.com";   // who gets the alert emails
const ALLOWED_TABS = ["Tours", "Messages"];

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const data = JSON.parse(e.postData.contents || "{}");
    if (data.website) return json_({ ok: true });            // spam trap
    const tabName = String(data._form || "");
    if (ALLOWED_TABS.indexOf(tabName) === -1) return json_({ ok: false, error: "unknown form" });
    delete data._form;
    delete data._page;

    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const sheet = ss.getSheetByName(tabName) || ss.insertSheet(tabName);

    let headers = sheet.getLastColumn() ? sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0] : [];
    if (headers.length === 0) headers = ["Submitted"];
    Object.keys(data).forEach(k => { if (headers.indexOf(k) === -1) headers.push(k); });
    sheet.getRange(1, 1, 1, headers.length).setValues([headers]).setFontWeight("bold");
    sheet.setFrozenRows(1);

    const row = headers.map(h => h === "Submitted" ? new Date() : (data[h] == null ? "" : String(data[h]).slice(0, 5000)));
    sheet.appendRow(row);

    notify_(tabName, data, ss.getUrl());
    return json_({ ok: true });
  } catch (err) {
    return json_({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
}

function notify_(tabName, data, sheetUrl) {
  if (!NOTIFY_EMAIL) return;
  const subject = tabName === "Tours"
    ? "New tour request: " + (data.name || "")
    : "New website message: " + (data.topic || "") + " — " + (data.name || "");
  const lines = Object.keys(data).map(k => k.replace(/_/g, " ") + ": " + data[k]);
  const body = lines.join("\n") + "\n\nAll responses: " + sheetUrl;
  const opts = { name: "SGI Website" };
  if (data.email && /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(data.email)) opts.replyTo = data.email;
  MailApp.sendEmail(NOTIFY_EMAIL, subject, body, opts);
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
