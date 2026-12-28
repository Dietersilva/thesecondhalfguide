#!/usr/bin/env python3
"""Assemble the deployable static site from the artifact pages.

The artifact builders inline fonts and link to claude.ai URLs, which is right
for previewing but wrong for a real site. This turns that output into:
  - one shared styles.css and real .woff2 files instead of 24 copies of base64
  - clean root-relative paths (/about, /medicare-enrollment)
  - a proper <head> per page: description, canonical, Open Graph, favicon
  - sitemap.xml, robots.txt, vercel.json security headers
"""

import base64
import html as html_mod
import hashlib
import json
import os
import re
import shutil

from related import related_for

SITE = 'site'
SRC_DIR = os.path.dirname(os.path.abspath(__file__))
ORIGIN = 'https://thesecondhalfguide.com'
INDEXNOW_KEY = '607acdf79350857602beecd82e623bc4'  # must match .github/workflows/indexnow.yml

# artifact uuid -> site path
ROUTES = {
    'd7289b2f-07da-4008-b5cf-6c2547f70169': '/',
    '9547133b-a75a-4f81-b112-6ed4d1034a63': '/about',
    'bde95ba2-582b-4a77-af16-559d0beb862c': '/contact',
    '01d12169-239a-4780-afc1-244fead8ddd6': '/privacy',
    # original four
    '7ccf5206-2e2c-42c9-a49c-cbb27d5f88b5': '/approaching-60',
    'c1ae0269-8005-42bc-aa20-4bf4c8d1a177': '/social-security-62',
    'c9bd23f5-82bb-469a-aaf8-592026422822': '/bank-imposter-scam',
    '88860eb8-0dc4-4cad-a053-b4b17afa6fc8': '/wednesday-letters',
}

DESCRIPTIONS = {
    # Written for the result page, not the article: 120-158 characters, with
    # the words a reader would actually type near the front. Anything not
    # listed here falls back to the page dek, which is usually too long.
    '/': 'Smart, practical information for people roughly 55–70 — the dates, thresholds and dollar figures of the ten years surrounding retirement, checked and dated.',
    '/medigap-window': 'The one-time six-month Medigap window: when it starts, what guaranteed issue means, and what insurers may ask about your health once it closes.',
    '/follow': 'Follow new Second Half Guide articles for the whole site or one topic, free in a feed reader app. No sign-up and no email needed. Here is how.',
    '/numbers': 'The real phone numbers for Medicare, Social Security, fraud reporting and local help — checked, with hours, and printable for the kitchen drawer.',
    '/rmd-deadline': 'Required minimum distributions in 2026: the age by birth year, the first-year trap, the 25% penalty, and the charitable route that skips the tax.',
    '/404': 'The page you asked for could not be found. Search the guide, pick a topic, or start from the home page.',
    '/subscribed': 'Confirm your subscription to Wednesday Letters from The Second Half Guide — and what to do if the confirmation email has not arrived yet.',
    '/about': 'Who writes The Second Half Guide, how it is funded, how the facts are checked, and the standards it holds itself to. Published by Edward Silva.',
    '/advantage-vs-original': 'Medicare Advantage or Original Medicare: what each one is, how the money works, and the one decision that gets much harder to reverse later on.',
    '/airport-security': 'TSA ended the shoes-off rule for everyone in July 2025, deleting the one screening benefit of turning 75. What PreCheck and Global Entry still buy you.',
    '/airport-help': 'Wheelchairs, escorts through the terminal, help through security — all free and yours by law. Almost entirely unused, because nobody tells you.',
    '/approaching-60': 'What actually changes as you approach 60: the deadlines worth a calendar entry, the thresholds that matter, and the many that are only marketing.',
    '/bank-imposter-scam': 'How the bank impostor call works, why it defeats careful people, and the one sentence that stops it — plus what to do if one has already reached you.',
    '/cola': 'Social Security rose 2.8% for 2026. For an average retired worker on the standard Part B premium, Medicare took back about a third before it arrived.',
    '/contact': 'Reach The Second Half Guide: corrections, topic suggestions and reader stories. A real person reads everything, and corrections are especially welcome.',
    '/cruise-medical': 'There is a doctor on board, they bill you, and Medicare almost certainly does not apply. What shipboard care costs, and what evacuation can run to.',
    '/digital-estate': 'Photographs, bills and password resets now live behind a login — and a password is not the same as permission. What an executor can actually reach.',
    '/downsizing-math': 'Selling a big house and buying a small one may free up less than you think. The costs that decide it are the ones nobody puts in the spreadsheet.',
    '/driving': 'Age alone is a poor predictor of who should stop driving. The specific, checkable things that are better ones — and the road in between the two.',
    '/drug-cap': 'Part D prescription costs now have a hard annual ceiling of $2,100. A genuinely big change — and “out-of-pocket cap” is doing a lot of work.',
    '/enrollment-scams': 'Open enrollment is the one season when unsolicited Medicare contact feels normal. That is what makes it the most profitable weeks of the fraud year.',
    '/falls': 'More than one in four older adults falls each year and fall deaths are up 51% in a decade. The best-supported prevention costs nothing at all.',
    '/free-college': 'Most states let older residents take public-college courses free or cheaply. Rules vary by state, campus, age, and whether you audit or take credit.',
    '/gold-courier-scam': 'The FBI logged about 725 gold-courier frauds in 2025, with $311.8 million lost and 98% of it by people over 60. It ends with a stranger at your door.',
    '/irmaa': 'IRMAA 2026: the Medicare surcharge set by your income from two years ago. The thresholds, why it is a cliff not a slope, and the form that appeals it.',
    '/long-distance': 'Living far from grandchildren changes the mechanics of closeness, not the closeness itself. What has to be built rather than simply absorbed.',
    '/long-term-care': 'What long-term care actually costs in 2026, who pays for it, and what insurance does and does not do. One of the largest risks in retirement.',
    '/medicare-enrollment': 'Miss your Medicare enrollment window without the right coverage and you pay a surcharge every month for life. The seven months that decide it.',
    '/medicare-gaps': 'What Medicare does not cover: teeth, eyes, ears, and the very large one most people do not discover until a parent needs it. Worth knowing early.',
    '/medicare-savings': 'Four Medicare Savings Programs help with premiums and deductibles, plus Extra Help for drug costs. The 2026 income limits are higher than most assume.',
    '/observation-status': 'Observation is a billing status, not a place. Why three hospital nights may not count toward Medicare\'s three-day rule, and the appeal opened in 2025.',
    '/privacy': 'Privacy Policy and Terms for The Second Half Guide: what we collect, the newsletter, advertising cookies, your rights, and the editorial disclaimers.',
    '/property-tax': 'Most states reduce, freeze or defer property taxes at a certain age. Almost none apply it automatically, and the age is lower than people assume.',
    '/senior-age': 'There is no senior birthday. About a dozen unrelated clocks — 50, 55, 59½, 62, 65, 67 — set by different institutions, and only some of them matter.',
    '/aca-subsidy-cliff': 'The enhanced ACA premium tax credits expired at the end of 2025. What that means for marketplace premiums in 2026, and where the subsidy cliff now sits.',
    '/rule-of-55': 'Leave a job at 55 or later and you may tap that employer’s 401(k) penalty-free. The IRS rule, the rollover trap that cancels it, and what still gets taxed.',
    '/delayed-retirement-credit': 'Waiting past full retirement age adds 8% a year to your Social Security check, up to 24% at 70. The published SSA rule, not a hidden bonus.',
    '/no-tax-on-social-security': 'The 2025 law created a $6,000 deduction for people over 65. It did not change how Social Security is taxed — those thresholds are frozen since 1984.',
    '/senior-deduction-phaseout': 'The $6,000 senior deduction shrinks by six cents per dollar above $75,000 single or $150,000 joint, and reaches zero at $175,000. The arithmetic.',
    '/senior-deduction-sunset': 'The $6,000 senior deduction applies to tax years 2025 through 2028 and then ends. What that means for timing a conversion or a sale.',
    '/standard-deduction-65': 'Three separate deductions stack for someone over 65 in 2026: the base, the age-65 addition, and the new $6,000. Together, more than most expect.',
    '/senior-deduction': 'The new $6,000 senior deduction for people 65 and over — temporary, income-limited, and widely misdescribed as “no tax on Social Security.”',
    '/social-security-62': 'Filing for Social Security at 62 cuts your benefit permanently. The arithmetic — the reduction, the break-even, and when filing early still wins.',
    '/social-security-login': 'Your old Social Security username and password no longer work. Nothing went wrong — the sign-in system changed, and getting back in takes 20 minutes.',
    '/voice-cloning': 'The grandparent scam had one reliable flaw: the caller never sounded right. Voice cloning removed it. What still works has nothing to do with the voice.',
    '/wednesday-letters': 'Fiction from The Second Half Guide: twenty-one years of Wednesday mornings at a small-town post office, and the letters that kept on arriving.',
    '/wep-gpo-repeal': 'WEP and GPO cut the Social Security of teachers, firefighters and public employees for decades. Both were repealed, and many affected still don\'t know.',
    '/widows-penalty': 'When one spouse dies, income falls and the tax brackets narrow at the same time. One of the harshest bits of arithmetic in retirement, rarely explained.',
    '/overpayment-clawback': 'SSA can now withhold up to 50% of your monthly check to recover an overpayment. Two deadlines inside the letter — 30 and 60 days — decide when that starts.',
    '/cobra-medicare-trap': 'COBRA keeps your health plan going after a job ends, but it isn’t creditable coverage for Medicare Part B — missing that risks a permanent penalty.',
    '/medicare-advantage-oep': 'Missed Medicare open enrollment? The 1 January–31 March window is for Medicare Advantage only. One change, the 5-star exception and the Part D penalty.',
    '/medicare-2027-costs': "CMS projects lower 2027 Medicare Advantage premiums, a Part D deductible of up to $700 and a $2,400 cap. What an average can't tell you about your plan.",
    '/medicare-90-payment': "CMS announced a one-time $90 rebate for some Original Medicare Part B members. Who is excluded, who to call, and why a bank-details request is a red flag.",
    '/star-ratings-2027': "CMS published the 2027 Medicare Star Ratings on October 8. What the 71% figure measures, what a contract rating covers, and what it can't say about your plan.",
    '/dme-prior-authorization': "From October 15, CMS requires some new equipment suppliers to get approval before delivering and billing certain items. Who it covers and what patients see.",
    '/glp1-bridge': "Through 2027, some Part D members can get certain weight-loss GLP-1 drugs for $50 a month. The drug list, criteria, exclusions and how approval works.",
    '/benefits-at-55': "A few programs truly open at 55, from paid volunteer roles and job training to PACE and an HSA catch-up. Many others start later or depend on income.",
    '/winter-flight-cancellation-refund': "Airline cancelled your flight, even for weather? Federal rules let you take a refund instead of a voucher: the 7- and 20-day limits and how to claim it.",
    '/new-drug-plan-first-weeks': "New Medicare drug plan in January? The one-time temporary refill, the 90-day window, the 72-hour decision clock and the 65-day appeal deadline.",
    '/winter-heating-safety-60': "Winter heating safety after 60: safe room temperatures, hypothermia signs, carbon monoxide alarms, space heater rules and where to find heating bill help.",
    '/free-tax-help-60-ip-pin': "Free tax help for people 60 and older (TCE, AARP Tax-Aide, VITA), what to bring, and how to get an IRS IP PIN during the year-end outage.",
    '/holiday-gift-card-delivery-scams': "Gift cards drained before you give them, fake delivery texts, fake charities: AARP's 2026 holiday scam figures and what the FTC says to do.",
    '/holiday-flying': "The FAA expects 305,000+ holiday flights, nearly 50,000 on 23 December. TSA's ID rules, the $45 ConfirmID fee, TSA Cares and lithium batteries.",
    '/medicare-immigration-status-2027': "A 2025 law limits Medicare to four citizenship and immigration groups. Coverage may end 1 February 2027; SSA allows 60 days to appeal. The rule and dates.",
    '/snap-work-requirements-55-64': "SNAP's work rule now reaches age 64. The three-month limit, the 80 hours, who is exempt, and the exemptions that were removed.",
    '/payment-dates-january-2027': "Social Security and SSI payment dates for December 2026 and January 2027, and why the January payment for some people arrives on 31 December.",
    '/claiming-age-clarity-act': "A new law renames Social Security's early, full and delayed claiming ages. The new names, the deadline, and why no age or dollar amount changes.",
    '/globe-part-b-drugs': "CMS finalized GLOBE, a mandatory Part B drug pricing test for Original Medicare patients in randomly chosen areas. Who is in it, when it starts, the lawsuit.",
    '/search-ad-scam': "The FTC warns that scammers can buy search ads that imitate official health-insurance sites. How to check the real address and where to get verified help.",
    '/roth-catch-up': "Since 2026, 401(k) catch-up contributions for workers 50+ over a prior-year wage threshold must be Roth. Who is covered, which wages count, what 2027 adds.",
    '/etias': "ETIAS, Europe's €20 travel authorization, has no start date, and sites charging for it aren't the EU. What actually applies to Americans at the border now.",
    '/medical-equipment-fraud': 'CMS barred 11 equipment suppliers tied to $3.4 billion in suspected fraudulent billing. What to actually check on your own Medicare statement.',
    '/aca-unauthorized-enrollment': 'CMS canceled 315,000 Marketplace enrollments covering 760,000 people over fraud concerns. How to check whether your own coverage was affected.',
    '/medicare': 'Every Medicare and health-insurance article in one place — enrollment windows, the drug cap, IRMAA, Medigap, and where Medicare stops working.',
    '/money': 'Every dated fact about taxes, deductions and Social Security — the senior deduction, RMDs, IRMAA, the Medigap window, and thresholds that move yearly.',
    '/paperwork': 'Every article on wills, beneficiary forms, digital accounts and power of attorney — explained without the law-school vocabulary, in one place.',
    '/fraud': 'Every scam and fraud-protection article on the site in one place — the current phone, email and gift-card scams, and exactly what to do if one gets through.',
    '/aging': 'Every article on staying home safely — the home changes that matter, falls prevention, downsizing math, driving, and which upgrades are just upsells.',
    '/travel': 'Every travel and discount article on the site — airport security, passport rules, cruise medical coverage, and where the real senior discounts are.',
    '/family': 'Every article on grandparenting and staying close to family in one place — the boundaries, the distance, and the fiction column, Wednesday Letters.',
    '/search': 'Search every article on The Second Half Guide by topic — Medicare, Social Security, taxes, fraud protection or aging in place — and jump straight to it.',
    '/spousal-benefits': 'Married or divorced, you may be owed a Social Security benefit based on a spouse’s record — up to half, not on top of your own. The rules that decide it.',
    '/hsa-medicare-timing': 'Still working past 65 with an HSA? Enrolling in Medicare later can retroactively tax contributions already made. The 6-month rule that avoids the 6% penalty.',
    '/catch-up-60-63': 'For four calendar years only, ages 60–63, the 401(k) catch-up jumps to $11,250 instead of $8,000 — if your plan opts in, and if you know to ask.',
    '/compassionate-allowances': 'SSA added 14 conditions to its Compassionate Allowances list on August 11, 2026, bringing the total to 314. How the disability fast track actually works.',
    '/medicare-card-scam': 'CMS reissued about 1.3 million Medicare numbers this spring as a fraud-prevention measure. Scammers quickly turned the real reissue into a new phone script.',
    '/ssi-wage-reporting': 'SSA’s Payroll Information Exchange now reports many SSI and SSDI recipients’ wages automatically each month. What still has to be reported by hand.',
    '/pickleball-injuries': 'Pickleball ER visits nearly quadrupled since 2018, and adults 50+ are most of them. The numbers, and what actually reduces the injury risk.',
    '/skip-gen-travel': 'Grandparents plan 75% of skip-gen trips and pay for 84% of them. What the survey shows, and the consent paperwork that can stop a trip at the border.',
    '/anoc-letter': 'Every Medicare Advantage and Part D plan generally must send its Annual Notice of Change by September 30. What it says, and the 2027 numbers now confirmed.',
    '/social-security-trust-fund': 'The 2026 Trustees Report in plain numbers: which fund runs short in 2032 and 2034, the share of benefits still payable, and what the dates do not mean.',
    '/cola-scam': "The 3.6% Social Security raise is automatic. The inspector general has warned of fake letters, fees and calls to 'activate' it. What a real notice looks like.",
    '/christmas-bird-count': "The Audubon Christmas Bird Count runs 14 December to 5 January, is free, and welcomes beginners. How a backyard feeder count works, and the counting rule.",
    '/flying-with-a-grandchild-tsa': "TSA does not require ID for children under 18 on domestic flights, but adults must show it. What TSA says about screening kids, formula and strollers.",
    '/part-b-premium-2027': 'CMS set the 2027 Part B premium at $209.40 and the deductible at $292. The Part A numbers, and how much of the 3.6% Social Security raise is left.',
    '/irmaa-2027': 'The 2027 Medicare IRMAA brackets: the surcharge starts above $112,000 single or $224,000 joint on your 2025 return. Part B and Part D amounts by tier.',
    '/tax-numbers-2027': 'The IRS set the 2027 amounts: standard deduction $33,200 joint, $16,600 single, the 65-plus add-on, brackets and the 0% gains line. Not for the 2026 return.',
    '/retirement-limits-2027': 'IRS Notice 2026-66: 2027 401(k) limit $25,500, catch-up $8,500, ages 60-63 catch-up $11,750, IRA $7,500, and the Roth catch-up wage threshold of $155,000.',
    '/medicaid-work-requirements': 'Medicaid work rules start 1 January 2027 for adults 19 to 64. What a 29 October court ruling changed, who is exempt, and the 30-day notice.',
    '/wiser-prior-authorization': 'WISeR adds prior authorization or pre-payment review for some Part B services in six states. Which states, which route, and how Advantage differs.',
    '/tsa-confirmid-fee': 'Since 1 February, flyers without REAL ID or another accepted ID can pay $45 for TSA ConfirmID. Who pays, what it does not guarantee, and where it is paid.',
    '/eclipse-2027': 'The 2 August 2027 total solar eclipse crosses Spain and North Africa to Egypt. Totality lengths, why Cairo misses it, and the next US total eclipse, in 2044.',
    '/uk-eta': 'Americans need a £20 UK Electronic Travel Authorisation before flying to Britain. Validity, how long it takes, who is exempt, and the sites charging more.',
    '/silversneakers-2027': "Original Medicare doesn't cover a gym; some Advantage plans do. How to check whether your SilverSneakers benefit survives 2027 before 7 December.",
    '/earnings-test': "Still working and collecting Social Security before full retirement age? The 2027 limits are $25,560 and $67,920. What counts, what's withheld, what returns.",
    '/ftc-older-adults-fraud-report': 'The FTC says people 60 and older reported about $3 billion lost to fraud in 2025, five times 2020. What the figure counts and what it leaves out.',
    '/medicare-telehealth-2027': 'Congress extended Medicare telehealth through 31 December 2027. Visits from home, what they cost, and what returns on 1 January 2028 if nothing passes.',
    '/prescription-payment-plan': "The Part D payment plan spreads the $2,400 out-of-pocket cap into monthly bills. It doesn't lower costs, and switching plans in open enrollment ends it.",
    '/cola-2027-estimate': 'Social Security announced a 3.6% COLA for 2027. The average benefit, the new earnings limits, the taxable maximum, and what Part B still decides.',
    '/qr-parking-scam': 'The FTC warns scammers are sticking fake QR codes over real ones on parking meters. How the trick works, and the check that stops it.',
    '/ma-plan-exits-2027': 'Humana, UnitedHealthcare and Molina are exiting Medicare Advantage markets for 2027, hundreds of thousands of members combined. What happens if yours is one.',
    '/drug-negotiation-2027': 'CMS finalized new Medicare drug prices months ago, including a 71% cut on Ozempic and Wegovy. Effective January 1 -- what that means, and does not, for you.',
    '/parks-fee-free-days': 'The 2026 fee-free days now exclude nonresidents, and two prior holidays dropped off the list. What it means if you already have the Senior Pass.',
    '/senior-travel-discounts': 'Amtrak still publishes a clear 10% senior discount. The major airlines do not -- what still exists, carrier by carrier, and how to actually check.',
    '/portugal-d7-visa': 'Portugal ties its D7 retirement visa income floor to the minimum wage, which rose again for 2026. What changed, and why renewals get checked again.',
    '/grandparent-529-fafsa': 'A federal rule change removed the FAFSA penalty on grandparent-paid 529 distributions -- but some private colleges use a form that still asks.',
    '/ma-flex-card-2027': 'Starting in 2027, Medicare Advantage debit cards check purchases in real time and unused balances no longer roll into the next year. What changed.',
    '/medicare-marketing-rules-2026': "Medicare's sales rules loosen October 1 -- shorter call recordings, no SOA wait. What changed, and the two protections that did not.",
}

PAGE_FILES = {
    'second-half-guide.html': '/',
    'numbers.html': '/numbers',
    'subscribed.html': '/subscribed',
    '404.html': '/404',
    'about.html': '/about',
    'contact.html': '/contact',
    'privacy.html': '/privacy',
    'approaching-60.html': '/approaching-60',
    'social-security-62.html': '/social-security-62',
    'bank-imposter-scam.html': '/bank-imposter-scam',
    'wednesday-letters.html': '/wednesday-letters',
}

FONT_FILES = {
    'fonts/atkinson-normal-400.b64': 'atkinson-400.woff2',
    'fonts/atkinson-normal-700.b64': 'atkinson-700.woff2',
    'fonts/atkinson-italic-400.b64': 'atkinson-400i.woff2',
    'fonts/fraunces-normal-700.b64': 'fraunces-700.woff2',
    'fonts/fraunces-italic-500.b64': 'fraunces-500i.woff2',
}

FAVICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
    '<rect width="64" height="64" rx="12" fill="#2C6650"/>'
    '<circle cx="32" cy="32" r="19" fill="none" stroke="#FBF3DD" stroke-width="4"/>'
    '<path d="M32 13v19l12 8" fill="none" stroke="#E08E2B" stroke-width="4" '
    'stroke-linecap="round" stroke-linejoin="round"/></svg>'
)


def collect_pages():
    """slug path -> raw artifact html"""
    pages = {}
    for fn, path in PAGE_FILES.items():
        if os.path.exists(fn):
            pages[path] = open(fn).read()
    for fn in sorted(os.listdir('articles')):
        if fn.endswith('.html'):
            pages['/' + fn[:-5]] = open(f'articles/{fn}').read()
    return pages


FONT_FACE_RE = re.compile(r'@font-face\s*\{[^}]*\}', re.S)

# Every page carried its own <style> block, and several define the same
# selectors with different values (.wrap is 1040px on the hub, 760px on an
# article, 680px on a letter). Concatenating them into one stylesheet let the
# last definition win everywhere. Each layout's rules are scoped under a body
# class instead; genuinely global bits (:root, *, html, @font-face) stay shared.
GLOBAL_SELECTORS = {':root', '*', 'html'}


def split_rules(css):
    """Yield top-level (prelude, body_or_None) pairs."""
    i, n, start = 0, len(css), 0
    while i < n:
        c = css[i]
        if c == '{':
            prelude = css[start:i].strip()
            depth, j = 1, i + 1
            while j < n and depth:
                if css[j] == '{': depth += 1
                elif css[j] == '}': depth -= 1
                j += 1
            yield prelude, css[i + 1:j - 1]
            i = start = j
        elif c == ';' and css[start:i].strip().startswith('@'):
            yield css[start:i].strip(), None
            i += 1; start = i
        else:
            i += 1


def scope_css(css, cls):
    """Prefix rules with body.<cls>; return (scoped, global_rules)."""
    scoped, globals_ = [], []
    for prelude, block in split_rules(css):
        if block is None:
            globals_.append(prelude + ';'); continue
        if prelude.startswith('@media') or prelude.startswith('@supports'):
            inner, inner_globals = scope_css(block, cls)
            globals_.extend(inner_globals)
            if inner.strip():
                scoped.append(f'{prelude} {{{inner}}}')
            continue
        if prelude.startswith('@'):
            globals_.append(f'{prelude} {{{block}}}'); continue
        out = []
        for sel in (p.strip() for p in prelude.split(',')):
            if not sel: continue
            if sel in GLOBAL_SELECTORS:
                globals_.append(f'{sel} {{{block}}}'); continue
            if sel == 'body' or sel.startswith('body.') or sel.startswith('body '):
                out.append(sel.replace('body', f'body.{cls}', 1))
            else:
                out.append(f'body.{cls} {sel}')
        if out:
            scoped.append(f'{", ".join(out)} {{{block}}}')
    return '\n'.join(scoped), globals_



# --- House promos -----------------------------------------------------------
# Until advertising is live, the ad slots carry promos for other articles
# rather than dashed placeholders. Unsold inventory becomes internal linking,
# which is worth more to a new site than an empty box announcing it has no ads.
# Flip ADS_LIVE to True when AdSense is approved and the slots come back.
ADS_LIVE = False

# Vercel Web Analytics: a same-origin script Vercel serves for any project
# with Analytics turned on in its dashboard (no npm package needed for a
# static site — that's only required for the React component / custom
# track() events, neither of which this site uses). The toggle here has to
# match the dashboard toggle: turning this on before enabling Analytics in
# Vercel just serves a 404 script tag; leaving it off after enabling in the
# dashboard means Vercel is ready to count visits but nothing loads the
# script.
VERCEL_ANALYTICS = True

# Google Analytics 4 (gtag.js), separate from Vercel Analytics -- Vercel
# counts all traffic, GA4 is the one connected to Search Console and the
# one most ad/marketing tooling expects. GA4_MEASUREMENT_ID is the Web
# stream's own ID (Admin > Data Streams in analytics.google.com), not a
# secret -- it is designed to be public, since it ships in every page's
# HTML. GA4_ANALYTICS gates whether the tag actually renders, same pattern
# as VERCEL_ANALYTICS and ADS_LIVE.
GA4_MEASUREMENT_ID = 'G-5ZNM6R61VB'
GA4_ANALYTICS = True

# Broadly appealing pieces — the ones worth putting in front of any reader.
PROMO_POOL = [
    '/airport-help', '/five-minute-rule', '/senior-age', '/medicare-enrollment',
    '/beneficiary-form', '/free-college', '/parks-pass', '/voice-cloning',
    '/medicare-gaps', '/long-term-care', '/property-tax', '/the-big-trip',
]

AD_SLOT_RE = re.compile(
    r'[ \t]*<div class="((?:wrap-wide |wrap )?ad-slot)">.*?</div>\s*</div>\n?',
    re.S)


def house_promo(target, title, blurb, container):
    """container: the width class the ad slot sat in, or '' if already inside one.

    The promo used to replace the whole slot div, wrapper and all, which left
    the full-width variant with nothing constraining it -- it ran edge to edge
    while every other block on the page was inset. Keep the wrapper.
    """
    open_, close = (f'  <div class="{container}">\n', '  </div>\n') if container else ('', '')
    return (open_
            + f'      <a class="house" href="{target}">\n'
            + f'        <span class="house-label">Also on The Second Half Guide</span>\n'
            + f'        <span class="house-title">{title}</span>\n'
            + f'        <span class="house-blurb">{blurb}</span>\n'
            + f'        <span class="house-more">Read it &rarr;</span>\n'
            + f'      </a>\n' + close)


HOUSE_CSS = """
body.hub .house, body.article .house, body.doc .house {
  display: block; margin: 44px 0; padding: 24px 28px; text-decoration: none;
  background: var(--surface-2); border-radius: var(--radius);
  border-left: 4px solid var(--pine);
}
body.hub .house:hover, body.article .house:hover, body.doc .house:hover {
  background: color-mix(in srgb, var(--gold-soft) 40%, var(--surface-2));
}
body.hub .house-label, body.article .house-label, body.doc .house-label {
  display: block; font-size: 12.5px; font-weight: 700; letter-spacing: 0.07em;
  text-transform: uppercase; color: var(--pine-strong); margin-bottom: 8px;
}
body.hub .house-title, body.article .house-title, body.doc .house-title {
  display: block; font-family: 'Public Sans', system-ui, sans-serif; font-weight: 700; font-size: 21px;
  line-height: 1.25; color: var(--ink); margin-bottom: 6px; text-wrap: balance;
}
body.hub .house-blurb, body.article .house-blurb, body.doc .house-blurb {
  display: block; font-size: 16.5px; color: var(--ink-soft); max-width: 62ch;
}
body.hub .house-more, body.article .house-more, body.doc .house-more {
  display: inline-block; margin-top: 12px; font-size: 15.5px; font-weight: 700;
  color: var(--pine-strong);
}
"""


# Search engines cut a title at roughly 60 characters. These pages' natural
# headlines run longer, so the <title> (and og:title) gets a shorter form while
# the on-page H1 keeps the full wording.
TITLE_OVERRIDES = {
    '/about': 'About The Second Half Guide: The Editor and Our Standards',
    '/contact': 'Contact The Second Half Guide, and Report a Correction',
    '/medicare-enrollment': 'Medicare Enrollment Deadlines and Late Penalties',
    '/medicare': 'Medicare Guides: Enrollment, Costs and Coverage',
    '/money': 'Social Security, Retirement and Tax Rules After 55',
    '/fraud': 'Scam and Fraud Protection: Current Scams and What to Do',
    '/part-b-premium-2027': 'Medicare Part B 2027: $209.40 Premium, $292 Deductible',
    '/payment-dates-january-2027': 'Social Security Payment Dates: Dec 2026 and Jan 2027',
    '/snap-work-requirements-55-64': 'SNAP Work Rules Now Reach Age 64: The 3-Month Limit',
    '/medicare-immigration-status-2027': 'Medicare Eligibility and Immigration Status: Feb 1, 2027',
    '/benefits-at-55': 'Benefits at 55: What Starts Now and What Waits to 62 or 65',
    '/winter-flight-cancellation-refund': 'Flight Cancelled for Weather? You Can Still Get a Refund',
    '/new-drug-plan-first-weeks': 'New Medicare Drug Plan: The Temporary Refill Rule',
    '/winter-heating-safety-60': 'Winter Heating Safety After 60: Cold, CO and Heaters',
    '/free-tax-help-60-ip-pin': 'Free Tax Help at 60+ and the IRS IP PIN',
    '/holiday-gift-card-delivery-scams': 'Holiday Gift Card and Delivery Text Scams: AARP 2026',
    '/holiday-flying': 'Holiday Flying 2026: Busiest Day, TSA ID Rules, Help',
    '/irmaa-2027': '2027 IRMAA Brackets: Surcharge Starts at $112,000 / $224,000',
    '/driving': 'The Driving Conversation: Signs, Checks and Next Steps',
    '/cobra-medicare-trap': 'The COBRA-to-Medicare Trap and the Part B Late Penalty',
    '/star-ratings-2027': '2027 Medicare Star Ratings: What a Star Does and Doesn’t Say',
    '/prescription-payment-plan': 'Medicare Prescription Payment Plan: Same Cap, Monthly',
    '/earnings-test': 'Social Security Earnings Test 2027: $25,560 and $67,920',
    '/tsa-confirmid-fee': 'TSA $45 ID Fee (ConfirmID): Who Pays and Who Does Not',
    '/tax-numbers-2027': '2027 Tax Numbers: Standard Deduction, Brackets, 65+ Add-On',
    '/retirement-limits-2027': '2027 Limits: 401(k) $25,500, IRA $7,500 and Catch-Ups',
    '/medicaid-work-requirements': 'Medicaid Work Requirements 2027: Ages 19-64',
    '/wiser-prior-authorization': 'WISeR: Payment Review in Original Medicare, Six States',
    '/eclipse-2027': '2 August 2027 Total Solar Eclipse: Path and Duration',
    '/uk-eta': 'UK ETA for Americans: The £20 Travel Authorization',
    '/silversneakers-2027': 'SilverSneakers and Medicare Gym Benefits for 2027',
    '/ftc-older-adults-fraud-report': 'FTC Report: Older Adults Reported $3 Billion in Fraud Losses',
    '/medicare-telehealth-2027': 'Medicare Telehealth Is Covered Through 2027',
    '/advantage-vs-original': 'Medicare Advantage vs. Original Medicare: What Differs',
    '/anoc-letter': 'The Medicare Annual Notice of Change, and Why to Read It',
    '/grandparent-529-fafsa': 'The Grandparent 529 Rule Changed. Most Families Missed It',
    '/medical-equipment-fraud': 'The Medical Equipment Fraud Crackdown: What to Check',
    '/medicare-2027-costs': '2027 Medicare Plan Numbers: What an Average Can&rsquo;t Tell You',
    '/overpayment-clawback': 'The Social Security Overpayment Letter and Its Deadline',
    '/parks-fee-free-days': 'National Parks Fee-Free Days Don&rsquo;t Help Senior Pass Holders',
    '/parks-pass': 'Is the National Parks Senior Pass Still a Great Deal?',
    '/spousal-benefits': 'Social Security Spousal Benefits: What You&rsquo;re Entitled To',
    '/ssi-wage-reporting': 'Social Security&rsquo;s Automatic Wage Reporting, and Its Limits',
    # Dec 21 2026 weekly report: titles under 30 or over 60 characters.
    '/aging': 'Aging in Place: Home Safety, Falls, Downsizing and Driving',
    '/travel': 'Travel and Senior Discounts: Airports, Passports, Cruises',
    '/widows-penalty': 'The Widow&rsquo;s Penalty: Lower Income, Narrower Tax Brackets',
    '/wednesday-letters': 'The Wednesday Letters: Fiction from The Second Half Guide',
    '/paperwork': 'Paperwork: Wills, Beneficiary Forms, Power of Attorney',
    '/privacy': 'Privacy Policy and Terms of Use for The Second Half Guide',
    '/family': 'Grandparenting and Staying Close to Family',
    '/the-big-trip': 'The Big Trip, Done Right: The Logistics That Decide It',
    '/approaching-60': 'Approaching 60: What Actually Changes, and What Doesn&rsquo;t',
    '/medicare-gaps': 'What Medicare Doesn&rsquo;t Cover: Teeth, Eyes and Ears',
    '/flying-with-a-grandchild-tsa': 'Flying With a Grandchild: TSA Rules for the Child and You',
    '/standard-deduction-65': 'Standard Deduction Over 65 in 2026: How Three Amounts Stack',
    '/hearing-aids': 'Hearing Aids: What the Over-the-Counter Rule Changed',
}

# --- Latest ------------------------------------------------------------------
# Newest first. An article's topic card is its permanent home; this is a
# time-ordered view of the same pages, not a separate place things live in for a
# week. Add new slugs to the top as they publish.
LATEST = [
    '/benefits-at-55',
    '/winter-flight-cancellation-refund', '/new-drug-plan-first-weeks', '/winter-heating-safety-60', '/free-tax-help-60-ip-pin',
    '/holiday-flying', '/holiday-gift-card-delivery-scams',
    '/medicare-immigration-status-2027', '/snap-work-requirements-55-64', '/payment-dates-january-2027', '/christmas-bird-count', '/flying-with-a-grandchild-tsa',
    '/part-b-premium-2027', '/irmaa-2027', '/tax-numbers-2027', '/retirement-limits-2027',
    '/medicaid-work-requirements', '/wiser-prior-authorization',
    '/tsa-confirmid-fee', '/eclipse-2027', '/uk-eta', '/silversneakers-2027',
    '/earnings-test', '/ftc-older-adults-fraud-report', '/medicare-telehealth-2027',
    '/cola-2027-estimate', '/social-security-trust-fund', '/cola-scam', '/prescription-payment-plan',
    '/medicare-90-payment', '/star-ratings-2027', '/dme-prior-authorization', '/glp1-bridge',
    '/claiming-age-clarity-act', '/globe-part-b-drugs',
    '/search-ad-scam', '/roth-catch-up',
    '/medicare-2027-costs', '/etias',
    '/medical-equipment-fraud', '/aca-unauthorized-enrollment',
    '/ma-flex-card-2027', '/medicare-marketing-rules-2026',
    '/parks-fee-free-days', '/senior-travel-discounts', '/portugal-d7-visa',
    '/grandparent-529-fafsa',
    '/ma-plan-exits-2027', '/drug-negotiation-2027',
    '/anoc-letter', '/qr-parking-scam',
    '/pickleball-injuries', '/skip-gen-travel',
    '/compassionate-allowances', '/medicare-card-scam', '/ssi-wage-reporting',
    '/overpayment-clawback', '/cobra-medicare-trap', '/medicare-advantage-oep',
    '/spousal-benefits', '/hsa-medicare-timing', '/catch-up-60-63',
    '/aca-subsidy-cliff', '/rule-of-55', '/delayed-retirement-credit',
    '/senior-deduction-sunset', '/standard-deduction-65',
    '/no-tax-on-social-security', '/senior-deduction-phaseout',
    '/rmd-deadline', '/medigap-window', '/observation-status', '/irmaa', '/medicare-savings', '/widows-penalty', '/falls', '/wellness-visit',
    '/downsizing-math', '/driving',
    '/gold-courier-scam', '/wep-gpo-repeal', '/social-security-login',
    '/airport-help', '/airport-security', '/passport-traps',
    '/travel-medications', '/cruise-medical', '/the-big-trip',
    '/hearing-aids', '/long-term-care', '/cola',
]
LATEST_SHOWN = 6

# Kit's plain-HTML endpoint, so the form is a normal POST rather than a
# third-party script. The CSP forbids external scripts, and a signup that
# only works with JavaScript enabled is the wrong bet for this audience.
#
# Set this to the numeric form ID from Kit (Grow -> Landing Pages & Forms ->
# your form -> Embed -> HTML). Until it is set the block is left out of the
# build entirely: shipping a form that posts nowhere would collect addresses
# into a void, which is worse than having no form at all.
KIT_FORM_ID = '9792077'
# Kit now serves this on app.kit.com; app.convertkit.com is the older host and
# stays in the CSP so an older form URL would not silently break.
KIT_ENDPOINT = 'https://app.kit.com/forms/%s/subscriptions'

SUBSCRIBE_CSS = """
.signup { border-top: 1px solid var(--line); margin-top: 8px; padding: 40px 0 8px; }
.signup-card {
  background: var(--bg); border: 1px solid var(--line); border-radius: var(--radius);
  padding: 34px 32px; border-top: 4px solid var(--pine); box-shadow: var(--shadow);
}
.signup-card h2 { font-size: 1.7rem; margin: 0 0 6px; }
.signup-card p.why { margin: 0 0 20px; color: var(--ink-soft); max-width: 54ch; }
.signup-form { display: flex; flex-wrap: wrap; gap: 12px; align-items: flex-end; }
.signup-field { display: flex; flex-direction: column; gap: 6px; flex: 1 1 260px; }
.signup-field label { font-weight: 700; font-size: 1rem; }
.signup-field input {
  font: inherit; font-size: 1.05rem; padding: 13px 14px; min-height: 52px;
  border: 2px solid var(--line); border-radius: 9px; background: var(--surface);
  color: var(--ink); width: 100%;
}
.signup-field input:focus-visible { outline: 3px solid var(--focus); outline-offset: 1px; }
.signup-form button {
  font: inherit; font-weight: 700; font-size: 1.05rem; min-height: 52px;
  padding: 13px 22px; border: 0; border-radius: 12px; cursor: pointer;
  background: var(--pine-strong); color: #fff; flex: 0 0 auto;
}
.signup-form button:hover { background: #245543; }
.signup-form button:focus-visible { outline: 3px solid var(--ink); outline-offset: 2px; }
.signup-fine { margin: 16px 0 0; font-size: 0.95rem; color: var(--ink-soft); }
@media (max-width: 520px) {
  .signup-form button { width: 100%; }
}
@media print { .signup { display: none; } }
"""


def subscribe_block(wide):
    """The Wednesday Letters signup. Returns '' until KIT_FORM_ID is set."""
    if not KIT_FORM_ID:
        return ''
    wrap = 'wrap-wide' if wide else 'wrap'
    return (
        '  <section class="signup" id="letters">\n'
        f'    <div class="{wrap}">\n'
        '      <div class="signup-card">\n'
        '        <h2>Wednesday Letters</h2>\n'
        '        <p class="why">One email, Wednesday mornings: the few things that '
        'changed this week for people in their late fifties and sixties, and what '
        'the numbers actually are. No advice, no hype, no selling your address.</p>\n'
        f'        <form class="signup-form" action="{KIT_ENDPOINT % KIT_FORM_ID}" '
        'method="post">\n'
        '          <div class="signup-field">\n'
        '            <label for="letters-email">Your email address</label>\n'
        '            <input id="letters-email" type="email" name="email_address" '
        'autocomplete="email" required>\n'
        '          </div>\n'
        '          <button type="submit">Send me Wednesday Letters</button>\n'
        '        </form>\n'
        '        <p class="signup-fine">Free. Unsubscribe in one click, any time. '
        'We never sell, rent, or share your address &mdash; see the '
        '<a href="/privacy">privacy policy</a>.</p>\n'
        '      </div>\n'
        '    </div>\n'
        '  </section>\n')


RELATED_CSS = """
body.article .related { margin: 40px 0 8px; }
body.article .related h2 {
  font-family: 'Public Sans', system-ui, sans-serif; font-weight: 700; font-size: 24px; margin: 0 0 14px;
}
body.article .related ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 12px; }
body.article .related li {
  background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius);
  padding: 16px 20px; box-shadow: var(--shadow);
}
body.article .related li:hover { border-color: var(--pine); }
body.article .related a {
  display: block; font-family: 'Public Sans', system-ui, sans-serif; font-weight: 700; font-size: 18px; line-height: 1.3;
  color: var(--ink); text-decoration: none; margin-bottom: 4px; text-wrap: balance;
}
body.article .related a:hover { text-decoration: underline; }
body.article .related p { margin: 0; font-size: 16px; color: var(--ink-soft); }
"""


LATEST_CSS = """
body.hub .latest { padding: 8px 0 56px; }
body.hub .latest-grid {
  display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 18px;
}
body.hub .latest-card {
  display: block; text-decoration: none; background: var(--surface);
  border: 1px solid var(--line); border-radius: var(--radius); padding: 24px 26px; border-top: 4px solid var(--pine);
  box-shadow: var(--shadow);
}
body.hub .latest-card:hover { border-color: var(--pine); box-shadow: 0 2px 4px rgba(51,53,42,0.08), 0 12px 28px -12px rgba(51,53,42,0.22); }
body.hub .latest-kicker {
  display: block; font-size: 12.5px; font-weight: 700; letter-spacing: 0.06em;
  text-transform: uppercase; color: var(--pine-strong); margin-bottom: 8px;
}
body.hub .latest-card h3 {
  font-family: 'Public Sans', system-ui, sans-serif; font-weight: 700; font-size: 21px; line-height: 1.25;
  margin: 0 0 8px; color: var(--ink); text-wrap: balance;
}
body.hub .latest-card p { margin: 0; font-size: 16px; color: var(--ink-soft); }
"""


def latest_section(meta):
    cards = []
    for path in LATEST[:LATEST_SHOWN]:
        if path not in meta:
            continue
        headline, blurb = meta[path]
        if len(blurb) > 150:
            blurb = blurb[:147].rsplit(' ', 1)[0] + '&hellip;'
        cards.append(
            f'        <a class="latest-card" href="{path}">\n'
            f'          <span class="latest-kicker">New</span>\n'
            f'          <h3>{headline}</h3>\n'
            f'          <p>{blurb}</p>\n'
            f'        </a>')
    if not cards:
        return ''
    return ('  <section class="latest" id="latest">\n    <div class="wrap">\n'
            '      <div class="section-head">\n        <h2>Just published</h2>\n'
            '        <p>The newest pieces. Everything stays filed under its topic below &mdash; this is '
            'simply what went up most recently.</p>\n      </div>\n'
            '      <div class="latest-grid">\n' + '\n'.join(cards)
            + '\n      </div>\n    </div>\n  </section>\n')

# The four oldest templates still carried a "Privacy Policy & Terms — coming
# soon" span from before those pages existed, so About/Contact/Privacy were
# unreachable from them. Rather than patch each source, the footer is rebuilt
# here for every page, which also keeps a new link (like /numbers) from having
# to be added in four places.
# The wordmark links home, but it is set in ink-colored serif with no
# underline, so it reads as a title rather than a link. "Click the logo to go
# home" is a learned convention and a poor thing to rely on for readers who
# came to the web later. The header is rebuilt with an explicit, underlined
# Home link — omitted on the homepage itself, where it would be a link to the
# page you are on.
HEADER_RE = re.compile(r'<header class="topbar">.*?</header>', re.S)

HEADER_CSS = """
.topnav { display: flex; align-items: center; gap: 20px; }
.topbar-home {
  font-size: 16px; font-weight: 700; color: var(--pine-strong);
  text-decoration: underline; text-decoration-thickness: 2px;
  text-underline-offset: 4px; white-space: nowrap;
}
.topbar-home:hover { color: var(--ink); }
.topbar-search {
  display: inline-flex; align-items: center; justify-content: center;
  width: 36px; height: 36px; border-radius: 50%; color: var(--pine-strong); flex: none;
}
.topbar-search svg { width: 20px; height: 20px; stroke: currentColor; }
.topbar-search:hover { background: var(--surface-2); }
.topic-crumb {
  display: flex; align-items: center; gap: 6px; font-size: 14.5px; font-weight: 700;
  color: var(--pine-strong); text-decoration: none; margin: 0 0 14px; width: fit-content;
}
.topic-crumb:hover { text-decoration: underline; }
/* Three items did not fit a 390px phone before Search was added; the wordmark
   shrinks and the topic CTA gives way first: Home and Search are navigation,
   the CTA is an invitation, and the footer carries the contact route on
   every page anyway. */
@media (max-width: 620px) {
  .topbar .wrap, .topbar .wrap-wide { padding-left: 18px; padding-right: 18px; }
  .wordmark { font-size: 18px; }
  .topnav { gap: 10px; }
}
@media (max-width: 470px) {
  .topnav .topbar-cta { display: none; }
}
@media print { .topnav { display: none; } }
"""

REDESIGN_CSS = """
/* ---- redesign: dark header with a topic bar, colour bands, dark footer ---- */
.skip-link { position: absolute; left: 12px; top: -80px; z-index: 1000; background: #fff; color: var(--pine-strong); padding: 12px 18px; border: 2px solid var(--pine-strong); border-radius: 8px; font-weight: 700; text-decoration: none; }
.skip-link:focus { top: 12px; }
.topbar { background: var(--pine-strong) !important; border-bottom: 0; backdrop-filter: none; }
.topbar .wrap, .topbar .wrap-wide { background: transparent !important; }
.topbar .wordmark { color: #fff; }
.topbar .wordmark em { color: #FBE4B8; }
.topbar .topbar-home, .topbar .topbar-cta, .topbar .topbar-search { color: #fff; }
.topbar .topbar-home:hover, .topbar .topbar-cta:hover { color: #FBE4B8; border-bottom-color: #FBE4B8; }
.topbar .topbar-search:hover { background: rgba(255,255,255,0.14); }
.topics-bar { background: #245543; border-top: 1px solid rgba(255,255,255,0.14); }
.topics-bar > div { display: flex; gap: 6px; overflow-x: auto; padding-top: 0 !important; padding-bottom: 0 !important; scrollbar-width: none; }
.topics-bar > div::-webkit-scrollbar { display: none; }
.topics-bar a { flex: none; color: #fff; font-size: 16px; font-weight: 700; text-decoration: none; padding: 12px 14px; border-bottom: 3px solid transparent; }
.topics-bar a:hover { border-bottom-color: #FBE4B8; background: rgba(255,255,255,0.08); }
.house.house-feature { position: relative; display: grid !important; grid-template-columns: minmax(0, 1fr) 300px !important; grid-template-areas: "label photo" "title photo" "blurb photo" "more photo" !important; column-gap: 40px; align-content: center; background: #1F3A2F !important; border: 0 !important; border-radius: 18px !important; padding: 44px 48px !important; color: #fff; overflow: hidden; box-shadow: 0 20px 44px -20px rgba(31,58,47,0.6) !important; }
.house-feature .house-photo { grid-area: photo !important; width: 100%; height: 100%; min-height: 260px; object-fit: cover; border-radius: 12px; align-self: stretch; box-shadow: -10px 10px 0 #F2B24D; }
.house-feature .house-label { grid-area: label !important; color: #F2B24D !important; }
.house-feature .house-title { grid-area: title !important; color: #fff !important; font-size: clamp(28px, 3.4vw, 40px) !important; line-height: 1.1 !important; max-width: 20ch; margin: 6px 0 14px !important; }
.house-feature .house-blurb { grid-area: blurb !important; color: #E4EFE9 !important; font-size: 18px !important; max-width: 46ch; }
.house-feature .house-more { display: inline-block !important; grid-area: more !important; justify-self: start; align-self: start; margin-top: 22px !important; background: #F2B24D; color: #1F3A2F !important; padding: 13px 24px; border-radius: 10px; font-weight: 700; text-decoration: none !important; }
.house.house-feature:hover .house-more { background: #FBC76E; }
@media print { .topbar, .topics-bar { display: none !important; } .topic-band { background: none !important; color: #000 !important; } .topic-band h1, .topic-band .dek { color: #000 !important; } .topic-band .count { background: none !important; padding: 0 !important; } .topic-body { display: block !important; } .topic-aside { position: static !important; margin-top: 16px; } .article-head, .page-head { background: none !important; box-shadow: none !important; clip-path: none !important; padding-top: 0 !important; } .house.house-feature { background: none !important; color: #000 !important; box-shadow: none !important; border: 1px solid #999 !important; } .house-feature .house-title, .house-feature .house-blurb, .house-feature .house-label, .house-feature .house-more { color: #000 !important; background: none !important; } .house-feature .house-photo, .topic-banner { display: none !important; } .hero, .starthere, .arc-band, .note, .latest, .topics { background: none !important; color: #000 !important; padding-top: 12px !important; padding-bottom: 12px !important; } .hero h1, .hero .hero-lede, .hero .hero-sub, .hero .eyebrow { color: #000 !important; background: none !important; padding: 0 !important; } .hero .hero-photo, .hero-actions { display: none !important; } .hero .btn-primary, .hero .btn-ghost { color: #000 !important; border-color: #000 !important; background: none !important; } footer { background: none !important; color: #000 !important; } footer a, footer span, footer p { color: #000 !important; } }
.article-head, .page-head { background: #E4EFE9; box-shadow: 0 0 0 100vmax #E4EFE9; clip-path: inset(0 -100vmax); padding-top: 34px !important; padding-bottom: 26px !important; margin-bottom: 30px; }
@media (max-width: 760px) { .house.house-feature { grid-template-columns: 1fr !important; grid-template-areas: "photo" "label" "title" "blurb" "more" !important; padding: 24px 20px !important; } .house-feature .house-photo { min-height: 0; height: 170px; margin: 0 8px 20px 0; box-shadow: 8px 8px 0 #F2B24D; } }
footer { background: #2E3024; border-top: 0; color: #E9E6D8; margin-top: 0; }
footer a, footer span { color: #E9E6D8; }
footer a:hover { color: #FBE4B8; }
.hero { background: var(--pine-strong); color: #fff; padding-top: 64px; padding-bottom: 72px; }
.hero h1 { color: #fff; }
.hero .eyebrow { background: rgba(255,255,255,0.14); color: #fff; }
.hero .hero-lede { color: #FBE4B8; }
.hero .hero-sub { color: #E4EFE9; }
.hero .btn-primary { background: #F2B24D; color: #2E3024; border-color: #F2B24D; }
.hero .btn-primary:hover { background: #FBE4B8; }
.hero .btn-ghost { color: #fff; border-color: #fff; background: transparent; }
.hero .btn-ghost:hover { background: rgba(255,255,255,0.12); }
.hero .hero-photo img { box-shadow: 0 18px 40px -18px rgba(0,0,0,0.55); }
.starthere { background: #E4EFE9; padding: 44px 0 52px; }
.starthere-h { font-family: 'Public Sans', system-ui, sans-serif; font-size: clamp(26px, 3vw, 34px); margin: 0 0 22px; color: var(--ink); }
.starthere-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; }
.start-card { display: flex; flex-direction: column; gap: 10px; background: #fff; border-radius: 14px; padding: 22px; text-decoration: none; color: var(--ink); border-top: 6px solid var(--pine-strong); box-shadow: var(--shadow); transition: transform .15s ease; }
.start-card:hover { transform: translateY(-3px); }
.start-lab { font-size: 13.5px; font-weight: 700; letter-spacing: .07em; text-transform: uppercase; color: var(--pine-strong); }
.start-title { font-family: 'Public Sans', system-ui, sans-serif; font-weight: 700; font-size: 20px; line-height: 1.25; }
.start-go { margin-top: auto; font-weight: 700; color: var(--pine-strong); }
@media (max-width: 620px) { .topbar { position: static; } }
@media (max-width: 960px) { .starthere-grid { grid-template-columns: repeat(2, 1fr); } }
@media (max-width: 560px) { .starthere-grid { grid-template-columns: 1fr; } }
.note { background: var(--surface-2); }
.topics { background: #FBF3DD; }
.toc-side { margin: 0 0 28px; padding: 18px 20px; background: #E4EFE9; border-radius: 14px; border-top: 5px solid var(--pine-strong); }
.toc-side-h { margin: 0 0 8px; font-size: 13.5px; font-weight: 700; letter-spacing: .07em; text-transform: uppercase; color: var(--pine-strong); }
.toc-side ol { margin: 0; padding-left: 20px; }
.toc-side li { margin: 0 0 8px; font-size: 16px; line-height: 1.35; }
.toc-side a { color: var(--ink); text-decoration: none; }
.toc-side a:hover { color: var(--pine-strong); text-decoration: underline; }
.prose h2 { scroll-margin-top: 150px; }
.article-head .dek, .page-head .dek { margin-left: 0; margin-right: 0; text-align: left; }
@media (min-width: 1180px) { main .wrap:has(.toc-side) { max-width: 1040px; } main .wrap:has(.toc-side) .article-head { margin-left: 286px; } .toc-side { float: left; position: sticky; top: 150px; width: 250px; margin: 6px 36px 0 0; } .prose { display: flow-root; } }
@media print { .toc-side { display: none; } }
"""

def _scope(css):
    """Prefix every plain rule with `body` so these rules beat the page templates'
    own (later, equal-specificity) inline CSS. @media lines are scoped inside."""
    import re as _re
    out = []
    for line in css.split(chr(10)):
        s = line.strip()
        if not s or s.startswith('/*') or '{' not in s:
            out.append(line); continue
        def pre(sel):
            return ', '.join('body ' + p.strip() for p in sel.split(','))
        if s.startswith('@media'):
            head, rest = s.split('{', 1)
            inner = _re.sub(r'([^{}]+)\{', lambda m: pre(m.group(1)) + ' {', rest)
            out.append(head + '{' + inner)
        else:
            sel, rest = s.split('{', 1)
            out.append(pre(sel) + ' {' + rest)
    return chr(10).join(out)


REDESIGN_CSS = _scope(REDESIGN_CSS)

# Contrast fixes (WCAG AA, 4.5:1 for normal text), added 21 Dec 2026 after a
# PageSpeed Insights accessibility check. Written unscoped and appended last on
# purpose: the per-template rules they correct are body.<layout> scoped, which
# beats the `body footer a` rule above, so the dark footer's links rendered in
# --ink-soft at 2.05:1. Print styles keep winning through their !important.
REDESIGN_CSS += """
body.hub footer a, body.doc footer a, body.article footer a { color: #E9E6D8; }
body.hub footer a:hover, body.doc footer a:hover, body.article footer a:hover { color: #FBE4B8; }
body.article .eyebrow { color: var(--pine-strong); }
body.article .byline span { color: var(--ink-soft); }
body.article .next-up a.btn { background: var(--pine-strong); }
body.article .next-up a.btn:hover { background: #245543; }
"""

SEARCH_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" '
              'stroke-linejoin="round"><circle cx="11" cy="11" r="7"/><path d="M21 21l-4.3-4.3"/></svg>')


TOPIC_NAV = (('medicare', 'Medicare'), ('money', 'Money &amp; taxes'), ('paperwork', 'Paperwork'),
             ('fraud', 'Scams'), ('aging', 'Aging in place'), ('travel', 'Travel'), ('family', 'Family'))


def add_toc(body):
    """Insert a sticky 'On this page' list before the article prose, built from its h2s."""
    start = body.find('<div class="prose">')
    if start < 0 or 'class="toc-side"' in body:
        return body
    end = len(body)
    for marker in ('class="author"', 'class="reader-call"', 'class="sources"', 'class="next-up"'):
        i = body.find(marker, start)
        if i > 0:
            end = min(end, i)
    seg = body[start:end]
    heads = re.findall(r'<h2>(.*?)</h2>', seg, re.S)
    if len(heads) < 3:
        return body
    items, used = [], set()
    def put_id(m):
        text = m.group(1)
        slug = re.sub(r'[^a-z0-9]+', '-', re.sub(r'<[^>]+>|&[a-z#0-9]+;', ' ', text).lower()).strip('-')[:48] or 'section'
        base, n = slug, 2
        while slug in used:
            slug = f'{base}-{n}'; n += 1
        used.add(slug)
        items.append((slug, text))
        return f'<h2 id="{slug}">{text}</h2>'
    seg2 = re.sub(r'<h2>(.*?)</h2>', put_id, seg, flags=re.S)
    toc = ('<nav class="toc-side" aria-label="On this page"><p class="toc-side-h">On this page</p><ol>'
           + ''.join(f'<li><a href="#{s}">{t}</a></li>' for s, t in items) + '</ol></nav>')
    return body[:start] + toc + seg2 + body[end:]


def header_block(cls):
    wrap = 'wrap' if cls == 'hub' else 'wrap-wide'
    home = '/#top' if cls == 'hub' else '/'
    nav = '' if cls == 'hub' else '      <a class="topbar-home" href="/">Home</a>\n'
    search = f'      <a class="topbar-search" href="/search" aria-label="Search the site">{SEARCH_SVG}</a>\n'
    skip = '#top' if cls == 'hub' else '#main-content'
    return (f'<a class="skip-link" href="{skip}">Skip to main content</a>\n'
            '<header class="topbar">\n'
            f'  <div class="{wrap}">\n'
            f'    <a class="wordmark" href="{home}">The <em>Second Half</em> Guide</a>\n'
            '    <nav class="topnav">\n'
            + nav + search +
            f'      <a class="topbar-cta" href="{"#ask" if cls == "hub" else "/#ask"}">'
            'Send us a topic &rarr;</a>\n'
            '    </nav>\n'
            '  </div>\n'
            f'  <nav class="topics-bar" aria-label="Topics"><div class="{wrap}">'
            + ''.join(f'<a href="/{s}">{n}</a>' for s, n in TOPIC_NAV) +
            '</div></nav>\n</header>')


FOOTER_RE = re.compile(r'<footer>.*?</footer>', re.S)
FOOTER_LINKS = (('/about', 'About'), ('/contact', 'Contact'),
                ('/numbers', 'Useful numbers'), ('/privacy', 'Privacy &amp; Terms'))


def footer_block(cls):
    wrap = 'wrap' if cls == 'hub' else 'wrap-wide'
    links = '\n'.join(f'      <a href="{h}">{t}</a>' for h, t in FOOTER_LINKS)
    return ('<footer>\n'
            f'  <div class="{wrap} foot-grid">\n'
            '    <span>&copy; 2026 The Second Half Guide</span>\n'
            '    <span class="foot-links">\n' + links + '\n    </span>\n'
            '  </div>\n</footer>')


# Search engines have no way to tell that these pages are reported facts with
# a named author and a checked date rather than anonymous filler, which is the
# whole distinction a YMYL site lives or dies on. JSON-LD says it outright.
#
# datePublished is deliberately absent: the builder knows when a page was last
# checked but not when it first went up, and a guessed publication date on a
# site whose selling point is verified numbers would be the one lie on it.
def git_dates():
    """slug path -> first-committed date, so datePublished is a fact not a guess.

    datePublished was deliberately left out when the structured data went in,
    because guessing a date on a site whose selling point is verified numbers
    would have been the one lie on it. The repository knows when each page
    first shipped, so the guess is no longer necessary.
    """
    import subprocess
    root = os.path.dirname(os.path.abspath(SRC_DIR))
    out = {}
    try:
        files = subprocess.run(['git', 'ls-files', '*.html'], cwd=root,
                               capture_output=True, text=True, timeout=30)
        for fn in files.stdout.split():
            r = subprocess.run(['git', 'log', '--diff-filter=A', '--format=%ad',
                                '--date=short', '--', fn],
                               cwd=root, capture_output=True, text=True, timeout=30)
            lines = [l for l in r.stdout.split() if l]
            if lines:
                path = '/' if fn == 'index.html' else '/' + fn[:-5]
                out[path] = lines[-1]
    except Exception:
        pass
    return out


MONTHS = {m: i for i, m in enumerate(
    'January February March April May June July August September October '
    'November December'.split(), 1)}
CHECKED_RE = re.compile(r'Checked on (\d{1,2}) (\w+) (\d{4}) against the sources listed below')

PERSON = {
    '@type': 'Person',
    'name': 'Edward Silva',
    'url': ORIGIN + '/about',
    'image': ORIGIN + '/images/edward.png',
}
PUBLISHER = {
    '@type': 'Organization',
    'name': 'The Second Half Guide',
    'url': ORIGIN + '/',
    'logo': {'@type': 'ImageObject', 'url': ORIGIN + '/og.png',
             'width': 1200, 'height': 630},
}


def checked_date(body, published=None):
    """The date a page should report as last modified: its own 'Checked on'
    date if the body states one, else its git first-commit date. Shared by
    the JSON-LD dateModified field and the sitemap's <lastmod>, so a real
    content correction moves both the same way instead of just one.
    """
    m = CHECKED_RE.search(re.sub(r'<[^>]+>', ' ', body))
    if m and m.group(2) in MONTHS:
        return '%s-%02d-%02d' % (m.group(3), MONTHS[m.group(2)], int(m.group(1)))
    return published or ''


def _plain(text):
    # JSON-LD is plain text, not HTML: "isn&rsquo;t" must read "isn't" to a crawler.
    return html_mod.unescape(text) if isinstance(text, str) else text


def json_ld(path, title, desc, canonical, headline, body, published=None,
            image=None):
    desc, headline = _plain(desc), _plain(headline)
    cls = layout_class(path)
    if cls == 'hub':
        node = {'@type': 'WebSite', 'name': 'The Second Half Guide',
                'url': ORIGIN + '/', 'description': desc, 'publisher': PUBLISHER,
                'inLanguage': 'en-US'}
    elif cls == 'doc' or path == '/follow':
        node = {'@type': 'ProfilePage' if path == '/about' else 'WebPage',
                'name': headline, 'url': canonical, 'description': desc,
                'publisher': PUBLISHER, 'inLanguage': 'en-US'}
        if path == '/about':
            node['mainEntity'] = PERSON
    else:
        node = {'@type': 'Article', 'headline': headline[:110], 'url': canonical,
                'description': desc, 'author': PERSON, 'publisher': PUBLISHER,
                'image': image or ORIGIN + '/og.png', 'inLanguage': 'en-US',
                'isAccessibleForFree': True,
                'mainEntityOfPage': {'@type': 'WebPage', '@id': canonical}}
        modified = checked_date(body, published)
        # A page can't be published after it was last checked. The 'Checked on'
        # date is the author's own and the first-commit date is git's, so on the
        # oldest pages (committed a day after their stated check) they can
        # disagree; the earlier of the two is the safer datePublished.
        if published:
            node['datePublished'] = min(published, modified) if modified else published
        if modified:
            node['dateModified'] = modified
    node['@context'] = 'https://schema.org'
    return json.dumps(node, indent=None, separators=(',', ':'), sort_keys=True)


def breadcrumb_ld(path, headline, crumb=None):
    """crumb is (category_name, category_slug) for an article; a category
    hub page passes None since the page itself *is* that level."""
    headline = _plain(headline)
    items = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': ORIGIN + '/'}]
    if crumb:
        cat_name, cat_slug = crumb
        cat_name = _plain(cat_name)
        items.append({'@type': 'ListItem', 'position': 2, 'name': cat_name,
                      'item': f'{ORIGIN}/{cat_slug}'})
    items.append({'@type': 'ListItem', 'position': len(items) + 1, 'name': headline,
                  'item': ORIGIN + path})
    node = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': items}
    return json.dumps(node, indent=None, separators=(',', ':'), sort_keys=True)


# Utility pages: real destinations for a reader mid-flow, but nothing a
# search engine should index or a sitemap should advertise.
NOINDEX = {'/subscribed', '/404'}
ROBOTS = {False: 'index, follow, max-image-preview:large',
          True: 'noindex, follow'}


# The homepage used to state the article count in words, by hand, and it went
# stale the moment anything was published. It is derived from the build now.
ONES = ('zero one two three four five six seven eight nine ten eleven twelve '
        'thirteen fourteen fifteen sixteen seventeen eighteen nineteen').split()
TENS = ('', '', 'twenty', 'thirty', 'forty', 'fifty', 'sixty', 'seventy',
        'eighty', 'ninety')


def spell(n):
    """Small integers in words, since the sentence reads better that way."""
    if n < 20:
        w = ONES[n]
    elif n < 100:
        w = TENS[n // 10] + ('-' + ONES[n % 10] if n % 10 else '')
    else:
        return str(n)
    return w[0].upper() + w[1:]


CATEGORY_SLUGS = ('medicare', 'money', 'paperwork', 'fraud', 'aging', 'travel', 'family')

# The closing disclaimer used to be one generic paragraph on every article,
# which read oddly on a page like the National Parks pass where income and
# health aren't the relevant variables. Swapped per category so the caveat
# actually names what could change the answer for that kind of page. The
# text this replaces is the DISCLAIMER paragraph defined in build_articles.py;
# keep the two in sync if that wording changes.
CATEGORY_DISCLAIMERS = {
    'medicare': 'This is general information, not personal insurance, financial or legal advice. We '
                'report the rules, the numbers and the deadlines as clearly as we can, but plan details, '
                'coverage decisions and premium costs depend on your specific plan. Treat this as a good '
                'place to find the right questions, not a substitute for your plan&rsquo;s own materials '
                'or a licensed adviser.',
    'money': 'This is general information, not personal financial, tax or legal advice. We report the '
             'rules, the numbers and the deadlines as clearly as we can. Your income, filing status, '
             'state and account types can all change how a rule applies to you, so treat this as a good '
             'place to find the right questions, not a substitute for a tax or financial professional '
             'looking at your actual return.',
    'paperwork': 'This is general information, not personal legal advice. We report what the forms and '
                 'rules say as clearly as we can, but estate, beneficiary and power-of-attorney documents '
                 'are governed by your state&rsquo;s law and your own paperwork. Treat this as a good '
                 'place to find the right questions, not a substitute for an attorney reviewing your '
                 'actual documents.',
    'fraud': 'This is general fraud-prevention information, not a substitute for reporting an active '
             'scam. The official reporting and assistance resources linked above are the right next step '
             'if you or someone you know may be a target.',
    'aging': 'This is general information, not individual medical, legal or financial advice. Health, '
             'mobility and care needs vary enough from one household to the next that a specific decision '
             'belongs with a doctor or other professional who knows your situation, not a website.',
    'travel': 'This is general travel information, not personal travel advice. Prices, eligibility rules '
              'and program terms change, and can vary by provider, country or season. Verify current '
              'terms directly with the agency, airline, park or consulate linked above before you rely '
              'on them.',
    'family': 'This is general information, not personal family, financial or legal advice. Every '
              'household is different, so treat this as a good place to find the right questions, not a '
              'substitute for a professional who knows your specific situation.',
}
DISCLAIMER_P_RE = re.compile(r'<p><strong>This is general information.*?</p>', re.S)


def layout_class(path):
    if path == '/': return 'hub'
    if path in ('/about', '/contact', '/privacy', '/numbers', '/subscribed', '/404'): return 'doc'
    if path in ('/search', '/follow') or path.lstrip('/') in CATEGORY_SLUGS: return 'topic'
    return 'article'


def _balanced_divs(html, open_tag):
    """Yield the inner HTML of each <div class="X">...</div> block, matched
    by depth rather than a naive non-greedy regex, since topic-card divs
    nest an icon div and a card-links div inside themselves."""
    tag_re = re.compile(r'<div\b[^>]*>|</div>')
    out, i = [], 0
    while True:
        start = html.find(open_tag, i)
        if start == -1:
            break
        pos = start + len(open_tag)
        depth = 1
        for m in tag_re.finditer(html, pos):
            depth += -1 if m.group(0) == '</div>' else 1
            if depth == 0:
                out.append(html[pos:m.start()])
                i = m.end()
                break
        else:
            break
    return out


def extract_categories(home_html, routes):
    """Pull the topic-grid cards out of the raw homepage, in document order.

    The template's topic-grid is already the one hand-maintained list of
    which article belongs to which category -- the orphan-article check
    depends on it. Parsing it here instead of hand-duplicating the list
    means a hub page and the homepage card can never drift apart; there is
    only ever the one list.
    """
    section = re.search(r'<section class="topics".*?</section>', home_html, re.S)
    cards = _balanced_divs(section.group(0), '<div class="topic-card">')
    assert len(cards) == len(CATEGORY_SLUGS), \
        f'expected {len(CATEGORY_SLUGS)} topic cards, found {len(cards)}'

    def resolve(href):
        m = re.match(r'https://claude\.ai/code/artifact/([a-f0-9-]{36})', href)
        return routes.get(m.group(1), '/') if m else href

    cats = []
    for slug, card in zip(CATEGORY_SLUGS, cards):
        icon = re.search(r'<div class="topic-icon">(.*?)</div>', card, re.S).group(1).strip()
        name = re.sub(r'<[^>]+>', '', re.search(r'<h3>(.*?)</h3>', card, re.S).group(1)).strip()
        blurb = re.search(r'</h3>\s*<p>(.*?)</p>', card, re.S).group(1).strip()
        links = re.findall(r'<a class="tag-live" href="(.*?)">Read: (.*?) &rarr;</a>', card, re.S)
        cats.append({
            'slug': slug, 'name': name, 'icon': icon, 'blurb': blurb,
            'articles': [(resolve(h), t) for h, t in links],
        })
    return cats


HUB_PAGE_CSS = """
body.topic .wrap-wide { max-width: 1120px; margin: 0 auto; padding: 0 24px; }
body.topic .topbar .wrap-wide { display: flex; align-items: center; justify-content: space-between; padding: 16px 24px; gap: 16px; }
body.topic .topics-bar .wrap-wide { padding: 0 18px; }
body.topic .topic-band { background: var(--pine-strong); color: #fff; }
body.topic .topic-band-in { max-width: 1120px; margin: 0 auto; padding: 44px 24px 48px; display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); gap: 48px; align-items: center; }
body.topic .topic-icon { width: 46px; height: 46px; color: #245543; margin-bottom: 14px; }
body.topic .topic-icon svg { width: 100%; height: 100%; stroke: #245543; }
body.topic .topic-band h1 { font-family: 'Public Sans', system-ui, sans-serif; font-weight: 700; font-size: clamp(36px, 5vw, 56px); line-height: 1.04; margin: 0 0 14px; color: #fff; text-wrap: balance; }
body.topic .topic-band .dek { font-size: 20px; line-height: 1.55; color: #E4EFE9; margin: 0 0 20px; max-width: 46ch; }
body.topic .topic-band .count { display: inline-block; font-size: 15px; font-weight: 700; color: #1F3A2F; background: #F2B24D; border-radius: 999px; padding: 6px 16px; margin: 0; }
body.topic .topic-banner { display: block; width: 100%; height: auto; aspect-ratio: 4 / 3; object-fit: cover; object-position: 50% 35%; border-radius: 14px; box-shadow: 14px 14px 0 rgba(242,178,77,0.9); }
body.topic .topic-body { max-width: 1120px; margin: 0 auto; padding: 44px 24px 72px; display: grid; grid-template-columns: minmax(0, 1fr) 340px; gap: 48px; align-items: start; }
body.topic .topic-list { padding: 0; margin: 0; list-style: none; display: flex; flex-direction: column; gap: 10px; counter-reset: piece; }
body.topic .topic-link {
  counter-increment: piece;
  display: flex; align-items: center; gap: 18px;
  background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius);
  padding: 18px 22px; text-decoration: none; color: var(--ink); box-shadow: var(--shadow);
}
body.topic .topic-link::before { content: counter(piece, decimal-leading-zero); flex: none; width: 2.2em; font-size: 15px; font-weight: 700; color: var(--pine-strong); font-variant-numeric: tabular-nums; }
body.topic .topic-link:hover { border-color: var(--pine); box-shadow: 0 2px 4px rgba(51,53,42,0.08), 0 12px 28px -12px rgba(51,53,42,0.22); }
body.topic .topic-link:hover .topic-link-arrow { transform: translateX(3px); }
body.topic .topic-link-title { flex: 1; font-size: 19px; line-height: 1.35; font-weight: 700; }
body.topic .topic-link-arrow { flex: none; color: var(--pine-strong); font-weight: 700; transition: transform .15s; }
body.topic .topic-aside { position: sticky; top: 140px; background: #FBF3DD; border: 1px solid #EBDDB4; border-top: 6px solid #F2B24D; border-radius: var(--radius); padding: 24px 26px; }
body.topic .topic-aside h2 { font-size: 15px; letter-spacing: .06em; text-transform: uppercase; color: var(--ink-soft); margin: 0 0 12px; font-family: 'Public Sans', system-ui, sans-serif; }
body.topic .topic-intro { font-size: 16.5px; line-height: 1.65; color: var(--ink); margin: 0; }
body.topic .topic-intro p { margin: 0 0 12px; }
body.topic .topic-intro a { color: var(--pine-strong); text-decoration: underline; text-underline-offset: 3px; }
body.topic .topic-follow-wrap { margin: 16px 0 0; }
body.topic .topic-follow { display: inline-flex; align-items: center; min-height: 48px; padding: 10px 18px; font-size: 16px; font-weight: 700; color: #fff; border: 2px solid #E4EFE9; border-radius: 10px; text-decoration: none; }
body.topic .topic-follow:hover { background: rgba(255,255,255,0.12); }
body.topic .topic-follow:focus-visible { outline: 3px solid #F2B24D; outline-offset: 2px; }
body.topic .topic-back { display: inline-flex; margin-top: 18px; font-size: 15px; font-weight: 700; color: var(--pine-strong); text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 3px; }
@media (max-width: 900px) {
  body.topic .topic-band-in { grid-template-columns: 1fr; gap: 24px; padding: 32px 18px 36px; }
  body.topic .topic-banner { aspect-ratio: 16 / 6; box-shadow: 8px 8px 0 rgba(242,178,77,0.9); margin-right: 8px; width: calc(100% - 8px); }
  body.topic .topic-body { grid-template-columns: 1fr; gap: 32px; padding: 28px 18px 56px; }
  body.topic .topic-aside { position: static; }
}
@media (max-width: 560px) { body.topic .topic-link { padding: 16px 16px; gap: 12px; } body.topic .topic-link-title { font-size: 17.5px; } }
"""


# Orientation text for the topic hubs that were mostly link lists. Facts here are ones the
# articles themselves carry and source; keep it that way (report the rule, not the decision).
HUB_INTROS = {
    'medicare': '''<p>Medicare runs on dates, and the dates do not forgive. Enrollment around the 65th birthday has a fixed seven-month window, the Annual Enrollment Period for changing plans runs 15 October to 7 December, and the dollar figures reset every January. For 2027 the Part D out-of-pocket cap is $2,400 and the standard Part D deductible is $700.</p>
<p>New to Medicare, start with <a href="/medicare-enrollment">the enrollment deadlines and late penalties</a>, <a href="/advantage-vs-original">Advantage versus Original</a> and <a href="/medicare-gaps">what Medicare does not cover</a>. Already enrolled, <a href="/open-enrollment">open enrollment</a>, <a href="/medicare-2027-costs">the 2027 plan numbers</a>, <a href="/drug-cap">the drug cap</a> and <a href="/irmaa">the income-based surcharge</a> matter most this season. Every piece lists its sources and the date it was checked. This site reports the rules; it does not recommend a plan.</p>''',
    'money': '''<p>Social Security, retirement accounts and taxes after 55 share one feature: small differences in age and timing change the dollars. The 2027 cost-of-living adjustment is 3.6%. Full retirement age is 67 for anyone born in 1960 or later, and filing at 62 pays a monthly benefit about 30 percent smaller in that case.</p>
<p>For Social Security, start with <a href="/social-security-62">filing at 62, by the arithmetic</a>, <a href="/delayed-retirement-credit">what delaying adds</a> and <a href="/cola-2027-estimate">the 2027 COLA</a>. For taxes and accounts, see <a href="/no-tax-on-social-security">what the "no tax on Social Security" law actually did</a>, <a href="/senior-deduction">the senior deduction</a> and <a href="/rmd-deadline">required minimum distributions</a>. The site publishes facts with a date, a number or a threshold, and leaves the decision to you and your own advisers.</p>''',
    'fraud': '''<p>Scams aimed at people in their late fifties and sixties repeat a few patterns: a deadline, a secret, and a request to move money or share a number. A real agency does not ask you to pay to "activate" a benefit, and none of them needs an answer in the next five minutes. Suspected fraud can be reported at reportfraud.ftc.gov.</p>
<p>Start with <a href="/five-minute-rule">why scammers need you to act right now</a>, then the seasonal ones: <a href="/enrollment-scams">the October phone calls around Medicare enrollment</a> and <a href="/cola-scam">the Social Security "COLA activation" scam</a>. <a href="/bank-imposter-scam">The bank imposter call</a> and <a href="/numbers">the numbers worth keeping by the phone</a> cover the rest.</p>''',
    'paperwork': '''<p>A few documents decide what happens when something goes wrong, and most households have them out of date or never made. The ones this site covers are <a href="/beneficiary-form">the beneficiary form that can outrank a will</a>, <a href="/power-of-attorney">power of attorney</a> and <a href="/digital-estate">who gets your digital life</a>. Rules differ by state, so each piece says where the details vary.</p>''',
}


def hub_page(cat):
    cards = '\n'.join(
        f'        <a class="topic-link" href="{href}">\n'
        f'          <span class="topic-link-title">{text}</span>\n'
        f'          <span class="topic-link-arrow">&rarr;</span>\n'
        f'        </a>'
        for href, text in cat['articles']
    )
    n = len(cat['articles'])
    plural = 'piece' if n == 1 else 'pieces'
    return f"""<title>{cat['name']} &mdash; The Second Half Guide</title>
<style>{HUB_PAGE_CSS}</style>

<header class="topbar"></header>

<main>
  <section class="topic-band">
    <div class="topic-band-in">
      <div>
        <div class="topic-icon">{cat['icon']}</div>
        <h1>{cat['name']}</h1>
        <p class="dek">{cat['blurb']}</p>
        <p class="count">{n} {plural} in this topic</p>
        <p class="topic-follow-wrap"><a class="topic-follow" href="/follow#follow-{cat['slug']}">Follow new articles in this topic &rarr;</a></p>
      </div>
      <img class="topic-banner" src="/images/photo/{cat['slug']}.jpg" alt="" width="900" height="600">
    </div>
  </section>
  <div class="topic-body">
    <div class="topic-list">
{cards}
    </div>
    <aside class="topic-aside">
      <h2>About this topic</h2>
      <div class="topic-intro">{HUB_INTROS.get(cat['slug'], '')}</div>
      <a class="topic-back" href="/">&larr; All topics</a>
    </aside>
  </div>
</main>

<footer></footer>
"""


SEARCH_PAGE_CSS = """
.search-hero { padding: 52px 0 8px; }
.search-hero h1 { font-family: 'Public Sans', system-ui, sans-serif; font-weight: 700; font-size: clamp(34px, 5vw, 50px); line-height: 1.06; margin: 0 0 14px; text-wrap: balance; }
.search-hero .dek { font-size: 19px; line-height: 1.6; color: var(--ink-soft); margin: 0 0 24px; max-width: 58ch; }
.search-label { display: block; font-weight: 700; font-size: 1rem; margin: 0 0 8px; }
.search-input {
  font: inherit; font-size: 1.15rem; width: 100%; padding: 16px 18px; min-height: 56px;
  border: 2px solid var(--line); border-radius: 12px; background: var(--surface); color: var(--ink);
}
.search-input:focus-visible { outline: 3px solid var(--focus); outline-offset: 1px; }
.search-status { font-size: 15px; color: var(--ink-faint); margin: 16px 0 0; }
.search-results { padding: 8px 0 60px; display: flex; flex-direction: column; gap: 12px; }
.search-result {
  display: block; background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius);
  padding: 16px 20px; text-decoration: none; color: var(--ink); box-shadow: var(--shadow);
}
.search-result:hover { border-color: var(--pine); }
.search-result-title { display: block; font-size: 17px; font-weight: 700; margin: 0 0 4px; }
.search-result-desc { display: block; font-size: 15px; color: var(--ink-soft); line-height: 1.5; }
.wrap { max-width: 700px; }
"""


def search_page():
    return """<title>Search &mdash; The Second Half Guide</title>
<style>""" + SEARCH_PAGE_CSS + """</style>

<header class="topbar"></header>

<main>
  <div class="wrap">
    <div class="search-hero">
      <h1>Search</h1>
      <p class="dek">Find a specific article by topic &mdash; IRMAA, Medigap, a passport rule, a scam
      you're worried about, anything on the site.</p>
      <label for="q" class="search-label">Search</label>
      <input id="q" type="text" class="search-input" autocomplete="off"
             placeholder="Try &ldquo;IRMAA,&rdquo; &ldquo;passport,&rdquo; &ldquo;scam&rdquo;&hellip;">
      <p id="search-status" class="search-status">Type at least 2 letters to see results.</p>
    </div>
    <div id="results" class="search-results"></div>
  </div>
</main>

<script type="application/json" id="search-data">{{SEARCH_INDEX}}</script>
<script>
(function () {
  var data = JSON.parse(document.getElementById('search-data').textContent);
  var input = document.getElementById('q');
  var results = document.getElementById('results');
  var status = document.getElementById('search-status');
  // Match on plain text: the index holds HTML entities (&rsquo; &amp;) and curly quotes,
  // so normalize both the data and the query before comparing.
  function norm(s) {
    return s.toLowerCase()
      .replace(/&rsquo;|&lsquo;|’|‘/g, "'")
      .replace(/&amp;/g, '&')
      .replace(/&mdash;|&ndash;|—|–/g, ' ')
      .replace(/&[a-z]+;|&#[0-9]+;/g, ' ');
  }
  for (var k = 0; k < data.length; k++) {
    data[k].nt = norm(data[k].t);
    data[k].nh = data[k].nt + ' ' + norm(data[k].d);
  }
  input.addEventListener('input', function () {
    var words = norm(input.value).split(/[ ]+/).filter(function (w) { return w.length >= 2; });
    if (words.length === 0) {
      results.innerHTML = '';
      status.textContent = 'Type at least 2 letters to see results.';
      status.hidden = false;
      return;
    }
    // Every word must appear, in any order; title matches are listed first.
    var titleHits = [], descHits = [];
    for (var i = 0; i < data.length; i++) {
      var item = data[i], inTitle = true, inAll = true;
      for (var w = 0; w < words.length; w++) {
        if (item.nt.indexOf(words[w]) === -1) { inTitle = false; }
        if (item.nh.indexOf(words[w]) === -1) { inAll = false; break; }
      }
      if (inTitle) { titleHits.push(item); }
      else if (inAll) { descHits.push(item); }
    }
    var hits = titleHits.concat(descHits);
    if (hits.length === 0) {
      results.innerHTML = '';
      status.textContent = 'No matches. Try fewer or different words.';
      status.hidden = false;
      return;
    }
    status.hidden = true;
    var html = '';
    for (var j = 0; j < hits.length; j++) {
      html += '<a class="search-result" href="' + hits[j].u + '">'
        + '<span class="search-result-title">' + hits[j].t + '</span>'
        + '<span class="search-result-desc">' + hits[j].d + '</span>'
        + '</a>';
    }
    results.innerHTML = html;
  });
})();
</script>

<footer></footer>
"""


# ---------------------------------------------------------------------------
# RSS feeds and the Follow page (added 28 December 2026).
#
# /feeds/all.xml lists every article; /feeds/<category>.xml lists one topic,
# taken from the same homepage topic-grid that drives the hub pages, so a feed
# can never disagree with its hub. Items are newest first, by the same date
# the JSON-LD reports as datePublished. lastBuildDate is the newest item's
# date, not the build time, so an unchanged site builds unchanged feeds.
# /follow explains feeds in plain words for readers who have never used one.
# ---------------------------------------------------------------------------
FEED_UPDATED = '2026-12-28'  # the day the Follow page's wording last changed
FEED_ALL_NAME = 'The Second Half Guide: all new articles'


def feed_path(key):
    return f'/feeds/{key}.xml'


def feed_title(cat):
    if cat is None:
        return FEED_ALL_NAME
    return 'The Second Half Guide: ' + html_mod.unescape(cat['name'])


def feed_link_tag(key, title):
    return (f'<link rel="alternate" type="application/rss+xml" '
            f'title="{html_mod.escape(title)}" href="{ORIGIN}{feed_path(key)}">\n')


# Reader apps, checked on their own sites on 28 December 2026.
FEED_READERS = (
    ('Feedly', 'https://feedly.com/news-reader',
     'Has a free plan. Works in a web browser, and has iPhone and Android apps.'),
    ('NetNewsWire', 'https://netnewswire.com/',
     'Free, for Mac, iPhone and iPad.'),
)

FOLLOW_PAGE_CSS = """
.follow-hero { padding: 52px 0 8px; }
.follow-hero h1 { font-family: 'Public Sans', system-ui, sans-serif; font-weight: 700; font-size: clamp(34px, 5vw, 50px); line-height: 1.06; margin: 0 0 14px; text-wrap: balance; }
.follow-hero .dek { font-size: 19px; line-height: 1.6; color: var(--ink-soft); margin: 0 0 8px; max-width: 58ch; }
.follow-sec { padding: 22px 0 6px; }
.follow-sec h2 { font-family: 'Public Sans', system-ui, sans-serif; font-weight: 700; font-size: 26px; margin: 0 0 12px; }
.follow-sec p, .follow-sec li { font-size: 18px; line-height: 1.65; color: var(--ink); }
.follow-sec p { margin: 0 0 12px; }
.follow-sec ol, .follow-sec ul.follow-apps { margin: 0 0 12px; padding-left: 1.4em; }
.follow-sec li { margin: 0 0 8px; }
.follow-sec a { color: var(--pine-strong); text-decoration: underline; text-underline-offset: 3px; }
.follow-note { font-size: 16px !important; color: var(--ink-soft) !important; }
.follow-list { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 12px; }
.follow-item { background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); padding: 18px 20px; box-shadow: var(--shadow); scroll-margin-top: 140px; }
.follow-item:target { border-color: var(--pine-strong); box-shadow: 0 0 0 3px #F2B24D; }
.follow-item h3 { font-family: 'Public Sans', system-ui, sans-serif; font-size: 20px; margin: 0 0 4px; }
.follow-item p { font-size: 16px; color: var(--ink-soft); margin: 0 0 12px; }
.follow-box { display: flex; gap: 8px; flex-wrap: wrap; margin: 0 0 10px; }
.follow-box input { font: inherit; font-size: 16px; flex: 1 1 260px; min-width: 0; min-height: 48px; padding: 10px 12px; border: 2px solid var(--line); border-radius: 10px; background: #fff; color: var(--ink); }
.follow-box input:focus-visible, .follow-box button:focus-visible { outline: 3px solid var(--focus); outline-offset: 1px; }
.follow-box button { font: inherit; font-size: 16px; font-weight: 700; min-height: 48px; padding: 10px 18px; border-radius: 10px; border: 2px solid var(--pine-strong); background: var(--pine-strong); color: #FBFAF4; cursor: pointer; }
.follow-open { font-size: 15px; }
.follow-end { padding-bottom: 60px; }
"""

FOLLOW_COPY_JS = """
(function () {
  var boxes = document.querySelectorAll('.follow-box');
  for (var i = 0; i < boxes.length; i++) {
    (function (box) {
      var input = box.querySelector('input');
      var btn = box.querySelector('button');
      input.addEventListener('focus', function () { input.select(); });
      if (!btn || !navigator.clipboard) { return; }
      btn.hidden = false;
      btn.addEventListener('click', function () {
        navigator.clipboard.writeText(input.value).then(function () {
          btn.textContent = 'Copied';
        }, function () {
          input.focus();
          btn.textContent = 'Select and copy';
        });
        setTimeout(function () { btn.textContent = 'Copy'; }, 2500);
      });
    })(boxes[i]);
  }
})();
"""


def follow_page(categories):
    entries = [('all', 'The whole site', 'Every new article, from all seven topics.')]
    entries += [(c['slug'], c['name'], c['blurb']) for c in categories]
    items = '\n'.join(
        f'        <li class="follow-item" id="follow-{key}">\n'
        f'          <h3>{name}</h3>\n'
        f'          <p>{blurb}</p>\n'
        f'          <div class="follow-box">\n'
        f'            <input type="text" readonly value="{ORIGIN}{feed_path(key)}" aria-label="Feed address for {name}">\n'
        f'            <button type="button" hidden>Copy</button>\n'
        f'          </div>\n'
        f'          <a class="follow-open" href="{feed_path(key)}">Open the {"whole-site" if key == "all" else name} feed</a>\n'
        f'        </li>'
        for key, name, blurb in entries)
    apps = '\n'.join(
        f'        <li><a href="{url}" rel="noopener">{name}</a>: {note}</li>'
        for name, url, note in FEED_READERS)
    return f"""<title>Follow New Articles by Feed &mdash; The Second Half Guide</title>
<style>{FOLLOW_PAGE_CSS}</style>

<header class="topbar"></header>

<main>
  <div class="wrap">
    <div class="follow-hero">
      <h1>Follow new articles</h1>
      <p class="dek">Follow the whole site, or only the topics you care about, and each new article
      shows up in a free reader app on your phone or computer as soon as it is published. There is
      nothing to sign up for with us, and no email address is needed.</p>
    </div>

    <section class="follow-sec">
      <h2>How following works</h2>
      <p>Each topic on this site has a feed: a public list of its newest articles, in a standard
      format called RSS. There is one for the whole site as well. A feed reader app checks the feeds
      you follow and shows each new article when it goes up, a little like an inbox that only holds
      the sites you chose. Some reader apps can also send a phone notification for new articles; look
      for a notification setting on the feed.</p>
      <p>We keep no list of who follows. To stop, remove the feed in your app.</p>
    </section>

    <section class="follow-sec">
      <h2>Pick what to follow</h2>
      <ul class="follow-list">
{items}
      </ul>
      <p class="follow-note">Opening a feed in a web browser shows a page of code. That is normal: the
      feed is written for a reader app, which turns it into a list of articles.</p>
    </section>

    <section class="follow-sec">
      <h2>On a phone</h2>
      <ol>
        <li>Install a free feed reader app. Two are listed below.</li>
        <li>Come back to this page and tap <b>Copy</b> next to the whole site or a topic.</li>
        <li>In the app, tap its button for adding a feed, often a <b>+</b> or <b>Add</b>. Paste the address and save.</li>
        <li>New articles now appear in the app as they are published. For a notification as well, turn it on in the app&rsquo;s settings for that feed.</li>
      </ol>
    </section>

    <section class="follow-sec">
      <h2>On a computer</h2>
      <ol>
        <li>Open a feed reader in your web browser, such as Feedly, or install one.</li>
        <li>Copy an address from this page.</li>
        <li>In the reader, choose to add or follow a feed, paste the address and save.</li>
      </ol>
      <p>Many readers can also find the feeds on their own: paste <b>thesecondhalfguide.com</b>, or a
      topic page&rsquo;s address such as <b>thesecondhalfguide.com/medicare</b>.</p>
    </section>

    <section class="follow-sec">
      <h2>Free feed readers</h2>
      <ul class="follow-apps">
{apps}
      </ul>
      <p class="follow-note">Checked 28 December 2026. These apps are made by other companies, which
      have their own privacy policies. Any app that reads RSS feeds will work.</p>
    </section>

    <section class="follow-sec follow-end">
      <h2>Prefer email?</h2>
      <p><a href="/#letters">Wednesday Letters</a> is one email on Wednesday mornings with the few
      things that changed that week. It is free, and you can unsubscribe in one click.</p>
    </section>
  </div>
</main>

<script>{FOLLOW_COPY_JS}</script>

<footer></footer>
"""


def _xml(text):
    """Plain text for XML: resolve the site's HTML entities, then escape."""
    t = html_mod.unescape(re.sub(r'<[^>]+>', '', text or ''))
    return html_mod.escape(re.sub(r'\s+', ' ', t).strip(), quote=True)


def _rfc822(day):
    import datetime
    d = datetime.date.fromisoformat(day)
    return datetime.datetime(d.year, d.month, d.day, 12, 0).strftime(
        '%a, %d %b %Y 12:00:00 +0000')


def write_feeds(categories, rendered, meta, published, breadcrumbs):
    def pub_date(path):
        body = rendered[path][3]
        modified = checked_date(body, published.get(path))
        first = published.get(path)
        if first and modified:
            return min(first, modified)
        return first or modified or ''

    articles = sorted(p for p in rendered if layout_class(p) == 'article')
    dates = {p: pub_date(p) for p in articles}

    def channel(key, cat, paths):
        paths = [p for p in dict.fromkeys(paths) if p in dates]
        paths.sort(key=lambda p: (dates[p], html_mod.unescape(meta[p][0])), reverse=True)
        built = max([dates[p] for p in paths if dates[p]] + [FEED_UPDATED])
        link = f'{ORIGIN}/{cat["slug"]}' if cat else f'{ORIGIN}/'
        desc = (f'New articles from The Second Half Guide on {html_mod.unescape(cat["name"])}, newest first.'
                if cat else 'Every new article from The Second Half Guide, newest first. '
                            'Plain facts for people roughly 55 to 70, checked and dated.')
        items = []
        for p in paths:
            url = ORIGIN + p
            item = [f'<item>', f'<title>{_xml(meta[p][0])}</title>', f'<link>{url}</link>',
                    f'<guid isPermaLink="true">{url}</guid>']
            if dates[p]:
                item.append(f'<pubDate>{_rfc822(dates[p])}</pubDate>')
            item.append(f'<description>{_xml(meta[p][1])}</description>')
            if p in breadcrumbs:
                item.append(f'<category>{_xml(breadcrumbs[p][0])}</category>')
            item.append('</item>')
            items.append('\n'.join(item))
        return ('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n<channel>\n'
                f'<title>{_xml(feed_title(cat))}</title>\n'
                f'<link>{link}</link>\n'
                f'<description>{_xml(desc)}</description>\n'
                '<language>en-us</language>\n'
                f'<lastBuildDate>{_rfc822(built)}</lastBuildDate>\n'
                f'<atom:link href="{ORIGIN}{feed_path(key)}" rel="self" type="application/rss+xml"/>\n'
                + '\n'.join(items) + '\n</channel>\n</rss>\n')

    os.makedirs(f'{SITE}/feeds', exist_ok=True)
    open(f'{SITE}/feeds/all.xml', 'w').write(channel('all', None, articles))
    for cat in categories:
        paths = [h for h, _ in cat['articles']]
        open(f'{SITE}/feeds/{cat["slug"]}.xml', 'w').write(channel(cat['slug'], cat, paths))


NEW_FONT_FACES = """
@font-face{font-family:'Atkinson Hyperlegible';font-style:normal;font-weight:400;font-display:swap;src:url(/fonts/atkinson-400.woff2) format('woff2')}
@font-face{font-family:'Atkinson Hyperlegible';font-style:normal;font-weight:700;font-display:swap;src:url(/fonts/atkinson-700.woff2) format('woff2')}
@font-face{font-family:'Atkinson Hyperlegible';font-style:italic;font-weight:400;font-display:swap;src:url(/fonts/atkinson-400i.woff2) format('woff2')}
@font-face{font-family:'Public Sans';font-style:normal;font-weight:600 700;font-display:swap;src:url(/fonts/fraunces-700.woff2) format('woff2')}
@font-face{font-family:'Public Sans';font-style:italic;font-weight:500;font-display:swap;src:url(/fonts/fraunces-500i.woff2) format('woff2')}
"""


def main():
    if os.path.exists(SITE):
        shutil.rmtree(SITE)
    os.makedirs(f'{SITE}/fonts')

    for src, dest in FONT_FILES.items():
        with open(f'{SITE}/fonts/{dest}', 'wb') as f:
            f.write(base64.b64decode(open(src).read().strip()))

    pages = collect_pages()
    published = git_dates()

    # article slug -> path, so cross-links resolve locally
    routes = dict(ROUTES)
    if os.path.exists('article_urls.json'):
        for slug, url in json.load(open('article_urls.json')).items():
            uuid = url.rstrip('/').split('/')[-1]
            routes[uuid] = '/' + slug
    for uuid in ('9aa6d645-f0f3-4db2-8c71-535ebb5fb551', 'b36f1473-2201-4354-ad3d-9f12fc5e11e6',
                 '1f79fa4b-7886-4d6d-b812-2e2142c030e6', 'f18cc53c-1c7b-473a-bafc-bac54df82623',
                 '8463d7bb-bd49-4b97-a8f4-1319bf03ff35'):
        pass  # covered by article_urls.json below if present

    # Category hub pages and the search index are both derived from the
    # homepage's own topic-grid, so they cannot drift from what the
    # homepage already links to. Generated here, before the main loop, so
    # they flow through the same header/footer/CSS/CSP pipeline as every
    # other page rather than needing special-cased handling.
    categories = extract_categories(pages['/'], routes)
    breadcrumbs = {}
    for cat in categories:
        pages['/' + cat['slug']] = hub_page(cat)
        for href, _ in cat['articles']:
            breadcrumbs.setdefault(href, (cat['name'], cat['slug']))
    pages['/search'] = search_page()
    pages['/follow'] = follow_page(categories)

    css_blocks, seen = [], set()
    global_rules, seen_scoped = [], set()
    meta = {}
    script_hashes = set()
    rendered = {}

    for path, html in sorted(pages.items()):
        title_m = re.search(r'<title>(.*?)</title>', html, re.S)
        title = title_m.group(1).strip() if title_m else 'The Second Half Guide'
        if path != '/':
            title = re.sub(r'\s*(?:&mdash;|\u2014|\|)\s*The Second Half Guide\s*$', '', title)
        title = TITLE_OVERRIDES.get(path, title)

        style_m = re.search(r'<style>(.*?)</style>', html, re.S)
        css = style_m.group(1) if style_m else ''
        css = FONT_FACE_RE.sub('', css)
        cls = layout_class(path)
        scoped, page_globals = scope_css(css, cls)
        for g in page_globals:
            if g not in seen:
                seen.add(g); global_rules.append(g)
        if (cls, scoped) not in seen_scoped:
            seen_scoped.add((cls, scoped))
            css_blocks.append(scoped)

        body = html[style_m.end():] if style_m else html
        body = re.sub(r'^\s*', '', body)

        # rewrite artifact links to local routes
        def swap(m):
            return routes.get(m.group(1), '/')
        body = re.sub(r'https://claude\.ai/code/artifact/([a-f0-9-]{36})', swap, body)

        if cls == 'article' and path in breadcrumbs:
            cat_name, cat_slug = breadcrumbs[path]
            crumb = f'<a class="topic-crumb" href="/{cat_slug}">&larr; {cat_name}</a>\n      '
            body = re.sub(r'<span class="eyebrow">', crumb + '<span class="eyebrow">', body, count=1)
            if cat_slug in CATEGORY_DISCLAIMERS:
                # Only the lead sentence is bolded in the original; keep that
                # convention instead of bolding the whole category paragraph.
                lead, _, rest = CATEGORY_DISCLAIMERS[cat_slug].partition('. ')
                replacement = f'<p><strong>{lead}.</strong> {rest}</p>'
                # A handful of pages predate the standard article template
                # (build_articles.py's DISCLAIMER paragraph) and have no
                # matching text to swap -- leave those alone rather than
                # failing the build over a page this pass doesn't touch.
                body, n_disc = DISCLAIMER_P_RE.subn(replacement, body, count=1)
                assert n_disc <= 1, f'{path}: found {n_disc} disclaimer paragraphs, expected 0 or 1'

        body, n_foot = FOOTER_RE.subn(footer_block(cls), body)
        assert n_foot == 1, f'{path}: expected one footer, found {n_foot}'

        body, n_head = HEADER_RE.subn(header_block(cls), body)
        assert n_head == 1, f'{path}: expected one header, found {n_head}'
        if cls == 'article':
            body = add_toc(body)
        # Target for the skip link. The homepage already names its <main> id="top".
        if cls != 'hub':
            body = body.replace('<main>', '<main id="main-content">', 1)

        # The letter is the point of the site's email, so it goes at the end of
        # anything worth reading. Not on the reference pages, where a signup
        # would interrupt someone mid-task looking up a phone number.
        if cls in ('hub', 'article'):
            block = subscribe_block(wide=(cls != 'hub'))
            if block:
                body = body.replace('<footer>', block + '\n<footer>', 1)

        # Allow-list each inline script by hash instead of relaxing script-src.
        for s in re.findall(r'<script(?![^>]*\ssrc=)[^>]*>(.*?)</script>', body, re.S):
            digest = base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()
            script_hashes.add(f"'sha256-{digest}'")

        desc = DESCRIPTIONS.get(path)
        if not desc:
            d = re.search(r'<p class="dek">(.*?)</p>', body, re.S)
            desc = re.sub(r'<[^>]+>', '', d.group(1)).strip() if d else DESCRIPTIONS['/']
        desc = re.sub(r'\s+', ' ', desc)[:300]
        canonical = ORIGIN + path  # '/' keeps its slash, matching the sitemap

        h1m = re.search(r'<h1[^>]*>(.*?)</h1>', body, re.S)
        headline = re.sub(r'\s+', ' ', h1m.group(1)).strip() if h1m else title
        meta[path] = (headline, desc)

        rendered[path] = (title, desc, canonical, body)

    # The article-layout pages came from templates with three different
    # measures (680/740/760). Settle on one so every article reads the same
    # and the fact tables have room.
    NORMALIZE = '\nbody.article .wrap { max-width: 760px; }\n'
    if '/' in rendered:
        title, desc, canonical, body = rendered['/']
        n_articles = sum(1 for p_ in rendered if layout_class(p_) == 'article')
        body = body.replace('{{ARTICLE_COUNT}}', spell(n_articles))
        marker = '  <section class="topics" id="topics">'
        if marker in body:
            body = body.replace(marker, latest_section(meta) + '\n' + marker, 1)
            rendered['/'] = (title, desc, canonical, body)

    # Related reading: a short list of neighbors on every article, so each page
    # is reachable from more than its hub and the one "next up" link. Needs
    # every page's headline, hence a second pass.
    article_paths = {p_ for p_ in rendered if layout_class(p_) == 'article'}
    by_category = {}
    for cat in categories:
        by_category[cat['slug']] = [h for h, _ in reversed(cat['articles'])]
    for path in sorted(article_paths):
        title, desc, canonical, body = rendered[path]
        cat_slug = breadcrumbs[path][1] if path in breadcrumbs else None
        picks = related_for(path, article_paths, by_category.get(cat_slug, []))
        nxt = re.search(r'class="next-up".*?href="([^"]+)"', body, re.S)
        if nxt:
            picks = [p_ for p_ in picks if p_ != nxt.group(1)]
        picks = picks[:4]
        assert len(picks) >= 3, f'{path}: only {len(picks)} related links'
        items = '\n'.join(
            f'        <li><a href="{p_}">{meta[p_][0]}</a>'
            f'<p>{html_mod.escape(html_mod.unescape(meta[p_][1]), quote=False)}</p></li>' for p_ in picks)
        block = (f'    <nav class="related" aria-label="Related reading">\n'
                 f'      <h2>Related reading</h2>\n      <ul>\n{items}\n      </ul>\n    </nav>\n\n')
        for anchor_ in ('    <div class="next-up">', '    <div class="author">', '    <div class="sources">'):
            if anchor_ in body:
                body = body.replace(anchor_, block + anchor_, 1)
                break
        else:
            raise AssertionError(f'{path}: no place to put related reading')
        rendered[path] = (title, desc, canonical, body)

    # The search index needs every page's title and description, which are
    # not all known until the loop above has finished -- same reason
    # {{ARTICLE_COUNT}} above is filled in as a second pass rather than
    # inline.
    if '/search' in rendered:
        index = [
            {'t': meta[p_][0], 'd': meta[p_][1], 'u': p_}
            for p_ in sorted(rendered)
            if layout_class(p_) in ('article', 'topic') and p_ != '/search'
        ]
        # The planner and its launch article are installed by publish.py rather than rendered
        # above, so they would otherwise be missing from search.
        index += [
            {'t': 'Retirement Calculator: Social Security at 62, 65 or 67',
             'd': 'Compare claiming Social Security at 62, 65 and 67 and see the effect on retirement savings, spending gaps, work income, Medicare timing and household strategy.',
             'u': '/retirement-strategy-model'},
            {'t': 'Why We Built The Second Half Retirement Planner',
             'd': 'Most retirement calculators stop at the Social Security check. This one follows the decision into savings, spending, work, couples and Medicare timing.',
             'u': '/retirement-planner-launch'},
        ]
        index_json = json.dumps(index, separators=(',', ':')).replace('</', '<\\/')
        title, desc, canonical, body = rendered['/search']
        body = body.replace('{{SEARCH_INDEX}}', index_json)
        rendered['/search'] = (title, desc, canonical, body)

    if not ADS_LIVE:
        pool = [p for p in PROMO_POOL if p in rendered]
        for i, path in enumerate(sorted(rendered)):
            title, desc, canonical, body = rendered[path]
            picks = [p for p in pool if p != path]
            if not picks:
                continue
            n = [0]

            def swap(m, path=path, picks=picks, n=n):
                target = picks[(i + n[0]) % len(picks)]
                n[0] += 1
                headline, blurb = meta[target]
                slot = m.group(1)
                container = ('wrap-wide' if 'wrap-wide' in slot
                             else 'wrap' if 'wrap' in slot else '')
                return house_promo(target, headline, blurb, container)

            rendered[path] = (title, desc, canonical, AD_SLOT_RE.sub(swap, body))

    styles = (NEW_FONT_FACES + '\n'.join(global_rules) + '\n'
              + '\n'.join(css_blocks) + NORMALIZE + LATEST_CSS + RELATED_CSS + SUBSCRIBE_CSS + HEADER_CSS + REDESIGN_CSS
              + (HOUSE_CSS if not ADS_LIVE else ''))
    # The stylesheet used to be served as a plain /styles.css. Because the
    # name never changed, a reader whose browser had cached an older copy kept
    # it -- and new markup (the house promos) rendered against old CSS as bare
    # underlined links. Hashing the content into the filename makes a changed
    # stylesheet a different URL, so a stale copy can never be reused.
    css_name = 'styles.%s.css' % hashlib.sha256(
        styles.encode()).hexdigest()[:10]
    open(f'{SITE}/{css_name}', 'w').write(styles)
    # Anyone whose browser cached a page from before the hash existed will
    # still request /styles.css. Serving it keeps those readers styled
    # instead of handing them a 404 and an unstyled page.
    open(f'{SITE}/styles.css', 'w').write(styles)
    open(f'{SITE}/favicon.svg', 'w').write(FAVICON)
    if os.path.exists('ogcard/og.png'):
        shutil.copy('ogcard/og.png', f'{SITE}/og.png')
    if os.path.isdir('images'):
        shutil.copytree('images', f'{SITE}/images')
    # Per-article share cards (rendered by og_cards.py, committed in ogcards/).
    og_cards = set()
    if os.path.isdir('ogcards'):
        os.makedirs(f'{SITE}/og', exist_ok=True)
        for f_ in os.listdir('ogcards'):
            if f_.endswith('.png'):
                shutil.copy(f'ogcards/{f_}', f'{SITE}/og/{f_}')
                og_cards.add(f_[:-4])

    # Identical on every page, so hashed and built once rather than inside
    # the per-page loop below. The loader script (src=...) doesn't need a
    # hash -- only inline script bodies do -- but this inline gtag() config
    # block does, the same as any other inline script on the site.
    ga4_script = ''
    if GA4_ANALYTICS:
        ga4_inline = ("window.dataLayer = window.dataLayer || [];\n"
                      "  function gtag(){dataLayer.push(arguments);}\n"
                      "  gtag('js', new Date());\n"
                      f"  gtag('config', '{GA4_MEASUREMENT_ID}');")
        script_hashes.add("'sha256-%s'" % base64.b64encode(
            hashlib.sha256(ga4_inline.encode()).digest()).decode())
        # Newsletter sign-ups post to Kit and leave the site, so the event is sent
        # with the beacon transport. External file: no inline hash needed.
        open(f'{SITE}/signup-track.js', 'w').write(
            "document.addEventListener('submit', function (e) {\n"
            "  var f = e.target;\n"
            "  if (f && f.classList && f.classList.contains('signup-form') && typeof gtag === 'function') {\n"
            "    gtag('event', 'generate_lead', {form: 'newsletter', transport_type: 'beacon'});\n"
            "  }\n"
            "}, true);\n")
        ga4_script = (
            f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA4_MEASUREMENT_ID}"></script>\n'
            f'<script>{ga4_inline}</script>\n'
            '<script defer src="/signup-track.js"></script>\n')

    for path, (title, desc, canonical, body) in rendered.items():
        card_ = f'{ORIGIN}{path}'.replace(ORIGIN + '/', ORIGIN + '/og/') + '.png'
        ld = json_ld(path, title, desc, canonical, meta[path][0], body,
                     published.get(path),
                     image=card_ if path.lstrip('/') in og_cards else None)
        # A ld+json data block is not executed, so script-src does not gate it,
        # but hashing it costs nothing and survives a stricter policy later.
        script_hashes.add("'sha256-%s'" % base64.b64encode(
            hashlib.sha256(ld.encode()).digest()).decode())

        # BreadcrumbList, scoped to pages with a real place in the category
        # structure -- articles (via the same map that drives the visible
        # "<- Category" link) and the category hub pages themselves. Docs,
        # the homepage and search aren't part of that hierarchy, so they
        # don't get an invented trail.
        crumb_ld = None
        if path in breadcrumbs:
            crumb_ld = breadcrumb_ld(path, meta[path][0], breadcrumbs[path])
        elif path.lstrip('/') in CATEGORY_SLUGS:
            crumb_ld = breadcrumb_ld(path, meta[path][0])
        breadcrumb_script = ''
        if crumb_ld:
            script_hashes.add("'sha256-%s'" % base64.b64encode(
                hashlib.sha256(crumb_ld.encode()).digest()).decode())
            breadcrumb_script = f'<script type="application/ld+json">{crumb_ld}</script>\n'

        slug_ = path.lstrip('/')
        if layout_class(path) == 'article' and slug_ in og_cards:
            og_img = f'{ORIGIN}/og/{slug_}.png'
            og_alt = title + ' \u2014 The Second Half Guide'
        else:
            og_img = f'{ORIGIN}/og.png'
            og_alt = 'The Second Half Guide \u2014 what nobody tells you about the 10 years surrounding retirement.'

        # Feed autodiscovery: every page offers the whole-site feed; a topic
        # page and its articles also offer that topic's feed; the homepage and
        # the Follow page list all of them.
        if path in ('/', '/follow'):
            feed_links = feed_link_tag('all', FEED_ALL_NAME) + ''.join(
                feed_link_tag(c['slug'], feed_title(c)) for c in categories)
        else:
            feed_links = feed_link_tag('all', FEED_ALL_NAME)
            own = path.lstrip('/') if path.lstrip('/') in CATEGORY_SLUGS else (
                breadcrumbs[path][1] if path in breadcrumbs else None)
            if own:
                cat_ = next(c for c in categories if c['slug'] == own)
                feed_links = feed_link_tag(own, feed_title(cat_)) + feed_links

        head = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="{'article' if layout_class(path) == 'article' else 'website'}">
<meta property="og:site_name" content="The Second Half Guide">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{og_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{og_img}">
<meta name="author" content="Edward Silva">
<meta name="robots" content="{ROBOTS[path in NOINDEX]}">
<meta name="p:domain_verify" content="cf9e7cc57922a3cff500c309a64354e5">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/atkinson-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/{css_name}">
<script type="application/ld+json">{ld}</script>
{breadcrumb_script}{feed_links}</head>
<body class=\"{layout_class(path)}\">
"""
        analytics = (('<script defer src="/_vercel/insights/script.js"></script>\n'
                      if VERCEL_ANALYTICS else '') + ga4_script)
        out = head + body.rstrip() + '\n' + analytics + '</body>\n</html>\n'
        fn = 'index.html' if path == '/' else f'{path.lstrip("/")}.html'
        dest = os.path.join(SITE, fn)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, 'w').write(out)

    # Every article must be reachable from a homepage category list. Two
    # pieces once rotated off "Just published" without ever being added to a
    # category, which left them linked from nowhere on the homepage at all.
    # The lists are hand-maintained in the template, so this is the only thing
    # that notices.
    if '/' in rendered:
        home = rendered['/'][3]
        topics = re.search(r'<section class="topics".*?</section>', home, re.S)
        listed = set(re.findall(r'href="(/[a-z0-9-]+)"', topics.group(0))) if topics else set()
        arts = {p_ for p_ in rendered if layout_class(p_) == 'article'}
        orphans = sorted(arts - listed)
        if orphans:
            raise SystemExit(
                'These articles are in no homepage category list, so a reader '
                'browsing the site cannot find them:\n  '
                + '\n  '.join(orphans)
                + '\nAdd each to a category in second-half-guide.template.html.')

    write_feeds(categories, rendered, meta, published, breadcrumbs)

    # sitemap
    lastmod = {p: checked_date(rendered[p][3], published.get(p)) for p in rendered}
    for cat in categories:
        dates = [lastmod[h] for h, _ in cat['articles'] if lastmod.get(h)]
        if dates and '/' + cat['slug'] in lastmod:
            lastmod['/' + cat['slug']] = max(dates)
    all_dates = [d for p_, d in lastmod.items() if d and layout_class(p_) == 'article']
    if all_dates and '/' in lastmod:
        lastmod['/'] = max(all_dates)
    urls = ''.join(
        # The homepage entry used to be a bare https://host with no path at
        # all. Google tolerates it; the sitemap protocol and stricter
        # validators want a complete URL, so the root keeps its slash.
        f'  <url><loc>{ORIGIN}{p}</loc>'
        + (f'<lastmod>{lastmod[p]}</lastmod>' if lastmod.get(p) else '')
        + f'<changefreq>{"weekly" if p == "/" else "monthly"}</changefreq>'
        f'<priority>{"1.0" if p == "/" else "0.8"}</priority></url>\n'
        for p in sorted(rendered) if p not in NOINDEX)
    open(f'{SITE}/sitemap.xml', 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')

    # The wildcard already permits these, but naming them states the intent
    # rather than leaving it to a default: this site wants to be read, quoted
    # and cited by assistants. Being cited as the source of a Medicare figure
    # is worth more to a small publisher than the pageview it might displace.
    AI_AGENTS = [
        'GPTBot', 'OAI-SearchBot', 'ChatGPT-User',           # OpenAI
        'ClaudeBot', 'Claude-Web', 'anthropic-ai',           # Anthropic
        'PerplexityBot', 'Perplexity-User',                  # Perplexity
        'Google-Extended',                                   # Gemini grounding
        'Applebot-Extended', 'Bingbot', 'CCBot', 'Meta-ExternalAgent',
    ]
    robots = ['User-agent: *', 'Allow: /', '',
              '# Assistants and their crawlers are welcome. Every figure here',
              '# is sourced at the foot of the article it appears in.']
    for agent in AI_AGENTS:
        robots += [f'User-agent: {agent}', 'Allow: /', '']
    robots += [f'Sitemap: {ORIGIN}/sitemap.xml', '']
    open(f'{SITE}/robots.txt', 'w').write('\n'.join(robots))

    # IndexNow key file. Bing (and through it DuckDuckGo, Yahoo and ChatGPT
    # search) checks this file before accepting the URL list that
    # .github/workflows/indexnow.yml sends after each push to main. The key is
    # public by design; it only proves the site owns the submissions.
    open(f'{SITE}/{INDEXNOW_KEY}.txt', 'w').write(INDEXNOW_KEY)

    # llms.txt: an emerging convention pointing a model at the parts of a site
    # worth reading, in the order worth reading them. Cheap, and this site is
    # exactly the shape it was proposed for -- factual reference, plain prose.
    llms = [f'# The Second Half Guide', '',
            '> Smart, practical information for people roughly 55-70 navigating the '
            'financial and lifestyle transition into retirement. Every dollar amount, '
            'age threshold and deadline is checked against the agency that publishes '
            'it, and the sources are listed at the foot of each article.', '',
            'Published by Edward Silva. Not financial, legal, medical or tax advice; '
            'this is a publisher, not an advisor. Figures are stated for the year '
            'named on the page and change annually. Every page is listed in '
            f'{ORIGIN}/sitemap.xml.', '']
    def llms_line(p_):
        # llms.txt is plain markdown, so the HTML entities the site stores
        # have to be resolved and the summary cut at a word boundary rather
        # than mid-word at a fixed offset.
        head_ = html_mod.unescape(meta[p_][0])
        sum_ = html_mod.unescape(meta[p_][1])
        if len(sum_) > 160:
            sum_ = sum_[:160].rsplit(' ', 1)[0] + '\u2026'
        return f'- [{head_}]({ORIGIN}{p_}): {sum_}'

    # Same grouping as the homepage topic grid (the one hand-maintained list),
    # newest first, so this file cannot fall behind the site.
    for cat in categories:
        paths = [h for h, _ in reversed(cat['articles']) if h in meta]
        llms.append(f"## {html_mod.unescape(cat['name'])}")
        llms += [llms_line(p_) for p_ in paths]
        llms.append('')
    llms.append('## Reference')
    llms += [llms_line(p_) for p_ in ('/approaching-60', '/numbers', '/about') if p_ in meta]
    llms.append('')
    open(f'{SITE}/llms.txt', 'w').write('\n'.join(llms))

    # Strict CSP: the site ships no scripts and no third-party assets today.
    # AdSense will require loosening script-src/frame-src — do that deliberately.
    # Analytics providers are the deliberate exceptions, each added narrowly
    # on exactly the fronts it needs rather than a general relaxation:
    #   - script-src gets exact hosts/paths, never a blanket 'self' (which
    #     would let ANY same-origin script path execute, defeating the hash
    #     allowlist for everything else on the site).
    #   - connect-src (unset elsewhere, which falls back to default-src
    #     'self') names exactly the hosts each provider's beacon posts to.
    #     Confirmed per-provider against that provider's own CSP guidance,
    #     not assumed -- a script that loads but can't reach its collection
    #     endpoint fails silently: the tag runs, nothing gets reported, and
    #     nothing in the browser looks broken enough to notice.
    script_src_extras = []
    connect_src_extras = []
    img_src_extras = []
    if VERCEL_ANALYTICS:
        script_src_extras.append(f"{ORIGIN}/_vercel/insights/script.js")
        connect_src_extras.append('https://vitals.vercel-insights.com')
    if GA4_ANALYTICS:
        # gtag.js itself loads from googletagmanager.com; the actual hit
        # (pageview, event) posts to google-analytics.com, region-qualified
        # subdomains included (region1.google-analytics.com and similar,
        # depending on where the request lands) -- hence the wildcard rather
        # than the bare host alone.
        script_src_extras.append('https://www.googletagmanager.com')
        connect_src_extras.append('https://www.google-analytics.com')
        connect_src_extras.append('https://*.google-analytics.com')
        # Hosts Google's own CSP guidance lists for GA4 / Tag Manager hits.
        connect_src_extras.append('https://*.analytics.google.com')
        connect_src_extras.append('https://*.googletagmanager.com')
        img_src_extras.extend(['https://*.google-analytics.com', 'https://*.googletagmanager.com'])
    script_src_extra = ' '.join(script_src_extras)
    connect_src = (f" connect-src 'self' {' '.join(connect_src_extras)};"
                   if connect_src_extras else '')
    csp = (f"default-src 'self'; "
           f"img-src 'self' data:{' ' + ' '.join(img_src_extras) if img_src_extras else ''}; "
           "style-src 'self'; "
           "font-src 'self'; "
           f"script-src {' '.join(sorted(script_hashes)) or chr(39)+'none'+chr(39)}"
           f"{' ' + script_src_extra if script_src_extra else ''};"
           f"{connect_src} "
           "object-src 'none'; "
           "frame-ancestors 'none'; "
           "base-uri 'self'; "
           # The signup posts to Kit, so the policy has to name it. Kept to
           # the one host rather than relaxed, so a form injected anywhere on
           # the site still cannot exfiltrate to an attacker's endpoint.
           "form-action 'self'"
           + (' https://app.convertkit.com https://app.kit.com' if KIT_FORM_ID else ''))
    vercel = {
        "$schema": "https://openapi.vercel.sh/vercel.json",
        "cleanUrls": True,
        "trailingSlash": False,
        "headers": [
            {"source": "/(.*)", "headers": [
                {"key": "Strict-Transport-Security",
                 "value": "max-age=63072000; includeSubDomains; preload"},
                {"key": "Content-Security-Policy", "value": csp},
                {"key": "X-Content-Type-Options", "value": "nosniff"},
                {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"},
                {"key": "Permissions-Policy",
                 "value": "camera=(), microphone=(), geolocation=(), interest-cohort=()"},
                {"key": "X-Frame-Options", "value": "DENY"},
                {"key": "Cross-Origin-Opener-Policy", "value": "same-origin"},
                # HTML must revalidate or a deploy never reaches anyone who has
                # already visited. Listed here, before the long-cache rules, so
                # those override it for the assets rather than the reverse.
                {"key": "Cache-Control", "value": "public, max-age=0, must-revalidate"},
            ]},
            {"source": "/fonts/(.*)", "headers": [
                {"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]},
            # Safe to cache forever now that the name carries a content hash:
            # a changed stylesheet is a different URL. The old /styles.css was
            # cached for a week under a fixed name, so readers kept stale CSS.
            {"source": "/styles.(.*).css", "headers": [
                {"key": "Cache-Control", "value": "public, max-age=31536000, immutable"}]},
            {"source": "/images/(.*)", "headers": [
                {"key": "Cache-Control", "value": "public, max-age=86400"}]},
            # The unhashed legacy copy: short cache, since its contents change.
            {"source": "/styles.css", "headers": [
                {"key": "Cache-Control", "value": "public, max-age=300"}]},
            {"source": "/feeds/(.*)", "headers": [
                {"key": "Content-Type", "value": "application/rss+xml; charset=utf-8"}]},
        ],
    }
    open(f'{SITE}/vercel.json', 'w').write(json.dumps(vercel, indent=2) + '\n')

    total = sum(os.path.getsize(os.path.join(r, f))
                for r, _, fs in os.walk(SITE) for f in fs)
    print(f'{len(rendered)} pages, {css_name} {len(styles) // 1024}KB, total {total // 1024}KB')
    leftover = [p for p, (_, _, _, b) in rendered.items() if 'claude.ai/code/artifact' in b]
    print('pages still linking to claude.ai:', leftover or 'none')


if __name__ == '__main__':
    main()
