# How this site is built

The pages (index.html, about.html, etc.) are plain HTML. You can edit any of them directly on GitHub (open the file, click the pencil icon, save).

`make.py` is the script that originally generated those pages. To regenerate everything after editing it:

    python3 _source/make.py /path/to/output-folder

Then copy the .html files from the output folder to the top of this repository. Before publishing, remove the line containing `claude:search` from index.html.

Shared parts live in:
- `js/site.js`: header menu, footer, countdown, phone/address, social links, chat widget
- `js/forms.js`: tour/contact/referral forms, which send to the Google Apps Script in `apps-script/Code.gs`
- `css/style.css`: all colors and styles
