Raqmain website

The Raqmain studio website includes the homepage, product pages, support
sections, and privacy policies for Najeez and DarJar.

Technology
----------

- Static HTML in Arabic (RTL) with responsive CSS. Shared design tokens and
  component styles live in assets/site-shell.css. Product and privacy layouts
  use assets/product-pages.css.
- IBM Plex Sans Arabic is loaded from Google Fonts, with local fallback fonts.
- JavaScript updates the footer year. Page content and navigation work directly
  from the HTML on a static server.
- Firebase Hosting serves the static files. Its cleanUrls setting maps
  /najeez/privacy and /darjar/privacy to their respective privacy.html pages.

Run locally
-----------

Install the Firebase CLI if the firebase command is missing. With Node.js and
npm installed, run:

    npm install -g firebase-tools

From the repository root, start the Hosting emulator:

    firebase emulators:start --only hosting --project demo-raqmain

Open the Hosting URL printed in the terminal (usually http://localhost:5000).
The demo project serves the files locally and supports the same clean URLs as
production. Use Ctrl+C to stop the emulator.

Local routes

    /                    Studio homepage
    /#contact            Studio contact
    /najeez/             Najeez product page
    /najeez/#support     Najeez support
    /najeez/privacy      Najeez privacy policy
    /darjar/             DarJar product page
    /darjar/#support     DarJar support
    /darjar/privacy      DarJar privacy policy

Editing the site
----------------

- Edit .site/home.html for the home layout and .site/products.json for product copy.
- Edit .site/darjar-policy.html and .site/najeez-policy.html to update policy text.
- Edit .site/base.html for the shared header and footer, and .site/build.py for
  the markup shared by cards, buttons, headings, and breadcrumbs.
- After template or content edits, regenerate the HTML and refresh the browser.
  The generator uses Python 3 and its standard library:

      python3 .site/build.py

  Include the generated pages when committing changes. Check for stale pages with:

      python3 .site/build.py --check

The generated pages are already checked into the repository, so local preview
and hosting serve them directly. CSS and asset changes can be previewed by
refreshing the browser.

Content and assets
------------------

Product assets and descriptions come from their main projects:
- Najeez: assets/najeez-icon.png is copied from najeez/assets/app_icon/icon-1024.png.
- DarJar: assets/darjar-icon.png is copied from
  darjar/assets/images/branding/google-play-app-icon.png.

Product descriptions use the wording supplied by the owner.
Privacy policies are copied from the main applications:
- Najeez: lib/features/settings/presentation/app_info_screen.dart (PrivacyScreen).
- DarJar: lib/app/localization/app_ar.arb (privacyPolicy entries).
Keep the website policies in sync when the applications change.

The logo and hero illustration are taken from the supplied raqmain-v2.html.
The *-web.webp images are smaller versions of the original app icons in assets/.
All pages use assets/raqmain-favicon.svg for the browser tab icon, with
assets/raqmain-favicon.png as a fallback. Both use the site palette.

Production
----------

App Store URLs on https://raqmain.ma:
- Najeez marketing: https://raqmain.ma/najeez/
- Najeez support: https://raqmain.ma/najeez/#support
- Najeez privacy: https://raqmain.ma/najeez/privacy
- DarJar marketing: https://raqmain.ma/darjar/
- DarJar support: https://raqmain.ma/darjar/#support
- DarJar privacy: https://raqmain.ma/darjar/privacy

Firebase Hosting deploys the homepage, both product folders, and assets while
excluding the .site/ source files. Deploy to the production project with:

    firebase deploy --only hosting --project raqmain-ma
