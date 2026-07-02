# GeneratorGrove — Your Utility-Site Business

A complete, AdSense-ready utility website (the business model from the
"$6M/Year Boring Website" video), built and tested locally. Six tools,
all client-side, fast, mobile-ready, with the legal pages and per-tool
content AdSense requires.

**Local preview:** `bash -c "cd public && python3 -m http.server 8642"` → http://localhost:8642

## Your 4 actions (in order)

### 1. Put it live — free (5 min)
```
gh auth login          # one-time GitHub browser login
bash deploy.sh         # creates repo, pushes, enables GitHub Pages
```
Site is live at `https://<your-github-username>.github.io/generatorgrove/` in ~1 min.

### 2. Buy the domain — ~$10/yr (5 min)
Google can't rank a github.io subpath well; a real domain is the single
highest-leverage purchase. Try in order (any registrar — Cloudflare
Registrar is at-cost, Namecheap fine):
- `generatorgrove.com` (site is branded for this)
- any available `<something>generator(s).com` — then tell Claude to rebrand (one config line)

Point it at GitHub Pages: repo → Settings → Pages → Custom domain, then
add the 4 GitHub A-records + CNAME at your registrar (GitHub shows them).
Update `BASE_URL` in `build.py`, re-run `bash deploy.sh`.

### 3. Google Search Console — free (10 min)
search.google.com/search-console → add property (your domain) → verify
via DNS record → submit sitemap: `https://<domain>/sitemap.xml`.
This is how Google discovers and ranks the site. **Do this the same day
as the domain.**

### 4. AdSense — free (15 min + weeks of waiting)
adsense.google.com → sign up with the domain → payment info → request
review. When approved, give Claude your `ca-pub-XXXX` id — it goes in
one line of `build.py` (`ADSENSE_CLIENT`) and redeploy inserts real ads
in the pre-built slots.

## Honest expectations (important)

- **Months 0–3:** ~$0. New domains sit in Google's sandbox. AdSense review
  itself can take 2–6 weeks and may require a resubmission.
- **Months 3–6:** first trickle of impressions if pages rank. Tens of
  dollars/month is a normal early result.
- **Scale = portfolio:** the model compounds by adding tools and sites,
  not by waiting. Each new tool is ~1 request to Claude.
- The video's $500k/month site has years of age and millions of
  backlinks. The realistic aim: build 20–50 tools across niches, keep the
  winners, kill the losers, reach $500–$2,000/month within a year of
  consistent adds. Not guaranteed — traffic depends on Google.

## What accelerates it (tell Claude when ready)

1. **More tools** — highest ROI. Especially low-competition "generator"
   keywords found via SERP-gap research.
2. **Cloudflare** (free) — put the domain on Cloudflare for speed + analytics.
3. **A second niche site** — calculators or converters; same engine.
4. **Keyword research tool** (paid, optional later) — to systematically
   find queries where new sites are ranking.

## Repo layout

- `build.py` — the entire site: config, tools, templates. Edit → `python3 build.py`.
- `public/` — built site (what gets served locally).
- `docs/` — built site copy that GitHub Pages serves (deploy.sh manages it).
- `deploy.sh` — build + push + Pages, idempotent.
