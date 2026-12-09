# Rupify

Free finance calculators for India: SIP, step-up SIP, lumpsum, home / personal / car loan EMI, loan prepayment, FD, RD, PPF and income tax (FY 2026-27), plus a latest-rates page.

Plain HTML, CSS and JavaScript. No framework, no build tools to install, no server. Every calculation runs in the visitor's browser, so it's fast and hosting is free.

## What's in the folder

| Path | What it is |
|---|---|
| `index.html`, `*-calculator/`, `interest-rates/`, `about/` … | The finished pages. These are what visitors see. |
| `assets/css/site.css` | All styles: colours, light and dark mode, print (PDF) layout. |
| `assets/js/core.js` | Shared code: lakh/crore formatting, amount in words, sliders, charts, share, PDF. |
| `assets/js/calculators.js` | The maths for every calculator. |
| `assets/js/config.js` | **AdSense ad units and affiliate links.** Edit this any time; no rebuild needed. |
| `data/rates.json` | **Interest rates** shown on the site, with dates and sources. |
| `_build/build.py` | Generates all pages. Holds the site settings (domain, email, AdSense id). |
| `_build/content.py` | Article text and FAQs for every page. |
| `_build/og.py` | Makes the social share picture for each page (needs Google Chrome). Run it after adding a page or changing a title, then rebuild. |
| `_build/lastmod.json` | When each page's content last changed. The build keeps it up to date; commit it with the pages. |

Folders starting with `_` are not published by GitHub Pages.

## See it on your Mac

```bash
cd ~/Documents/rupify
python3 -m http.server 8000
```

Open http://localhost:8000. On localhost the ad and affiliate spots show as dashed placeholders so you can see where they sit; on the live site they stay hidden until you fill them in.

## Change settings, text or rates

1. Edit `_build/build.py` (the `CONFIG` block at the top), `_build/content.py` or `data/rates.json`.
2. Run `python3 _build/build.py` from the project folder.
3. Commit and push. GitHub Pages updates in about a minute.

**Before going live**, set `site_url` (your real domain) and `contact_email` in `CONFIG`, then rebuild. The domain is used for canonical links, the sitemap and social previews.

## Put it online with GitHub Pages

1. Create a new public repository on GitHub, for example `rupify`.
2. In this folder:
   ```bash
   git init
   git add .
   git commit -m "First version of Rupify"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/rupify.git
   git push -u origin main
   ```
3. On GitHub: **Settings → Pages → Build and deployment → Deploy from a branch → main / (root)**.
4. Custom domain: in the same Pages screen enter `www.yourdomain.in` and save. At your domain registrar add:
   - `CNAME` record: `www` → `YOUR-USERNAME.github.io`
   - `A` records for the bare domain: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   When the certificate is ready, tick **Enforce HTTPS**. (Check GitHub's current Pages docs if these IPs have changed.)
5. Submit `https://www.yourdomain.in/sitemap.xml` in Google Search Console.

## Google AdSense

1. Apply at https://adsense.google.com with your live domain. Google reviews the site's content, so keep the About, Contact, Privacy policy and Disclaimer pages and the calculator articles.
2. Put your publisher id (`ca-pub-…`) in `CONFIG["adsense_client"]` and rebuild. This adds the AdSense script, the site-verification tag and `ads.txt`.
3. After approval, create three display ad units in AdSense and paste their ids into `assets/js/config.js` → `adSlots` (`leader`, `incontent`, `article`). Empty ones stay hidden.
4. In AdSense → Privacy & messaging, turn on Google's consent message for visitors from the EEA, UK and Switzerland.
5. Or simply switch on Auto ads in AdSense instead of step 3.

## Affiliate links

Paste partner URLs into `assets/js/config.js` → `affiliates`. Each box appears only on matching pages (SIP pages, home/personal/car loan pages, FD page), labelled "Partner link", with `rel="sponsored"`.

## Updating rates

After each RBI policy (every two months) and each quarterly small-savings announcement (end of March, June, September, December), update `data/rates.json` and the `updated` date, then rebuild. The defaults used by calculators (for example the PPF rate) are in the `defaults` block of the same file.

## AI result explainer (later)

Each result already has a plain-language note written by rules in `calculators.js`. An AI explainer needs a small server or serverless function to keep the API key secret (never put an API key in these public files). A Cloudflare Worker or Vercel function that receives the inputs and returns text would fit; the result panel has room for a button next to Share.
