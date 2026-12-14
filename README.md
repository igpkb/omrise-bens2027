# BenS 2027 · Zakendoen met het onbekende

Open [the Dutch website](dist/index.html) or [the English website](dist/en.html) in a browser. Both versions run directly from the folder. Photographs and partner logos load from their verified online sources, so viewing those images requires an internet connection. The symposium is on Saturday 20 March 2027, 10.00–15.00 local time in Breukelen.

## Registration

The [Google Apps Script](registration/BenS-registration.gs) creates the bilingual participation form and its acknowledgement email trigger. Follow the [registration setup guide](registration/README.md), then put the responder URL in [registration-config.js](dist/registration-config.js). Both versions of the site will pick it up immediately. Until a responder URL is supplied, the website shows the registration status and offers the calendar download.

## Editing the website

The ready-to-host files are in `dist`. For content updates, edit `build.py` for the main pages and printable programmes and `editorial.py` for the chair's invitation and partner pages. Run `python build.py` from this folder. The CSS, JavaScript, image assets and registration configuration are served directly from `dist`.

Panellists for the afternoon sessions are listed in `proposed-speakers.json`. Add `"confirmed": true` once someone has accepted: the asterisk disappears from their speaker card and their name is linked from the programme and listed on the symposium flyer. Add a `portrait` path once a photo arrives (Manon de Lange, Max Dammers and Ron Foppen have said they will send their own).

The invitation is an original draft for Prof. Dr. Sharda Nandram to review before public release. The opening and closing plenaries are in the Koetshuis (Coach House). Individual session times, workshop rooms and two additional BAE panellists are open editorial items.

To host the site, copy the contents of `dist` to the desired web directory, keeping the file and asset paths together. The registration script and organiser notes stay outside that directory.

### Downloadable flyers

After changing the programme, workshops or participant form, run python build.py followed by python flyers.py from this folder to refresh the twelve A4 PDFs in dist/flyers. The flyer generator uses Beautiful Soup, Pillow and ReportLab.
### Organisation showcase and workshop follow-up

The programme links to two proposed coffee-break activities. Use the following invitations when contacting the teams.

- **De Buurt als Ecosysteem.** Would a practitioner like to bring one anonymised neighbourhood care decision to a coffee-break discussion at Nyenrode on 20 March 2027? Visitors could consider whose priorities shaped the decision and ask the practitioner how it played out.
- **Spirituality in Management.** Would a member of the dashboard team demonstrate one literature search after the plenary launch and help visitors try a question from their own work?

Ask each team for a named host and a short description of the activity. Agree a time and space with the programme chair, then update the showcase in `gathering.py` and the programme in `build.py`.

Give facilitators the Dutch or English worksheet linked from Workshop takeaways. Ask them to return one insight, one open question and one practical action after their session. Enter approved notes in `workshop-notes.json` using the relevant workshop key (`mortality`, `breathing`, `bae`, or `technology`). Each entry contains `insight`, `question` and `practice`, each with an `nl` and an `en` text value. Run `python build.py` to publish the notes in both language editions of the site build.

### Research showcase

All publication cards use the same template in research.py. Edit research-posters.json or research-articles.json for publication metadata and poster_topics.json for the bilingual discussion prompts. Run python posters.py after changing poster content, then python build.py. The posters and previews are included under dist/assets/research-posters. Shared navigation for every HTML page is in navigation.py.

### Platform flyers

Each platform card downloads a single A4 PDF in the current page language. Edit the copy in platform-flyers.json and run `python platform_flyers.py` to regenerate the ten PDFs. The book covers are in dist/assets/platforms. The flyer artwork in platform-media comes from the companion sites’ figure collections, the Community Nursing Atlas, and an illustrated excerpt of the SiM access page.

### Live blog and outcomes

Add entries to the live-blog or outcomes array in event-updates.json and run `python build.py`. Use local symposium time in the date field, for example `2027-03-20T10:30`, or just `2027-03-20` for a dated outcome. Each entry needs a date and an nl and en object, each containing title and body. To attach a resource, add link and link_label inside the corresponding language object. Use a local file path or an https address. The newest entry appears first. Each page shows its introductory message until an entry is added.
