# Silver Gan Israel website — how it works

## The pages
| Page | File | What's on it |
|---|---|---|
| Home | index.html | Welcome, age groups, Level Up Lounge, family quotes |
| About | about.html | Mission, leadership, campus |
| Programs | programs.html | Kiddy Camp, L'il Giants & VIPs, Sabras & Maccabees, activities |
| Dates & Hours | dates.html | The 8 weeks, daily hours, extended care |
| Tuition | pricing.html | 3 tiers, discounts, grants & scholarships |
| Book a Tour | tour.html | Tour request form |
| Join Our Staff | staff.html | Staff application form (campsgi.com/staff) |
| Contact | contact.html | Contact form, phone, address |
| Bus stops | transportation.html | The 4 stops and times |
| Lunch menu | lunch.html | Weekly menu, Nine Days changes. **Update the Nine Days dates every year** |
| Parent handbook | handbook.html | Camp rules and procedures |
| Photos | photos.html | Yearly albums on our own site. Pictures are in img/albums, one folder per year; js/photos.js says how to add one |
| Family events | events.html | Good Night Gan Izzy, event RSVPs |
| Support | support.html | Chai Club and donations |
| Staff paperwork | staff-forms.html | For hired staff |
| Old addresses | js/redirects.js | Sends old short links and numbered pages to the new pages |
| Privacy | privacy.html | What the forms collect |
| Search | js/search.js | The Search button at the top. It reads the pages itself, so edits show up on their own. **New page? Add its name to `PAGES`** at the top of the file. Popular searches are there too |
| Not found | 404.html | Friendly "page not found" |

Registration and donations still go to UltraCamp (links are in `js/site.js`, top of file).

## Changing text without touching code
1. Make a Google Sheet tab called **Site Text**. Import `Site Text starter.csv` into it.
2. Column A is the key — **never change it**. Edit only **column D**.
3. File > Share > Publish to web > Site Text tab > CSV. Paste that link into `siteTextCsvUrl` at the top of `js/site.js`.
4. Changes show on the site within about 5 minutes.
5. Format date and phone columns as **Plain text** (Format > Number > Plain text) so Sheets doesn't turn them into dates.

## Where form answers go
Each form writes one row to a tab in your Google Sheet:
- Book a Tour → **Tours**
- Contact → **Messages**
- Join Our Staff → **Staff Applications**

New questions you add to a form get their own column automatically.

## Connecting the forms (one time)
1. In the Google Sheet: Extensions > Apps Script. Paste in `apps-script/Code.gs`. Save.
2. Deploy > New deployment > Web app. Execute as **Me**, access **Anyone**. Approve Google's prompts yourself.
3. Copy the URL ending in `/exec` into `FORMS_ENDPOINT` at the top of `js/forms.js`.

## Automatic email to staff applicants
1. In Code.gs, put your next-step link (interview sign-up or character survey) in `NEXT_STEP_LINK`.
2. Run `markExistingApplicantsAsSent` once (so nobody old gets emailed).
3. Run `setupEmailTrigger` once. From then on, new applicants get an email within 5 minutes.

## Putting it online (GitHub Pages)
1. Create a public repository named `<your-username>.github.io` and upload everything in this folder.
2. Settings > Pages > Deploy from branch `main`, folder `/ (root)`.
3. For campsgi.com: add a file named `CNAME` containing `campsgi.com`, then at your DNS host add the four GitHub Pages A records and a `www` CNAME. Turn on "Enforce HTTPS" once it appears. **Note:** this moves campsgi.com off ChabadOne — any ChabadOne page you still use needs a new home first.

## Please don't
- Don't make a *new* Apps Script deployment — edit the existing one, or every form breaks.
- Don't put passwords, account numbers or personal cell numbers anywhere in these files. The repository is public.
- Don't add Social Security numbers, bank details or passwords as form questions.
