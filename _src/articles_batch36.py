#!/usr/bin/env python3
"""Thirty-sixth batch (28 December 2026): one new piece.

  benefits-at-55   What truly starts at 55 (AmeriCorps Seniors, SCSEP, PACE, caregiver support,
                   55-plus housing, the HSA catch-up, the rule of 55, the SSA advanced-age rule)
                   and what waits until 60, 62 or 65 or depends on income instead.

Built from the 28 December draft as revised after the outside audit. Every claim was read on the
issuing organization's full page on 28 December 2026 (verification log kept with the draft, not
on the site). Rechecked on publish day: the AmeriCorps Foster Grandparent and Senior Companion
pages and the AmeriCorps Seniors Pathfinder (opened directly in the cloud browser; local programs
listed, page last updated September 2026); the 2027 HSA limits in Rev. Proc. 2026-24, Internal
Revenue Bulletin 2026-25 (full-page fetch: $4,500 self-only, $9,000 family). Changed from the
draft: the AmeriCorps insurance line now says "excess" automobile liability, as both AmeriCorps
pages do. Left out because no official page could be opened: the AmeriCorps stipend rate and the
stipend income limit."""

from build_articles import AD_INLINE

ARTICLES36 = {}

CHECKED36 = '28 December 2026'

ARTICLES36['benefits-at-55'] = {
    'title': 'What Really Starts at 55, and What Waits Until 60, 62 or 65 &mdash; The Second Half Guide',
    'eyebrow': 'Facts &amp; thresholds',
    'h1': 'What really starts at 55, and what waits until 60, 62 or 65',
    'dek': 'Fifty-five opens a handful of real programs. Most &ldquo;senior&rdquo; benefits still depend '
           'on your income, your state, or a later birthday.',
    'meta': '10 minute read &middot; Federal programs, tax rules and state examples &middot; Checked against the sources listed below',
    'checked': CHECKED36,
    'recheck': {'due': '2027-06-01', 'why': 'Recheck the 2028 HSA limits when the IRS publishes them, '
                'that AmeriCorps Seniors still lists Foster Grandparent and Senior Companion programs, '
                'the SCSEP eligibility page at dol.gov, and the Lifeline amounts on fcc.gov.'},
    'body': """      <p>Lists of &ldquo;benefits that start at 55&rdquo; circulate widely, and many of them mix three
      different things: programs that truly use 55 as the starting age, programs that start later, and
      programs that have no age rule at all but are limited by income. The difference matters. If you
      apply for something you cannot get yet, you lose time. If you assume you are too young for
      something you can get, you lose money.</p>

      <p>This guide goes through the common claims one at a time and says what the official source
      actually requires. For the bigger picture of where &ldquo;senior&rdquo; starts, see
      <a href="/senior-age">55, 60, 62, 65: When Does &ldquo;Senior&rdquo; Actually Start?</a></p>

      <h2>The short version</h2>

      <p><strong>Programs with a real age-55 rule:</strong></p>

      <ul>
        <li>AmeriCorps Seniors volunteer programs (Foster Grandparent, Senior Companion).</li>
        <li>The Senior Community Service Employment Program (SCSEP), a paid job-training program, if
        your income is low and you are unemployed.</li>
        <li>PACE, a Medicare and Medicaid program for people who need nursing-home-level care but want
        to live at home.</li>
        <li>Caregiver support for grandparents and other older relatives, 55 and up, who are raising a
        child.</li>
        <li>Housing communities that are legally allowed to be &ldquo;55 and older.&rdquo;</li>
        <li>An extra $1,000 a year you can put into a health savings account (HSA), if you have a
        qualifying high-deductible health plan and are not on Medicare.</li>
        <li>Penalty-free withdrawals from a 401(k) if you leave that job in or after the year you turn
        55.</li>
        <li>Social Security disability: age 55 changes how SSA judges whether someone can adjust to
        other work. It is not a separate benefit and does not guarantee approval.</li>
      </ul>

      <p><strong>Usually later than 55:</strong> senior meals and many services through your Area Agency
      on Aging (60), free or reduced college tuition (often 60 or 65), the National Parks Senior Pass
      (62), the earliest Social Security retirement benefit (62), Medicare (65) and the published Amtrak
      senior discount (65).</p>

      <p><strong>Not tied to age at all:</strong> help with energy bills (LIHEAP) and the Lifeline phone
      discount depend on income. Store, restaurant and phone-company discounts are set by each
      business.</p>

      <h2>Paid volunteer programs</h2>

      <p>AmeriCorps Seniors runs two programs that accept volunteers 55 and older.</p>

      <ul>
        <li><strong><a href="https://www.americorps.gov/serve/americorps-seniors/americorps-seniors-foster-grandparent-program">Foster Grandparent Program</a>:</strong> AmeriCorps describes the work as helping guide
        students to higher academic achievement and caring for premature infants or children with
        disabilities.</li>
        <li><strong><a href="https://www.americorps.gov/serve/americorps-seniors/americorps-seniors-senior-companion-program">Senior Companion Program</a>:</strong> volunteers serve, in AmeriCorps&rsquo;s words,
        &ldquo;as a friend and companion to your older neighbors.&rdquo;</li>
      </ul>

      <p>AmeriCorps says some programs offer &ldquo;a modest stipend to qualified, low-income
      volunteers.&rdquo; That means the payment is not for everyone who signs up; it depends on your
      income and on the local program. AmeriCorps also says most programs provide accident, personal
      liability and excess auto liability insurance while you serve. Programs run through local
      sponsors, so availability, hours, stipends and insurance differ from place to place. Before you
      start, ask the local sponsor whether you qualify for a stipend, what it is, how it is counted,
      whether it affects any benefit you already receive, and what insurance covers you.</p>

      <h2>Jobs and job training</h2>

      <p>The <strong><a href="https://www.dol.gov/agencies/eta/seniors">Senior Community Service Employment Program (SCSEP)</a></strong>, run by the U.S.
      Department of Labor, is the main federal job program with a 55 starting age. According to the
      Department of Labor:</p>

      <ul>
        <li>You must be at least 55, unemployed, and have a family income of no more than 125% of the
        federal poverty level. Income is counted under the program&rsquo;s own rule: <a href="https://www.ecfr.gov/current/title-20/chapter-V/part-641/subpart-E/section-641.507">the federal
        regulation</a> uses your income over the past 12 months, or the last 6 months on a yearly basis,
        whichever is better for you. The local program makes the decision.</li>
        <li>Participants work in community service jobs at nonprofit and public agencies, such as
        schools, hospitals, day-care centers and senior centers, an average of 20 hours a week.</li>
        <li>They are paid the highest of the federal, state or local minimum wage.</li>
        <li>Veterans and qualified spouses get first priority, followed by people over 65, people with
        disabilities and several other groups.</li>
      </ul>

      <p>To find a program, use <a href="https://www.careeronestop.org/LocalHelp/EmploymentAndTraining/find-older-worker-programs.aspx">CareerOneStop&rsquo;s Older Worker Program Finder</a> or call
      1-877-US2-JOBS (1-877-872-5627). American Job Centers, also listed on CareerOneStop, serve job
      seekers of any age.</p>

      <h2>Disability: why 55 matters to a Social Security claim</h2>

      <p>There is no special disability benefit that starts at 55, and age alone never makes someone
      eligible. What changes is how the <a href="https://www.ssa.gov/benefits/disability/qualify.html">Social Security Administration (SSA)</a> judges a claim.</p>

      <p>The basic test is the same at every age. SSA says you must be unable to work at the
      &ldquo;substantial gainful activity&rdquo; level because of your medical condition, and the
      condition must have lasted or be expected to last at least 12 consecutive months, or to result in
      death. For Social Security Disability Insurance you also need enough work credits; SSA says most
      people need 40, with 20 earned in the 10 years before the disability began.</p>

      <p>When <a href="https://www.ssa.gov/disability/step4and5.htm">SSA decides whether someone can still do some other kind of work</a>, it considers age. SSA
      says that at &ldquo;advanced age (age 55 or older),&rdquo; age &ldquo;significantly affects&rdquo;
      a person&rsquo;s ability to adjust to other work, and it has <a href="https://www.ssa.gov/OP_Home/cfr20/404/404-1563.htm">further special rules</a> from age 60.
      For people 50 to 54, age counts only together with a severe impairment and limited work
      experience.</p>

      <p>SSA&rsquo;s regulations also describe one narrow profile. Under <a href="https://www.ssa.gov/OP_Home/cfr20/404/404-1562.htm">20 CFR 404.1562(b)</a>, SSA will
      find a person disabled when all four of these are true: they have a severe, medically
      determinable impairment; they are 55 or older; they have a limited education or less; and they
      have no past relevant work experience. Each of those terms has its own legal definition in
      SSA&rsquo;s rules, so few applicants fit this profile, and most claims are decided on the full
      medical and work record. For people who are blind and 55 or older, SSA uses <a href="https://www.ssa.gov/OP_Home/cfr20/404/404-1584.htm">a different test</a>: it
      can pay benefits even if you can do some work, as long as that work needs lesser or different
      skills than your past work, though not for any month in which you earn above SSA&rsquo;s
      substantial gainful activity level.</p>

      <p>SSA also says it does not apply age categories &ldquo;mechanically&rdquo; when someone is close
      to the next birthday. If you are a few months from 55 and the outcome would change, SSA can
      consider the older category. A disability claim turns on medical and work evidence, so it is worth
      getting help from your local Social Security office or a qualified representative. For fast-track
      decisions on severe conditions, see <a href="/compassionate-allowances">Compassionate
      Allowances</a>.</p>

""" + AD_INLINE + """
      <h2>Car insurance discounts</h2>

      <p>Whether turning 55 lowers your car insurance depends on your state and your insurer. Two
      official examples show how much the rules differ:</p>

      <ul>
        <li><strong>Florida:</strong> <a href="https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&Search_String=&URL=0600-0699%2F0627%2FSections%2F0627.0652.html">state law</a> requires insurers to give &ldquo;an appropriate
        reduction&rdquo; on liability, personal injury protection and collision coverage for an insured
        55 or older who is the principal driver and completes an approved accident prevention course.
        The reduction lasts three years, and the insurer can drop it after an at-fault accident or a
        moving violation conviction. The law does not apply when a court or other government agency
        required the course as a penalty for a moving traffic violation.</li>
        <li><strong>New York:</strong> the Point and Insurance Reduction Program is open to drivers of
        any age. The <a href="https://dmv.ny.gov/points-and-penalties/the-new-york-state-driver-point-system">New York DMV</a> says completing an approved course saves 10% on your auto liability
        and collision premiums. <a href="https://www.nysenate.gov/legislation/laws/ISC/2336">State Insurance Law (section 2336)</a> sets the reduction for three years
        from the date you complete the course and bars it for self-instruction courses.</li>
      </ul>

      <p>Before you pay for a course, ask your insurer whether it gives a discount for that specific
      course, how much, and for how long.</p>

      <h2>Help with energy bills</h2>

      <p>The <a href="https://acf.gov/ocs/programs/liheap">Low Income Home Energy Assistance Program (LIHEAP)</a> is federal money that states and local
      agencies hand out to help with heating and cooling bills and shutoff notices, and in some places
      with heating repairs. What is offered differs by state. The federal program page sets no age
      requirement; eligibility depends on income limits that each state sets. Apply through your state
      or local office. The National Energy Assistance Referral line, 1-866-674-6327, can tell you where.
      Our article on <a href="/winter-heating-safety-60">winter heating safety after 60</a> covers this
      in more detail.</p>

      <h2>Caregiver support and PACE</h2>

      <p><strong><a href="https://www.medicare.gov/health-drug-plans/health-plans/your-coverage-options/other-medicare-health-plans/PACE">PACE (Programs of All-Inclusive Care for the Elderly)</a></strong> starts at 55.
      Medicare.gov lists four requirements: you are at least 55, you live in a PACE organization&rsquo;s
      service area, your state certifies that you need a nursing-home level of care, and you can live
      safely in the community with PACE&rsquo;s help. PACE is offered only in some states. If you have
      Medicaid, there is no monthly premium. If you have Medicare but not Medicaid, you pay a monthly
      premium for the long-term care portion and a premium for Part D drugs; Medicare.gov says the
      amounts depend on whether you have Part A, Part B or both. Either way, there is no deductible or
      copayment for care your PACE team approves. To check, search Medicare&rsquo;s plan finder for PACE
      plans or call your state Medicaid office.</p>

      <p><strong>The <a href="https://acl.gov/programs/support-caregivers/national-family-caregiver-support-program">National Family Caregiver Support Program</a></strong> mostly helps people caring for
      someone 60 or older. It is not a benefit for every caregiver over 55. Two of its groups use age 55:
      grandparents and other older relatives (not parents) who are 55 or older and raising a child under
      18, and relatives 55 or older, including parents, caring for an adult aged 18 to 59 with a
      disability. Services include information, help getting services, counseling, support groups,
      training and respite care. Your Area Agency on Aging runs it locally (see &ldquo;Senior
      centers&rdquo; below for how to find yours).</p>

      <h2>Education benefits</h2>

      <p>Free or reduced tuition for older students is set by each state and often each campus. In most
      states the starting age is 60 or 65, not 55, and the free option is often auditing a class rather
      than taking it for credit. See <a href="/free-college">Most states will let you take college
      classes free after 60</a> for state examples, and ask the registrar at the campus you want to
      attend.</p>

      <h2>Senior centers and local aging services</h2>

      <p>Senior centers are run locally, and each sets its own rules. Many federally funded services are
      for people 60 and older. For example, the Administration for Community Living says <a href="https://acl.gov/programs/health-wellness/nutrition-services">Older Americans
      Act meal programs</a> (group meals and home-delivered meals) serve people 60 and older and their
      spouses of any age, and participants may make a voluntary contribution.</p>

      <p>To find your <a href="https://acl.gov/programs/aging-and-disability-networks/area-agencies-aging">Area Agency on Aging</a>, which can tell you what is offered near you and at what age,
      use the Eldercare Locator at <a href="https://eldercare.acl.gov">eldercare.acl.gov</a> or call 1-800-677-1116.</p>

      <h2>Shopping, restaurant, phone and travel discounts</h2>

      <p>Private discounts are a business decision, not a benefit. Stores, restaurants, phone companies
      and hotels choose the age, the amount and the days, and they change them without notice. We do not
      list them here because no list stays accurate.</p>

      <p>A few points that do hold:</p>

      <ul>
        <li><strong>Ask, and compare.</strong> A &ldquo;senior&rdquo; price is not always the lowest
        price. Compare it with sales, coupons and membership rates before you take it.</li>
        <li><strong>Phone bills:</strong> the federal <a href="https://www.fcc.gov/lifeline-consumers">Lifeline program</a> has no age rule. The FCC says it
        cuts up to $9.25 a month off phone or internet service, or up to $34.25 on qualifying Tribal
        lands, for households with income at or below 135% of the federal poverty guidelines, or that
        take part in programs such as SNAP, Medicaid or SSI. One Lifeline benefit is allowed per
        household.</li>
        <li><strong>Travel:</strong> the published Amtrak discount starts at 65 and the National Parks
        Senior Pass at 62. See <a href="/senior-travel-discounts">Which senior travel discounts still
        actually exist</a> and <a href="/parks-pass">the Senior Pass</a>.</li>
      </ul>

      <h2>Housing for people 55 and older</h2>

      <p>Federal fair housing law generally bars housing that turns away families with children. It
      makes an exception for &ldquo;housing for older persons.&rdquo; Under the HUD rule (<a href="https://www.ecfr.gov/current/title-24/subtitle-B/chapter-I/part-100/subpart-E">24 CFR Part
      100, Subpart E</a>), a community can operate as 55-and-older housing if at least 80% of its occupied
      units have at least one resident who is 55 or older, it publishes and follows policies showing it
      intends to be 55-plus housing, and it verifies residents&rsquo; ages. A separate category covers
      housing where all residents are 62 or older.</p>

      <p>Two things follow. First, in a 55-plus community, not every resident has to be 55; the rule
      counts units, not people. Second, each community sets its own rules within that limit, so read the
      community&rsquo;s age and occupancy policy before you buy or sign a lease. For other choices, see
      <a href="/aging-in-place">aging in place</a> and <a href="/downsizing-math">the math of
      downsizing</a>.</p>

      <h2>Retirement and tax rules</h2>

      <p>Three IRS rules are worth knowing in your 50s, and only two of them start at 55.</p>

      <ul>
        <li><strong>Leaving a job at 55 or later (the &ldquo;rule of 55&rdquo;):</strong> <a href="https://www.irs.gov/retirement-plans/retirement-topics-significant-ages-for-retirement-plan-participants">the IRS says</a> a
        distribution from a qualified plan, such as a 401(k), after you leave that employer is not
        subject to the 10% additional tax if you leave in or after the year you turn 55. Regular income
        tax still applies, and it does not cover IRAs. See <a href="/rule-of-55">The Rule of 55: What It
        Actually Covers</a>.</li>
        <li><strong>HSA catch-up at 55:</strong> if you have a high-deductible health plan, <a href="https://www.irs.gov/publications/p969">the IRS
        raises your HSA contribution limit</a> by $1,000 a year once you are 55 by the end of the tax year.
        The regular limits are $4,400 for self-only coverage and $8,750 for family coverage in 2026, and
        <a href="https://www.irs.gov/irb/2026-25_irb">$4,500 and $9,000 in 2027</a>. Married couples who both qualify each make the extra $1,000 to their
        own HSA. Eligibility is figured month by month, and the IRS says your limit is zero from the
        first month you are enrolled in Medicare, including months of retroactive Medicare coverage.
        Because Part A can start up to six months before you apply (never earlier than the month you
        turn 65), this can turn earlier contributions into excess ones; see <a
        href="/hsa-medicare-timing">The HSA rule that can cost you a 6% tax at 65</a>.</li>
        <li><strong>Catch-up contributions start at 50, not 55:</strong> <a href="https://www.irs.gov/retirement-plans/retirement-topics-significant-ages-for-retirement-plan-participants">the IRS allows extra
        contributions</a> to IRAs and workplace plans from the year you turn 50, with a higher limit at ages
        60 to 63. See <a href="/catch-up-60-63">the catch-up window at 60-63</a> and <a
        href="/retirement-limits-2027">retirement limits for 2027</a>.</li>
      </ul>

      <h2>Local benefits</h2>

      <p>Many state and local benefits for older residents, such as property tax exemptions, freezes and
      deferrals, set their own ages and income limits, and they usually require an application. See <a
      href="/property-tax">The Property Tax Break You Might Already Qualify For</a>. Your county or city
      assessor and your Area Agency on Aging can tell you what applies where you live.</p>

      <h2>What to do next</h2>

      <ol>
        <li><strong>Check the real starting age</strong> for each benefit on the agency&rsquo;s own page,
        not a list or video.</li>
        <li><strong>Know your income figure.</strong> Several programs here (SCSEP, AmeriCorps stipends,
        LIHEAP, Lifeline) depend on household income compared with the federal poverty level.</li>
        <li><strong>Call your Area Agency on Aging</strong> (Eldercare Locator, 1-800-677-1116). It
        handles caregiver support, local aging services and often energy and benefits help.</li>
        <li><strong>Ask your employer&rsquo;s plan and your insurer directly</strong> about the rule of
        55, HSA contributions and course discounts.</li>
        <li><strong>Mark the later dates:</strong> 60 for many local aging services, 62 for the earliest
        Social Security benefit (see <a href="/social-security-62">Social Security at 62</a>), and 65 for
        Medicare (see <a href="/medicare-enrollment">Medicare enrollment</a>).</li>
      </ol>

      <p><em>We&rsquo;re a publisher, not an advisor. This article is general information, not
      personalized financial, legal, medical or tax advice. Program rules, income limits and discounts
      change; check the agency or provider pages below before you act.</em></p>
""",
    'sources': [
        ('AmeriCorps &mdash; AmeriCorps Seniors Foster Grandparent Program',
         'https://www.americorps.gov/serve/americorps-seniors/americorps-seniors-foster-grandparent-program'),
        ('AmeriCorps &mdash; AmeriCorps Seniors Senior Companion Program',
         'https://www.americorps.gov/serve/americorps-seniors/americorps-seniors-senior-companion-program'),
        ('U.S. Department of Labor &mdash; Senior Community Service Employment Program',
         'https://www.dol.gov/agencies/eta/seniors'),
        ('CareerOneStop &mdash; Older Worker Program Finder',
         'https://www.careeronestop.org/LocalHelp/EmploymentAndTraining/find-older-worker-programs.aspx'),
        ('SSA &mdash; How Does Someone Become Eligible? (disability)',
         'https://www.ssa.gov/benefits/disability/qualify.html'),
        ('SSA &mdash; How We Decide If You Are Disabled (Steps 4 and 5)',
         'https://www.ssa.gov/disability/step4and5.htm'),
        ('eCFR &mdash; 20 CFR 641.507, SCSEP income determination',
         'https://www.ecfr.gov/current/title-20/chapter-V/part-641/subpart-E/section-641.507'),
        ('SSA &mdash; 20 CFR 404.1563, Your age as a vocational factor',
         'https://www.ssa.gov/OP_Home/cfr20/404/404-1563.htm'),
        ('SSA &mdash; 20 CFR 404.1562, Medical-vocational profiles',
         'https://www.ssa.gov/OP_Home/cfr20/404/404-1562.htm'),
        ('SSA &mdash; 20 CFR 404.1584, Evaluation of disability for blind individuals',
         'https://www.ssa.gov/OP_Home/cfr20/404/404-1584.htm'),
        ('Florida Statutes (2026) &mdash; section 627.0652',
         'https://www.leg.state.fl.us/statutes/index.cfm?App_mode=Display_Statute&Search_String=&URL=0600-0699%2F0627%2FSections%2F0627.0652.html'),
        ('New York DMV &mdash; The New York State Driver Point System',
         'https://dmv.ny.gov/points-and-penalties/the-new-york-state-driver-point-system'),
        ('New York Insurance Law &mdash; section 2336',
         'https://www.nysenate.gov/legislation/laws/ISC/2336'),
        ('HHS/ACF &mdash; Low Income Home Energy Assistance Program',
         'https://acf.gov/ocs/programs/liheap'),
        ('Medicare.gov &mdash; PACE',
         'https://www.medicare.gov/health-drug-plans/health-plans/your-coverage-options/other-medicare-health-plans/PACE'),
        ('Administration for Community Living &mdash; National Family Caregiver Support Program',
         'https://acl.gov/programs/support-caregivers/national-family-caregiver-support-program'),
        ('Administration for Community Living &mdash; Area Agencies on Aging',
         'https://acl.gov/programs/aging-and-disability-networks/area-agencies-aging'),
        ('Administration for Community Living &mdash; Nutrition Services (last modified 14 September 2026)',
         'https://acl.gov/programs/health-wellness/nutrition-services'),
        ('FCC &mdash; Lifeline Support for Affordable Communications',
         'https://www.fcc.gov/lifeline-consumers'),
        ('eCFR &mdash; 24 CFR Part 100, Subpart E, Housing for Older Persons (sections 100.303 to 100.307)',
         'https://www.ecfr.gov/current/title-24/subtitle-B/chapter-I/part-100/subpart-E'),
        ('IRS &mdash; Retirement topics: Significant ages for retirement plan participants',
         'https://www.irs.gov/retirement-plans/retirement-topics-significant-ages-for-retirement-plan-participants'),
        ('IRS &mdash; Publication 969, Health Savings Accounts',
         'https://www.irs.gov/publications/p969'),
        ('IRS &mdash; Rev. Proc. 2026-24 (2027 HSA limits), Internal Revenue Bulletin 2026-25',
         'https://www.irs.gov/irb/2026-25_irb'),
    ],
    'next': {'slug': 'senior-age',
             'title': '55, 60, 62, 65: when does &ldquo;senior&rdquo; actually start?',
             'blurb': 'There is no senior birthday. About a dozen unrelated clocks, set by different '
                      'institutions, and only some of them matter.'},
}
