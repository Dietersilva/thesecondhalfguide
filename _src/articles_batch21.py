#!/usr/bin/env python3
"""Twenty-first batch: two pieces from the first days of October 2026 --
the FTC's pre-Open-Enrollment warning about paid search ads that imitate
Medicare.gov and HealthCare.gov (consumer alert dated 28 September 2026), and the
mandatory Roth catch-up rule for workers 50+ who earned over the indexed
threshold in the prior year (final regulations; strict enforcement from 2027).

consumer.ftc.gov, irs.gov and cms.gov are proxy-blocked here, so no primary
source was read directly. Verified per CLAUDE.md section 2 by agreement across
independent results that trace to the agency. Where sources split -- the 2027
wage threshold, which the IRS had not announced at checking time and which only
projections put at $155,000 -- the copy says so instead of picking a number."""

from build_articles import facts, check, AD_INLINE

ARTICLES21 = {}

CHECKED21 = '3 October 2026'

# ------------------------------------------------------- paid search ad scam
ARTICLES21['search-ad-scam'] = {
    'title': 'When a Medicare Search Result Is an Ad &mdash; The Second Half Guide',
    'eyebrow': 'Facts &amp; thresholds',
    'h1': 'When a Medicare search result is an ad',
    'dek': 'The FTC warns that scammers can buy search ads that imitate official health-insurance sites. '
           'Check the website&rsquo;s actual address and use verified help.',
    'meta': '5 minute read &middot; Checked against the FTC&rsquo;s September 2026 consumer alert and '
            'independent reporting that cites it',
    'checked': '16 November 2026',
    'recheck': {'due': '2027-10-01', 'why': 'Open enrollment closed 7 December. On 11 December no newer '
                'FTC alert or enforcement action on paid-search impersonation was found (the FTC\'s June and '
                'September 2026 alerts stand). The 29 October letters description was NOT re-verified '
                'against the FTC release; check it, and any new alert, before the next enrollment season.'},
    'body': """      <p>Most open-enrollment scam warnings are about the phone. The Federal Trade Commission&rsquo;s
      alert, published on September 28 ahead of Medicare and Marketplace open enrollment, is about
      something quieter: the search results page. Its point is simple. Scammers can pay to appear at the
      top of search results, and a paid result can look a great deal like the real thing.</p>

      <p>Someone searching for &ldquo;Medicare plans&rdquo; during open enrollment is who such an ad is built
      for. The link can go to a page that borrows official-looking logos and keywords, or to a number that
      rings a call center. The FTC says a person who uses that link or number can end up paying for
      something that is not health insurance, or exposing personal information to medical identity theft.</p>

""" + facts('What the FTC alert says, at a glance', [
        ('Where it starts', 'A <strong>paid ad</strong> at the top of search results, not a call or a '
                            'letter.'),
        ('What it imitates', 'Medicare.gov and HealthCare.gov, using similar web addresses, official-'
                             'looking logos and the keywords you searched for.'),
        ('What it can cost you', 'Payment for a plan that is <strong>not health insurance</strong>, or '
                                 'medical identity theft.'),
        ('Official addresses', '<strong>Medicare.gov</strong> for Medicare and '
                               '<strong>HealthCare.gov</strong> for federal Marketplace information. Check '
                               'the hostname that actually loads.'),
        ('Official phone', '<strong>1-800-633-4227</strong> (1-800-MEDICARE) for Medicare.'),
        ('Medicare open enrollment', '<strong>15 October &ndash; 7 December</strong>, here for 2027 '
                                     'coverage.'),
        ('Where to report', 'ReportFraud.ftc.gov and your state attorney general; Medicare-related '
                            'scams also to Medicare at the number above.'),
    ]) + """
      <h2>What a paid result looks like</h2>

      <p>For the official Medicare website, type <strong>https://www.medicare.gov</strong> into the
      browser&rsquo;s address bar. Then check the hostname that actually loads. Medicare.gov and its genuine
      subdomains are different from a lookalike such as medicare.gov.example.com, where the real domain is
      the part just before the final &ldquo;.com&rdquo;. Only verified U.S. government organizations can
      register .gov domains, so a true .gov hostname is a useful signal, but check the hostname itself, not
      the page title or a string that merely contains &ldquo;.gov.&rdquo; For federal Marketplace
      information, use HealthCare.gov.</p>

      <p>If you do search, a search engine labels paid placements, usually with a small &ldquo;Ad&rdquo;
      or &ldquo;Sponsored&rdquo; tag near the result. The tag is easy to miss.</p>

      <p>Not every ad is a scam. Plenty of paid results come from legitimate private businesses, such
      as brokers and insurers. The point is narrower: the official Plan Finder is free, and browsing plans
      and enrolling in one are different stages. Be cautious about giving a Medicare number to anyone who
      reached you first or to a lead form on a page you cannot verify. A provider, an insurer or a trusted
      Medicare counselor you chose may legitimately need information for other purposes.</p>

      <blockquote class="pull">
        <p>An Ad or Sponsored label means someone paid for placement. It does not establish who runs the
        destination or whether it is trustworthy.</p>
      </blockquote>

""" + AD_INLINE + """
      <h2>Why the ad works</h2>

      <p>An ad does not have to be a convincing forgery. It only has to be there at the moment a person
      is looking, with a headline that echoes the search, and a logo or a web address close enough to
      pass at a glance. Search engines carry the ads because advertisers pay for the position, and the
      FTC&rsquo;s alert treats that as a fact about how the system works, not a defect in the reader.</p>

      <p>It is not a new concern for the agency. FTC staff sent warning letters to 21 healthcare plan
      marketers and lead generators in December 2024. On October 29, 2026, FTC staff announced warning
      letters to 25 healthcare-plan marketers and lead generators about potentially deceptive marketing.
      Neither set of letters alleges wrongdoing by the recipients. The newer letters concern Marketplace
      insurance and other healthcare products, so they are broader healthcare-marketing warnings, not proof
      of a new Medicare paid-search impersonation case. The FTC also held a public roundtable on healthcare
      scams around open enrollment on September 29.</p>

      <p>On November 12, 2026, the FTC also published an alert about fake FTC websites and people posing
      as FTC staff. The agency says scammers copy its name, logo and design, and that real FTC websites,
      including ReportFraud.ftc.gov, end in .gov. It says it has demanded removal of more than 30
      imposter sites since its Impersonation Rule took effect in April 2024. The same habit applies to a
      Medicare lookalike: check the address that actually loads.</p>

      <h2>Why open enrollment</h2>

      <p>Medicare open enrollment runs from 15 October to 7 December, and Marketplace open enrollment follows.
      People shopping for coverage are searching for exactly the terms these ads target, so the timing
      matters to the scheme: the ad is waiting when a person who is already looking types in the query.</p>

      <p>It also pairs with the phone problem. A web form that collects a name and number is how a call
      center can get the list it dials later. The sensible response is the same as for a cold call: be
      careful with a Medicare number, Social Security number or bank details, and give them only to a company
      or agent you chose, reached through an address or number you verified yourself. The older piece on
      <a href="/enrollment-scams">why the phone rings more in October</a> covers the calling side.</p>

      <h2>If you already clicked</h2>

      <p>Clicking does not automatically mean your identity was stolen. Close a suspicious page. If a link
      downloaded software or you installed something, follow the FTC&rsquo;s malware guidance. If you
      disclosed information, the next steps depend on what you shared.</p>

      <p>If you paid, contact the bank, card issuer or payment service promptly and ask about reversing the
      payment. If your Medicare number may have been misused, contact 1-800-MEDICARE and review your claims
      for services you did not receive. Use IdentityTheft.gov for recovery guidance after identity misuse;
      the FTC also provides protective steps when a Social Security number was exposed but misuse is
      uncertain. Report the scam at ReportFraud.ftc.gov and to your state attorney general.</p>

      <p>Help is available. State Health Insurance Assistance Programs (SHIPs) offer Medicare coverage
      counseling and plan-comparison help. Senior Medicare Patrol (SMP) helps people prevent, detect and
      report suspected Medicare fraud. Some organizations run both, but the two roles are distinct.</p>

      <h2>What to check</h2>

""" + check([
        'Go to <strong>Medicare.gov</strong> by typing <strong>https://www.medicare.gov</strong>, or by '
        'using a bookmark made once from a source you trust.',
        'Check the <strong>hostname that actually loads</strong>, not the page title or a string that merely '
        'contains &ldquo;.gov.&rdquo;',
        'An <strong>Ad</strong> or <strong>Sponsored</strong> label means paid placement, nothing more.',
        'Be wary of a page that asks for payment, or for a Medicare number, before it shows you plans, and '
        'of anyone who contacts you first. The official Plan Finder is free.',
        'If you were taken in: contact your bank or card issuer if you paid, call Medicare at '
        '<strong>1-800-633-4227</strong> if Medicare is involved, and report it at '
        '<strong>ReportFraud.ftc.gov</strong>.',
    ]) + """
      <p>The first search result is not always the official one. Checking the actual address and using a
      verified contact reduces the chance of handing information to an impersonator.</p>
""",
    'sources': [
        ('FTC &mdash; What to know ahead of Open Enrollment to avoid health insurance scams '
         '(Consumer Alert, September 2026)',
         'https://consumer.ftc.gov/consumer-alerts/2026/09/what-know-ahead-open-enrollment-avoid-health-insurance-scams'),
        ('FTC &mdash; Medicare Impersonators',
         'https://consumer.ftc.gov/medicare-impersonators'),
        ('FTC &mdash; FTC staff warn marketers of healthcare plans and lead generators not to deceive consumers '
         '(October 2026)',
         'https://www.ftc.gov/news-events/news/press-releases/2026/10/ftc-staff-warn-marketers-healthcare-plans-lead-generators-not-deceive-consumers-about-terms'),
        ('FTC &mdash; Staff sends warning letters to healthcare plan marketers and lead generators (December 2024)',
         'https://search.ftc.gov/news-events/news/press-releases/2024/12/ftc-staff-sends-warning-letters-healthcare-plan-marketers-lead-generators'),
        ('FTC &mdash; How to spot fake FTC websites and FTC impersonators (Consumer Alert, November 2026)',
         'https://consumer.ftc.gov/consumer-alerts/2026/11/how-spot-fake-ftc-websites-and-ftc-impersonators'),
        ('FTC &mdash; What to do if you were scammed',
         'https://consumer.ftc.gov/articles/what-do-if-you-were-scammed'),
        ('FTC &mdash; How to recognize and avoid phishing scams',
         'https://consumer.ftc.gov/articles/how-recognize-avoid-phishing-scams'),
        ('FTC &mdash; How to avoid Medicare Open Enrollment scams (Consumer Alert, October 2023)',
         'https://consumer.ftc.gov/consumer-alerts/2023/10/how-avoid-medicare-open-enrollment-scams'),
        ('Medicare.gov &mdash; Reporting Medicare fraud and abuse',
         'https://www.medicare.gov/basics/reporting-medicare-fraud-and-abuse'),
        ('Administration for Community Living &mdash; Senior Medicare Patrol',
         'https://acl.gov/programs/protecting-rights-and-preventing-abuse/senior-medicare-patrol-smp'),
        ('Bitdefender &mdash; FTC Warns of Fake Health Insurance Ads Online',
         'https://www.bitdefender.com/en-us/blog/hotforsecurity/fake-health-insurance-ads-ftc-warning'),
    ],
    'next': {'slug': 'enrollment-scams',
             'title': 'Why your phone rings more in October',
             'blurb': 'The calling side of the same season: what real Medicare agents can and cannot do.'},
}

# ------------------------------------------------------------- Roth catch-up
ARTICLES21['roth-catch-up'] = {
    'title': 'When Your 401(k) Catch-Up Must Go Into Roth &mdash; The Second Half Guide',
    'eyebrow': 'Facts &amp; thresholds',
    'h1': 'When your 401(k) catch-up must go into Roth, and what changes in 2027',
    'dek': 'The rule began in 2026: for workers 50 and older who earned more than a set amount from '
           'their employer the year before, catch-up contributions must go in as Roth. The detailed '
           'regulations apply from 2027, and some plans will not take catch-ups at all.',
    'meta': '6 minute read &middot; Checked against the IRS final regulations as reported by several '
            'plan administrators and law firms',
    'checked': '13 November 2026',
    'body': """      <p>A rule from the SECURE 2.0 Act changes how a certain group of older workers saves in a
      workplace plan. If you are 50 or older and earned more than a threshold in wages from your
      employer the previous year, any catch-up contribution you make must be a
      <strong>Roth</strong> contribution: after-tax, with no deduction up front.</p>

      <p>The requirement generally began on <strong>1 January 2026</strong>. The IRS&rsquo;s earlier
      administrative transition relief ended on 31 December 2025, and for 2026 plans are expected to
      follow a reasonable, good-faith reading of the statute. That is a standard for how plans
      comply, not a year in which the rule was optional. The final regulations, which spell out the
      details, generally apply beginning in 2027, with later dates for certain governmental and
      collectively bargained plans.</p>

""" + facts('The rule, at a glance', [
        ('Who', 'Participants <strong>50 or older</strong> in a 401(k), 403(b) or 457(b) '
                'plan whose prior-year wages from <em>that employer</em> exceeded the threshold.'),
        ('2026 threshold', '<strong>$150,000</strong> of prior-year (2025) wages, indexed from '
                           '$145,000 in the law.'),
        ('2027 threshold', '<strong>$155,000</strong> of prior-year (2026) wages, per the IRS&rsquo;s '
                           'Notice 2026-66 of 12 November 2026, as reported by several plan and tax '
                           'outlets.'),
        ('Which wages', 'Social Security (FICA) wages, <strong>Box 3 of the W-2</strong>, from the '
                        'employer sponsoring the plan. Generally not combined across employers; the '
                        'final regulations allow aggregation in specified cases, such as related '
                        'employers or a common paymaster.'),
        ('Self-employment income', 'Does not count. A sole proprietor or partner with no W-2 wages '
                                   'from the plan is outside the Roth-only rule.'),
        ('What changes', 'Catch-up contributions must be Roth. Regular contributions are unaffected '
                         'and may still be pre-tax.'),
        ('If the plan has no Roth option', 'Affected workers <strong>cannot make catch-up '
                                           'contributions</strong>. A plan is not required to add '
                                           'Roth.'),
        ('2026 catch-up limits', '<strong>$8,000</strong> for 50 and older, <strong>$11,250</strong> '
                                 'instead of that for ages 60 through 63.'),
    ]) + """
      <h2>Why the test is narrower than it sounds</h2>

      <p>Three details decide whether the rule applies, and each one is easy to get wrong.</p>

      <p><strong>It looks backward.</strong> Your status for a given year depends on what you earned
      the year before, so a raise this year does not change this year&rsquo;s treatment, and a drop in
      pay does not retroactively exempt you.</p>

      <p><strong>It is employer by employer.</strong> The test uses wages from the employer that
      sponsors the plan, and wages from separate employers are generally not added up. The final
      regulations make exceptions in specified situations, such as related employers or a common
      paymaster, so the plan administrator is the place to ask. Someone who changed jobs mid-year is
      measured against the new employer&rsquo;s plan using the pay that employer reported.</p>

      <p><strong>It counts W-2 wages only.</strong> Box 3 of the W-2 is the reference. Investment income
      and self-employment income are not part of the test, which is why a business owner reporting on
      Schedule C or a K-1 is outside the Roth-only requirement even when total income is high.</p>

      <blockquote class="pull">
        <p>The rule does not ask how much you earn. It asks how much your plan&rsquo;s sponsor paid you
        in FICA wages last year.</p>
      </blockquote>

""" + AD_INLINE + """
      <h2>Box 3 is not Box 1</h2>

      <p>The two wage boxes on a W-2 can differ by thousands of dollars for exactly the people this
      rule is about. Box 1 is taxable wages, which is <em>reduced</em> by pre-tax 401(k) deferrals. Box 3
      is Social Security wages, which is <em>not</em>: elective deferrals count as FICA wages. An
      employee paid $160,000 who put $24,500 into a pre-tax 401(k) shows about $135,500 in Box 1 and
      $160,000 in Box 3, before any other payroll adjustments. The regulations use the Box 3 figure,
      so a person can look below the line on Box 1 and still be above it. The test is wages that
      <em>exceed</em> the threshold: someone at exactly $150,000 in 2025 is not over it for 2026.</p>

      <h2>What stays the same</h2>

      <p>The rule is about the <em>type</em> of catch-up contribution, not the amount. The regular
      annual deferral limit, $24,500 in 2026, is unaffected, and it can still be pre-tax. Only the
      extra amount allowed at 50 and older is redirected to Roth for those over the line. Workers
      below the threshold keep whatever choice their plan already gave them. A Roth catch-up
      gives up the upfront income-tax exclusion that a pre-tax contribution carries, and qualified
      withdrawals later are tax-free. That does not mean the lifetime tax bill comes out the same, and
      the rule does not raise the amount that may be contributed. The 2026 figures above are labeled
      as 2026; the 2027 limits, announced on 12 November 2026, are in the fact table above and on
      <a href="/retirement-limits-2027">the 2027 limits page</a>.</p>

      <h2>The 60&ndash;63 window and the plan that has no Roth</h2>

      <p>The higher catch-up for ages 60 through 63, covered in the
      <a href="/catch-up-60-63">piece on the four-year window</a>, runs through the same rule. A worker in
      that age range above the wage threshold can still use the larger amount, but only as Roth, and
      only if the plan allows it.</p>

      <p>The plan option matters more than it first appears. Plans are not required to offer Roth
      deferrals. If yours does not and does allow catch-up contributions, workers over the threshold are
      effectively shut out of them, while workers under it are not. Whether a given plan will add a Roth
      feature is a decision for its sponsor, and the answer will be in the plan&rsquo;s own materials.</p>

      <h2>What to check</h2>

""" + check([
        'Find <strong>Box 3</strong> of last year&rsquo;s W-2 from the employer that sponsors the plan. '
        'That is the number the test uses, not Box 1.',
        'Compare it with the threshold for the contribution year. For 2026 it is $150,000; for 2027 it is '
        '$155,000 of 2026 wages.',
        'Ask the plan administrator whether the plan <strong>offers a Roth option</strong> and '
        'how it will handle catch-up contributions.',
        'If you are self-employed or a partner with no W-2 wages from the plan, the Roth-only rule '
        'does not apply to you.',
        'A Roth catch-up is not deducted when contributed, so take-home pay can differ from a '
        'pre-tax contribution of the same size.',
    ]) + """
      <p>For most workers 50 and older the rule changes nothing. For those above the line it changes
      the form the contribution takes, and for those whose plan has no Roth option it decides whether
      they can make one at all.</p>
""",
    'sources': [
        ('Trucker Huss &mdash; The Roth Catch-Up Regulations Are Final',
         'https://www.truckerhuss.com/newsletter/roth-catchup-regulations/'),
        ('Kahn Litwin &mdash; IRS, Treasury issue final regulations on Roth catch-up contributions '
         'under SECURE 2.0',
         'https://kahnlitwin.com/blogs/tax-blog/irs-treasury-issue-final-regulations-on-roth-catch-up-contributions-under-secure-2-0'),
        ('Voya &mdash; IRS issues final regs on mandatory age 50+ Roth catch-up and increased '
         'catch-up contributions',
         'https://www.voya.com/voya-insights/irs-issues-final-regs-mandatory-age-50-roth-catch-and-increased-catch-contributions'),
        ('CAPTRUST &mdash; Mandatory Roth Catch-Up Q&amp;A',
         'https://www.captrust.com/resources/mandatory-roth-catch-up-qa/'),
        ('NAPA &mdash; 2027 Retirement Contribution Limits Come into Focus',
         'https://www.napa-net.org/news/2026/9/2027-retirement-contribution-limits-come-into-focus/'),
    ],
    'next': {'slug': 'catch-up-60-63',
             'title': 'The four-year 401(k) catch-up window at 60&ndash;63',
             'blurb': 'The larger catch-up amount, and the four years it applies.'},
}
