/**
 * Silver Gan Israel — website forms → Google Sheet
 * Paste this into the Google Sheet: Extensions > Apps Script.
 *
 * Tabs it writes to (created automatically if missing):
 *   "Tours", "Messages", "Staff Applications"
 *
 * Deploy once: Deploy > New deployment > Web app
 *   Execute as: Me    Who has access: Anyone
 * Copy the /exec URL into js/forms.js.
 * Later changes: Deploy > Manage deployments > Edit (pencil) > Version: New version.
 * Do NOT create a second deployment — the URL would change and every form would break.
 */

const ALLOWED_TABS = ["Tours", "Messages", "Staff Applications"];

// ---- Automatic email to staff applicants (edit freely) ----
const APPLICANT_TAB = "Staff Applications";
const APPLICANT_SUBJECT = "Thanks for applying to Silver Gan Israel!";
const NEXT_STEP_LINK = "PASTE-NEXT-STEP-LINK-HERE"; // e.g. interview sign-up or character survey
const CAMP_NAME = "Silver Gan Israel Day Camp";

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const data = JSON.parse(e.postData.contents || "{}");
    if (data.website) return json_({ ok: true });            // honeypot
    const tabName = String(data._form || "");
    if (ALLOWED_TABS.indexOf(tabName) === -1) return json_({ ok: false, error: "unknown form" });
    delete data._form;

    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const sheet = ss.getSheetByName(tabName) || ss.insertSheet(tabName);

    // Header row; add a column for any new field.
    let headers = sheet.getLastColumn() ? sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0] : [];
    if (headers.length === 0) { headers = ["Submitted"]; }
    Object.keys(data).forEach(k => { if (headers.indexOf(k) === -1) headers.push(k); });
    sheet.getRange(1, 1, 1, headers.length).setValues([headers]).setFontWeight("bold");
    sheet.setFrozenRows(1);

    const row = headers.map(h => h === "Submitted" ? new Date() : (data[h] == null ? "" : String(data[h]).slice(0, 5000)));
    sheet.appendRow(row);
    return json_({ ok: true });
  } catch (err) {
    return json_({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

/**
 * Runs every 5 minutes: emails each NEW staff applicant once.
 * Before the first real test, run markExistingApplicantsAsSent() once by hand.
 */
function emailNewApplicants() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(APPLICANT_TAB);
  if (!sheet) return;
  const props = PropertiesService.getScriptProperties();
  const lastDone = Number(props.getProperty("lastEmailedRow") || 1);
  const lastRow = sheet.getLastRow();
  if (lastRow <= lastDone) return;

  const headers = sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0];
  const rows = sheet.getRange(lastDone + 1, 1, lastRow - lastDone, headers.length).getValues();
  const col = name => headers.indexOf(name);

  rows.forEach((r, i) => {
    const email = String(r[col("email")] || "").trim();
    const first = String(r[col("first_name")] || "").trim() || "there";
    if (email && /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) {
      const body =
        "Hi " + first + ",\n\n" +
        "Thank you for applying to join the staff at " + CAMP_NAME + "! We're excited to get to know you.\n\n" +
        "Your next step is here:\n" + NEXT_STEP_LINK + "\n\n" +
        "Questions? Call us at 949.381.5610.\n\n" +
        "Rabbi Sender Engel\n" + CAMP_NAME;
      MailApp.sendEmail({ to: email, subject: APPLICANT_SUBJECT, body: body, name: CAMP_NAME });
    }
    props.setProperty("lastEmailedRow", String(lastDone + i + 1));
  });
}

/** Run ONCE by hand before going live, so old rows are never emailed. */
function markExistingApplicantsAsSent() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(APPLICANT_TAB);
  const last = sheet ? sheet.getLastRow() : 1;
  PropertiesService.getScriptProperties().setProperty("lastEmailedRow", String(Math.max(last, 1)));
}

/** Run ONCE by hand to create the 5-minute timer. Approve Google's prompts yourself. */
function setupEmailTrigger() {
  ScriptApp.getProjectTriggers()
    .filter(t => t.getHandlerFunction() === "emailNewApplicants")
    .forEach(t => ScriptApp.deleteTrigger(t));
  ScriptApp.newTrigger("emailNewApplicants").timeBased().everyMinutes(5).create();
}
