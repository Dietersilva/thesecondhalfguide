# The Second Half Guide — operating notes

Read this before touching anything. It is the accumulated result of a lot of
decisions that are not obvious from the code, and several that were made by
getting them wrong first.

**thesecondhalfguide.com** — a static site for readers roughly 55–70.
Author and owner: **Edward Silva**. Deployed on Vercel from `main`; every push
to `main` goes live within a minute or two.

---

## 1. The editorial rule, which decides most arguments

> **A 55+ lifestyle page. Not an advice page. Facts people need to know as
> they near 60.**

This is the owner's own framing and it is the single most useful test:

- **Keep** a piece that states a fact with a **date, a number, or a
  threshold**. "The 2026 Part D out-of-pocket cap is $2,100." "You get seven
  months around your 65th birthday and missing it costs you permanently."
- **Cut** a piece that weighs "should you do X with your money." Those are
  advisor essays. They need credentials the site does not have, they age badly,
  and they are the exact genre this site exists as an alternative to.

A useful phrasing of the difference: *report the rule, not the decision.*
`/social-security-62` is the edge case — it survives because it is
overwhelmingly arithmetic, not counsel.

Related and load-bearing: **the site is a publisher, not an advisor.** Edward
is a computer professional of 40+ years, not a CFP, attorney, or licensed
agent. Never write anything that reads as personalized advice. The disclaimers
on `/about` and `/privacy` say this explicitly; do not undercut them.

### Why this matters more than it looks

Every topic here is **YMYL** (Your Money or Your Life) — Medicare, Social
Security, taxes, fraud. Google holds these to its highest quality bar and the
author has no professional credential to lean on. Verifiable facts with cited
sources are the entire defense. Give that up and there is no site.

---

## 2. Verification — the part that is actually the product

Every load-bearing number gets checked against the issuing agency before it is
written. Not "it sounds right," not "another site says so."

**Replaced 19 December 2026.** This section used to say that, because the
sandbox proxy blocks agency sites, verification could mean agreement across
search results. That is no longer acceptable. Search snippets drop exceptions,
penalties and effective dates, which is exactly where a reader over 55 gets
hurt, and the 15 December 2026 drafts were held by an outside audit for that
reason. **Search finds the page; only the full page verifies the fact.** Every
draft now has to pass the publication gate in section 8. A shell `curl` still
fails on agency hosts; a browser or a full-page fetch does not (see section 8
for which tools reach which sites).

Two rules learned the hard way:

- **Never "correct" a URL by pattern.** A CMS link reading
  `2026-medicare-parts-b-premiums-deductibles` was "normalized" to
  `...premiums-and-deductibles` because that matched their historical scheme.
  The new form was a 404 and it broke a working link across three articles.
  **If you did not verify the replacement resolves, do not change the link.**
- **Never bulk find-and-replace across text without masking URLs and `href`
  values.** A "corrected" word inside a link is a dead link. When the British
  spellings were fixed, all 171 external URLs were diffed before and after to
  prove none moved.

If a number cannot be confirmed, **omit it**. `/numbers` deliberately has no
FTC phone number for exactly this reason and points at `reportfraud.ftc.gov`
instead. On a page whose promise is "this is safe to call," an unverified
entry is worse than a missing one.

### Outside audits are leads, not instructions

Two outside fact-checks have been useful and both were wrong often enough to
matter. Treat their output as a list of things to verify, never as text to
paste. Specifically:

- One of them gave **opposite advice on the same claim across two passes**.
  On Massachusetts Medigap it first said to add year-round guaranteed issue,
  then said to remove the February–March window, then rejected the year-round
  wording it had asked for. The regulation, 211 CMR 71.10, carries **both**
  facts: issuers may not deny or price on health status *at any time*, and a
  required annual open enrollment runs 1 Feb – 31 Mar. Neither exclusive
  framing was right. Go to the rule.
- It has twice reported already-corrected text as still live, because it was
  reading a cached copy. Verify currency against the deployed files yourself
  before accepting a "still broken" claim.
- Where it is reliably good is **overstatement** — "always", "never", "the
  largest", "will" where "may" belongs. Most of its true findings are that
  shape.

### The failure that checking numbers does not catch

A figure can be perfectly current while **the rule it describes has been
repealed, replaced or made universal** — and the article still reads fine,
which is exactly why nobody notices.

`/airport-security` was built on the TSA exemption letting passengers 75 and
over keep their shoes on. DHS ended the shoes-off requirement for everyone on
8 July 2025. Every number in the piece stayed correct. Its entire premise was
dead, and it survived two outside audits before anyone caught it.

So before checking any figure, ask of the article: **does the rule, program,
threshold, form, exemption or agency practice this is built on still exist, in
this form, and still apply to the people it says it applies to?** Watch for an
exemption that became universal or was withdrawn, a program renamed or ended,
a form or appeal route replaced, a temporary provision that expired, a court
decision or final rule, or an age that now varies by birth year where it used
to be one number.

A dead premise needs a rewrite, not an edit. Flag it rather than patching
around it.

Every article carries **"Checked on <date> against the sources listed below"**.
It used to say "against primary sources", which implied reading the agency's
own page — something this sandbox cannot do. Do not restore that wording, and
do not move the checked date for an article you did not actually re-verify.

---

## 3. Voice

Written for a smart adult who is not stupid and is not a child. Specifically:

- Plain, declarative, unhurried. Short sentences do the heavy lifting.
- **Never** patronize. No "as we age," no "seniors should remember to," no
  cheerleading about how sixty is the new forty.
- Lead with the fact. The reader's time is the scarcest thing in the exchange.
- Concrete beats abstract every time: `$2,100`, `15 October`, `seven months`.
- A dry, humane aside is welcome. Jokes at the reader's expense are not.
- Second person is fine. Hedging stacked three deep is not.
- **American English.** This matters and has bitten before: 189 British
  spellings had to be removed, including *enrolment* 41 times on a site about
  Medicare **enrollment**. Watch for: enrollment, program, curb, license,
  center, judgment, aging, traveling, gray, skeptical, specialty, fall (not
  autumn), line (not queue), elevator (not lift).

Two lines of the site's own copy that set the register:

> "Smart, practical information for people roughly 55–70."
> "What nobody tells you about the 10 years surrounding retirement."

**Length:** 1,050–1,350 words. Below ~900 it reads thin; above ~1,500 it stops
being the thing this site is.

**Structure that works:** hook → what actually changes → a fact table → the
part nobody mentions → what to do about it. Most articles carry a
`facts()` table and several carry a `check()` list; see `_src/build_articles.py`.

---

## 4. How the site is built

The repo root **is** the deployed site. Vercel serves it statically. Sources
live in `_src/`, which `.vercelignore` keeps out of the deployment.

```bash
python3 _src/publish.py --check   # build, report what would change
python3 _src/publish.py           # build and sync into the repo root
git add -A && git commit && git push   # deploy
```

`publish.py` runs four builders in order:

| script | produces |
|---|---|
| `build_templates.py` | expands font placeholders in the five `*.template.html` pages |
| `build_pages.py` | About, Contact, Privacy, Numbers, Subscribed |
| `build_articles.py` | every article, from `articles_batch2..8.py` |
| `build_site.py` | assembles `_src/site/`: one stylesheet, heads, sitemap, headers |

- **Every page needs a `DESCRIPTIONS` entry.** Without one the build falls
  back to the page dek, which is written to be read on the page and usually
  runs past the ~158 characters a search result shows. Write it for the result
  page instead: 120–158 characters, with the words a reader would actually
  type near the front. It feeds the meta description, `og:description` and the
  JSON-LD in one go.
- **Every article needs a homepage category link.** The category lists in
  `second-half-guide.template.html` are hand-maintained, and "Just published"
  rotates. Two pieces once fell off the front page without ever being added to
  a category, leaving them linked from nowhere a reader would browse. The
  build now fails with the offending slugs rather than shipping them, so add
  the link when you add the article.
- **Never hardcode a count.** The homepage sentence "N pieces published so
  far" is filled from `{{ARTICLE_COUNT}}` at build time, counting pages with
  the article layout. It read "Forty-five" for a while after the count was
  forty-nine. If you add another figure like it, derive it the same way.

**Adding an article:** append a dict to the newest `articles_batch*.py`, then
run `publish.py`. Add a `DESCRIPTIONS` entry in `build_site.py`, and add the
slug to `LATEST` (newest first) so it appears under "Just published". Add to
`PROMO_POOL` only if it has broad appeal.

### Things in the build that will bite you

- **CSS is scoped by body class.** Every page brought its own `<style>`, and
  several defined `.wrap` at different widths; concatenating them let the last
  definition win everywhere and silently broke the homepage layout. Rules are
  now scoped under `body.hub` / `body.doc` / `body.article`. Only `:root`,
  `*`, `html` and `@font-face` stay global. Do not add unscoped rules.
- **The stylesheet filename carries a content hash.** It used to be a fixed
  `/styles.css` cached for a week, so returning readers kept stale CSS and new
  markup rendered unstyled. The hashed name is what pages link to. A copy is
  also written to the old `/styles.css` path on a five-minute cache, purely so
  browsers still holding pre-hash HTML get a working stylesheet instead of a
  404 — do not remove it, and do not link pages at it.
- **The footer is generated for every page** in `build_site.py`. Do not hand-
  edit footers; four pages once drifted to "Privacy Policy — coming soon" and
  lost their links to About, Contact and Privacy entirely.
- **CSP allow-lists inline scripts by SHA-256 hash.** No external scripts, no
  `unsafe-inline`. `form-action` names Kit's endpoint only. If you add an
  inline script it is hashed automatically; if you add an external one it will
  be blocked, and that is deliberate.
- **Cache headers are order-sensitive.** Vercel applies later matching header
  rules over earlier ones, so the catch-all `Cache-Control` must stay listed
  before the long-cache rules for fonts, the hashed stylesheet and images —
  otherwise it overrides them and every asset revalidates on every visit.
- **`ADS_LIVE = False`.** Ad slots currently render house promos for other
  articles. Flip to `True` only once AdSense is approved.
- **`KIT_FORM_ID` is set** and the Wednesday Letters signup is live on the
  homepage and every article. It posts to Kit's plain-HTML endpoint, not their
  JavaScript embed, because the CSP forbids external scripts. Leave the value
  alone; setting it to None silently removes the signup everywhere.

---

## 5. What is already covered

Do not duplicate these. Check the list before proposing a topic.

- `/advantage-vs-original` — Advantage or Original: what actually differs
- `/aging-in-place` — Aging in place: staying home is a goal, not a plan
- `/airport-help` — The airport help you're entitled to
- `/airport-security` — Airport security after 75, and PreCheck
- `/approaching-60` — What actually changes approaching 60
- `/bank-imposter-scam` — The call that empties bank accounts
- `/beneficiary-form` — Your beneficiary form may outrank your will
- `/cola` — The COLA: why a raise doesn't feel like one
- `/cruise-medical` — Getting sick on a cruise
- `/digital-estate` — Who gets your digital life
- `/downsizing-math` — Downsizing: the arithmetic people skip
- `/driving` — The driving conversation
- `/drug-cap` — The $2,100 drug cap
- `/enrollment-scams` — Why your phone rings more in October
- `/falls` — Falls: the numbers, and what reduces them
- `/five-minute-rule` — Why scammers need you to act right now
- `/free-college` — Free college classes after 60
- `/go-go-years` — The "go-go years" are real, not a deadline
- `/gold-courier-scam` — When the scammer sends someone to your door
- `/hearing-aids` — What the over-the-counter rule changed
- `/irmaa` — The Medicare surcharge set by your income from two years ago
- `/observation-status` — Observation vs. admitted, and the three-day rule
- `/medigap-window` — The one-time six-month Medigap window
- `/rmd-deadline` — RMDs by birth year, the 25% penalty, and QCDs
- `/long-distance` — The new long-distance grandparent
- `/long-term-care` — Long-term care: the numbers
- `/medicare-enrollment` — The deadline that never forgives you
- `/medicare-gaps` — What Medicare doesn't cover
- `/medicare-savings` — The help millions qualify for and never claim
- `/numbers` — The numbers worth keeping by the phone (printable)
- `/on-call` — Being available without being on call
- `/open-enrollment` — What the 15 October window is for
- `/parks-pass` — The National Parks Senior Pass
- `/passport-traps` — Passport rules that turn people away
- `/power-of-attorney` — For while you're still here
- `/property-tax` — The break you might already qualify for
- `/romance-scams` — Intelligence was never the issue
- `/senior-age` — When does "senior" actually start?
- `/senior-deduction` — The new $6,000 senior deduction
- `/social-security-62` — Filing at 62, by the arithmetic
- `/social-security-login` — Locked out of your SSA account
- `/the-big-trip` — The big trip, done right
- `/travel-insurance` — What are you actually buying?
- `/travel-medications` — Flying with medications and equipment
- `/vaccine-ages` — The vaccine schedule nobody hands you
- `/voice-cloning` — When the voice sounds like your grandchild
- `/wellness-visit` — The free Medicare visit almost nobody uses
- `/wep-gpo-repeal` — The pension rule that cut your benefit is gone
- `/widows-penalty` — The widow's penalty
- `/wednesday-letters` — Reader correspondence
- `/christmas-bird-count` — The Audubon Christmas Bird Count, and how a feeder count works
- `/flying-with-a-grandchild-tsa` — TSA rules for a child and the adult, domestic flights
- `/holiday-flying` — Holiday flying: FAA busiest day, TSA ID rules, TSA Cares, lithium batteries
- `/holiday-gift-card-delivery-scams` — AARP holiday scam figures, gift cards and delivery texts
- `/medicare-advantage-oep` also carries the "missed open enrollment" material: SEPs, 5-star SEP, Part D penalty

This list is not exhaustive: it stops at the pages written before late 2026. Before proposing a topic, also list the root `*.html` files and read any close page.

### Known gaps

The four gaps identified in August 2026 — IRMAA, observation status, the
Medigap window, and RMDs/QCDs — are all now written. There is no standing
backlog. When the week's news is thin, look for what has actually changed
rather than reaching for a list; if nothing has, a quiet week is the right
answer.

**Seasonality:** Medicare Annual Enrollment runs **15 October – 7 December**.
That is when this vertical's advertising money exists. Anything meant to earn
that traffic must be published and indexed *well before* mid-October.

---

## 6. House rules for automated runs

The Friday routine **drafts; it does not publish.** Work goes to a branch and
a pull request, never to `main`. Reasons, in order:

1. **Google's scaled-content-abuse policy** targets mass-produced content
   published without meaningful human review. The penalty is not a weak
   article, it is deindexing the domain.
2. **YMYL.** One wrong threshold published unreviewed discredits the other
   forty-six pages.
3. **AdSense is not approved yet.** Unreviewed volume arriving during review
   is a rejection risk.
4. **Primary sources are unreachable from here** (see §2). Human review is
   what keeps the "checked against primary sources" line honest.

So: **2–3 pieces per run**, each one fully built and verified, pushed to a
branch. Vercel builds a preview URL for the branch automatically, so the
owner can read them as they will actually look before merging.

Do not merge to `main`. Do not flip `ADS_LIVE`. Do not change prices,
thresholds, or the privacy policy without saying so prominently in the PR
description — the privacy policy is with an attorney.

---

## 7. Added 24-25 November 2026

- **Primary sources can now be read in the desktop app.** The sandbox limitation in section 2
  still applies to `WebSearch` and plain HTTP, but the built-in browser pane opened tsa.gov,
  ssa.gov, cdc.gov, fda.gov, ftc.gov and medicare.gov directly on 24 November 2026. Use it, and say
  "opened directly" only when it was. travel.state.gov sits behind a Cloudflare challenge and
  cannot be read this way. Collapsed accordions need the page's `textContent`, not `get_page_text`.
- **Script link checks give false alarms.** A Python checker got 403 from most agency sites and
  a 404 from every ftc.gov URL, all of which loaded fine in a real browser. Treat 403 and 404 from
  an agency host as "unverified", then open it in the browser before editing any link.
- **Do not open a PDF in the browser pane**: it triggers a save dialog on the user's screen.
- **Counts are checked at build time.** `check_counts.py` runs inside `publish.py` and fails
  the build if a hub's "N pieces" or the homepage count disagrees with what is linked. The
  planner launch page is installed by `publish.py`, not built, so it is deliberately not counted.
- **Every built page has a skip link** (`header_block` in `build_site.py`) and `<main>` carries the
  target id. The two planner pages are static files and carry the link in their own source.
- **Fact tables stack on phones** (600px and under) so the description column is never clipped.
- **Search covers the planner**: the two static planner entries are appended in `build_site.py`.
- **Ad-slot house promos rotate with the article pool**, so adding one article regenerates
  promo blocks on about 200 pages. That is expected, not a bug.
- **Friday drafts**: write 2-3 articles, each from pages actually opened; leave out any number
  that could not be confirmed; no `[VERIFY]` text in a draft. Reader-facing text must not mention
  this file or the internal claim tables. Every draft must pass section 8 before its PR opens.

---

## 8. The publication gate (permanent, added 19 December 2026)

The owner's instruction after the 18 December audit: every amount, date and
exception is checked on the **full official page**, and snippet-only sourcing is
not acceptable. This gate applies to every new article, every edit to a live
article, every recheck, every Friday run and every monthly audit. It overrides
any routine prompt that says otherwise. Nothing is published, merged, posted or
emailed without the owner's explicit approval.

### Before anything is written

1. **Check for a live page first.** List the root `*.html` files and read any
   close page. If the topic is already covered, fix that page instead of writing
   a new one. Two of the four 15 December drafts duplicated `/rmd-deadline` and
   `/medicare-advantage-oep`; the third repeated `/christmas-bird-count`.
2. **Check the premise** (section 2): does the rule still exist, in this form,
   for these people?

### Every material claim

A material claim is any amount, limit, percentage, date, deadline, age, phone
number, eligibility rule, exception, penalty or link a reader could act on.

3. **Read it on the issuing organization's own full page**, not a search result,
   an AI summary, a news story or another site's summary. Search is how you find
   the page, never how you confirm the fact.
4. **Classify it** in the PR's claim log as CONFIRMED, INCORRECT, INCOMPLETE,
   OUTDATED or UNVERIFIED, with the source URL, the date checked and how it was
   read (browser opened directly, or full-page fetch).
5. **Anything not CONFIRMED stays out**, or is attributed in the copy to who said
   it ("KFF reports") and kept out of fact tables. Never split the difference
   between sources. A proposed rule is called a proposed rule.
6. **Amounts**: the exact figure, its year, and whether it is per person, per
   household, per month or per year.
7. **Dates**: the year is stated, and countdowns ("you have 16 days") are never
   used, because the page outlives the countdown.
8. **Phone numbers and links**: read on the agency's own page, and the link opened
   and loading. Never build or "fix" a URL by pattern.
9. **Exceptions and penalties**: for every rule, look on the same page for who is
   exempt, what happens if you miss it, and how it is corrected or appealed. This
   is where snippets fail.
10. **Surveys**: record who was surveyed, how many, when and how, and use the
    survey's own wording. "Targeted by or experienced" is not "experienced". Do
    not describe a survey of all adults as a finding about older adults.

### Before the PR

11. **Harm check**: read the piece as a reader who acts on it. Could anything cause
    a missed deadline, a penalty, lost coverage, a health risk or lost money? Add
    the warning or the exception, or cut the claim.
12. **Newer information**: search once more for anything published since the
    sources were read (a correction, an extension, a new figure).
13. **Professional review**: tax, Medicare and legal pieces say plainly that they
    are general information, and the PR says where the owner may want a
    professional to look. Never claim a review that did not happen.
14. **Record**: the article's `checked` date is the day its claims were actually
    read on full pages, and its sources list holds those pages, primary first.
15. **Then** build (`publish.py --check`, then `publish.py`), push a branch, open a
    PR with the claim log, and stop. The owner merges.

### Which tools reach which sites (as of 19 December 2026)

- The cloud browser (`mcp__remote-browser__*`) opened irs.gov, ssa.gov and
  federalregister.gov directly. tsa.gov and aarp.org refuse it.
- `WebFetch` read medicare.gov, cms.gov, consumer.ftc.gov, faa.gov and irs.gov
  pages in full. It refused tsa.gov and aarp.org.
- tsa.gov and aarp.org were read in the owner's own Chrome, with his permission
  for that session. Without that, a claim that rests only on those sites stays
  UNVERIFIED.
- Do not open PDFs in a browser pane; use a full-page fetch for those.


## IndexNow (Bing instant indexing)

`build_site.py` writes the key file `<INDEXNOW_KEY>.txt` into the site, and
`.github/workflows/indexnow.yml` sends the pages changed by each push to `main`
to IndexNow once the deploy is live. Bing shares IndexNow submissions with the
other engines that use the protocol, and DuckDuckGo, Yahoo and ChatGPT search
lean on Bing's index. The key is public by design. If you change it, change
it in both places. To submit every page once, run the workflow by hand with
"all" ticked.
