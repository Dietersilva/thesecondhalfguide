#!/usr/bin/env python3
"""Thirty-fifth batch (24 December 2026): four new pieces from the 23 December weekly drafts,
built from the version revised on 24 December after the outside audit.

  winter-flight-cancellation-refund  DOT refund rights when an airline cancels for weather;
                                     14 CFR Part 260; the 1 February 2027 reporting rule.
  new-drug-plan-first-weeks          The Part D transition fill (42 CFR 423.120(b)(3)),
                                     coverage determinations and the 65-day first appeal.
  winter-heating-safety-60           HHS indoor temperatures, CDC hypothermia and carbon
                                     monoxide, CPSC alarms and space heaters, LIHEAP.
  free-tax-help-60-ip-pin            TCE, AARP Tax-Aide, VITA, the IRS checklist, and the IP PIN
                                     during the IRS's year-end maintenance outage.

Rechecked on publish day (24 December 2026) on the issuing organization's full page: irs.gov/ippin
and the AARP Tax-Aide release were opened directly in the cloud browser; the DOT, eCFR, CMS,
Medicare.gov, CDC, CPSC, HHS/ACF and other IRS pages were read by full-page fetch. Changed from the
draft: the 1.7 million Tax-Aide figure is the season before February 2026, not the 2026 season;
Free File wording follows the IRS page ("check back January 2027"); an unconfirmed CO alarm
"end-of-life signal" line and an unconfirmed LIHEAP "qualifying does not guarantee help" line were
dropped; the transition-fill exceptions follow the regulation's own wording; the drug-cap link
names the $2,100 cap the linked page covers. Left out because no official page confirms them: the
2027 filing-season opening date, the 2027 Free File income limit, whether Direct File returns, and
any FY2027 LIHEAP dollar figures."""

from build_articles import facts, check, AD_INLINE

ARTICLES35 = {}

CHECKED35 = '24 December 2026'

ARTICLES35['winter-flight-cancellation-refund'] = {
    'title': 'Flight Cancelled by Weather? You Can Still Choose a Refund &mdash; The Second Half Guide',
    'eyebrow': 'Travel &amp; rules',
    'h1': 'Your airline cancelled your flight because of weather. You can still choose a refund.',
    'dek': 'Weather can decide whether you get a hotel voucher. It does not decide whether you get your '
           'fare back. What the federal refund rule says, and how to claim it.',
    'meta': '5 minute read &middot; Domestic and international flights &middot; Checked against the sources listed below',
    'checked': CHECKED35,
    'recheck': {'due': '2027-02-02', 'why': 'Confirm the delay-cause reporting rule took effect on '
                '1 February 2027 as scheduled, that DOT&rsquo;s refund page still says &ldquo;regardless '
                'of the reason,&rdquo; and whether DOT has fixed the &ldquo;20 business days&rdquo; line '
                'on that page. Recheck 14 CFR Part 260 on eCFR.'},
    'body': """      <p>Winter storms cancel flights every year, and many travelers assume a weather cancellation
      means the airline owes them nothing. Under U.S. Department of Transportation (DOT) rules, that is
      not the case for the ticket itself. If the airline cancels and you choose not to travel, you can
      get your money back.</p>

""" + facts('The refund rule, in numbers', [
        ('Any reason', 'DOT says you are entitled to a refund if the airline cancels your flight, '
                       '&ldquo;regardless of the reason.&rdquo; That includes weather.'),
        ('3 hours / 6 hours', 'A significant change: departing 3 or more hours earlier or arriving 3 or more '
                              'hours later on a domestic trip, or 6 or more hours on an international trip.'),
        ('7 business days', 'How long the federal rule (14 CFR 260.2) gives an airline to refund a credit '
                            'card purchase.'),
        ('20 calendar days', 'The same rule&rsquo;s limit for cash, check, debit card or other payment.'),
        ('12 hours', 'A checked bag on a domestic flight that arrives later than this, with a '
                     'mishandled-baggage report filed, gets its bag fee refunded. International: 15 or 30 '
                     'hours, depending on flight length.'),
        ('1 February 2027', 'When DOT&rsquo;s new rule on how airlines report delay causes takes effect. It '
                            'is a reporting rule, not a refund rule.'),
    ]) + """
      <h2>The short version</h2>

""" + check([
        'If the airline cancels your flight, you can choose a refund instead of a new flight, whatever '
        'the cause.',
        'The same applies to a significant change: the time thresholds above, a different departure or '
        'arrival airport, or more connections than you booked.',
        'The refund comes back in the way you paid, not as a voucher, unless you choose a voucher or '
        'credit yourself. The rule also lets you agree to a &ldquo;cash equivalent,&rdquo; such as a '
        'check or a bank transfer.',
        'The airline cannot treat you as having accepted a voucher or credit unless you agree to it.',
    ]) + """
      <h2>Why weather matters for meals and hotels, but not for refunds</h2>

      <p>People often mix up two different things.</p>

      <p>The <strong>refund</strong> is set by federal rule. It applies when the airline cancels or
      significantly changes your flight, whatever the cause.</p>

      <p><strong>Meals, hotels and other help while you wait</strong> are a different matter. DOT keeps an
      online Airline Cancellation and Delay Dashboard that shows what each major U.S. airline has promised
      to provide when a cancellation or delay is &ldquo;due to circumstances within the airline&rsquo;s
      control,&rdquo; such as maintenance or crew problems. A storm is not on that list, so a hotel room
      after a weather cancellation is up to the airline. DOT adds that these commitments &ldquo;do not
      impact your entitlement to a refund.&rdquo;</p>

      <h2>A rule change you may read about</h2>

      <p>In September 2026, DOT published a rule that changes how airlines report the causes of delays and
      cancellations to the government. It moves ten kinds of events out of the &ldquo;air carrier&rdquo;
      category. In October, DOT delayed the start of that rule to 1 February 2027.</p>

      <p>That rule deals with how airlines report causes to DOT. The refund rights in this article come
      from a separate regulation, 14 CFR Part 260, and DOT&rsquo;s refund page still says a refund is owed
      when the airline cancels &ldquo;regardless of the reason.&rdquo;</p>

""" + AD_INLINE + """
      <h2>What to do when your flight is cancelled</h2>

      <ol>
        <li><strong>Decide quickly whether you still want to go.</strong> The refund is for passengers who
        choose not to take the new flight, so if you accept the airline&rsquo;s new flight, you generally
        give up the refund for that flight. Airlines can set a deadline for you to accept a rebooking.</li>
        <li><strong>If you do not want to fly, turn down the rebooking and any travel credit.</strong> Under
        the federal rule, the refund is due automatically if you reject the airline&rsquo;s offer. It is also
        due if you do not answer an offer of a new flight and that flight leaves without you, or if you do
        not answer an offer of a voucher or other compensation by the date the cancelled flight was
        scheduled to leave.</li>
        <li><strong>If you bought through a travel agent or booking site,</strong> check your card statement
        to see who charged you. DOT says the company shown there (the &ldquo;merchant of record&rdquo;) is
        responsible for refunding the fare, so contact that agent first. Refunds of bag fees and other extras
        still come from the airline.</li>
        <li><strong>Save the record.</strong> Keep the airline&rsquo;s cancellation email or text, and take a
        screenshot of the trip in the airline&rsquo;s app.</li>
        <li><strong>Ask about fees you paid.</strong> DOT says you are owed a refund of fees for extras you
        paid for and did not get, such as a seat assignment or Wi-Fi on a cancelled flight.</li>
        <li><strong>Report a late bag.</strong> If your checked bag does not arrive within 12 hours of a
        domestic flight reaching the gate, and you file a mishandled-baggage report, DOT says you can get the
        checked-bag fee refunded. For international flights the window is 15 or 30 hours, depending on flight
        length.</li>
        <li><strong>If the money does not arrive,</strong> contact the airline (or your travel agent) first,
        then file a complaint with DOT&rsquo;s Office of Aviation Consumer Protection at
        <a href="https://airconsumer.dot.gov/consumer/s/oacp-form">airconsumer.dot.gov</a>.</li>
      </ol>

      <h2>What the refund rule does not do</h2>

""" + check([
        'It returns what you paid. It does not add a cash payment for your trouble. Any extra compensation '
        'is the airline&rsquo;s own policy, which the DOT dashboard shows airline by airline.',
        'If you hold a nonrefundable ticket and decide not to travel while the flight operates as scheduled, '
        'DOT says you are generally not owed a refund.',
        'It does not cover hotels, cruises or tours you prepaid elsewhere. That is what '
        '<a href="/travel-insurance">travel insurance</a> is for, and its terms vary.',
    ]) + """
      <blockquote class="pull">
        <p>The storm decides whether the airline pays for your hotel. It does not decide whether you get
        your fare back.</p>
      </blockquote>

      <h2>A warning about fake airline help lines</h2>

      <p>When a flight is cancelled, people search for the airline&rsquo;s phone number in a hurry.
      Scammers buy search ads that look like airline customer service (see <a href="/search-ad-scam">the
      search-ad scam</a>). Use the phone number in the airline&rsquo;s own app, on its website typed in
      yourself, or in your booking confirmation.</p>

      <p>For the rest of a winter trip, see <a href="/holiday-flying">flying over the holidays</a>,
      <a href="/airport-help">the airport help you&rsquo;re entitled to</a> and
      <a href="/tsa-confirmid-fee">the $45 airport ID fee</a>.</p>

      <p><em>This article is general information, not legal advice. Airline rules and federal rules can
      change. Check the DOT pages below before you act.</em></p>
""",
    'sources': [
        ('eCFR &mdash; 14 CFR Part 260, Refunds for airline fare and ancillary service fees (sections 260.2, 260.6, 260.7, 260.10)',
         'https://www.ecfr.gov/current/title-14/chapter-II/subchapter-A/part-260'),
        ('U.S. Department of Transportation &mdash; Refunds (last updated 7 November 2025)',
         'https://www.transportation.gov/individuals/aviation-consumer-protection/refunds'),
        ('U.S. Department of Transportation &mdash; What airline passengers need to know about DOT&rsquo;s automatic refund rule (18 November 2024)',
         'https://www.transportation.gov/briefing-room/what-airline-passengers-need-know-about-dots-automatic-refund-rule'),
        ('U.S. Department of Transportation &mdash; Airline Cancellation and Delay Dashboard (last updated 11 September 2025)',
         'https://www.transportation.gov/airconsumer/airline-cancellation-delay-dashboard'),
        ('U.S. Department of Transportation &mdash; Cause of Airline Delay and Cancellation Categories, final rule (3 September 2026)',
         'https://www.transportation.gov/regulations/federal-register-documents/2026-18040'),
        ('U.S. Department of Transportation &mdash; Delay of effective date to 1 February 2027 (15 October 2026)',
         'https://www.transportation.gov/regulations/federal-register-documents/2026-21058'),
        ('U.S. Department of Transportation &mdash; Air travel consumer complaint form',
         'https://airconsumer.dot.gov/consumer/s/oacp-form'),
    ],
    'next': {'slug': 'airport-help',
             'title': 'The airport help you&rsquo;re entitled to, and nobody mentions',
             'blurb': 'Wheelchairs, escorts through the terminal and help through security, all free and yours by law.'},
}

ARTICLES35['new-drug-plan-first-weeks'] = {
    'title': 'New Medicare Drug Plan in January? The Temporary Refill Rule &mdash; The Second Half Guide',
    'eyebrow': 'Facts &amp; thresholds',
    'h1': 'New Medicare drug plan in January? How to get a temporary refill if your medicine isn&rsquo;t covered',
    'dek': 'The law gives you a short safety net when a new plan does not cover a drug you take. Use it to '
           'fix the coverage problem before it runs out.',
    'meta': '5 minute read &middot; Checked against the sources listed below',
    'checked': CHECKED35,
    'recheck': {'due': '2027-10-15', 'why': 'Before the next plan year, recheck 42 CFR 423.120(b)(3) on eCFR, '
                'the 72-hour and 24-hour decision times on the CMS coverage determinations page, the 65-day '
                'appeal window on Medicare.gov, and whether CMS has replaced its 2016 Part D manual chapter.'},
    'body': """      <p>If you chose a new Part D plan or a new Medicare Advantage plan with drug coverage during the
      fall, it starts on 1 January. The first pharmacy visit of the year is when most coverage surprises
      show up. Federal rules build in a short grace period for exactly this situation.</p>

""" + facts('The transition rule, in numbers', [
        ('1 month', 'The temporary fill: a one-time supply of at least an approved month&rsquo;s supply. It '
                    'is a single refill, not 90 days of medicine.'),
        ('90 days', 'The window to get that fill, counted from the date your coverage in the new plan '
                    'begins. For most people who switched in the fall, that is 1 January.'),
        ('3 business days', 'How soon after it processes the temporary fill the plan must send you a written '
                            'notice that the supply is temporary.'),
        ('72 hours', 'How long a plan has to decide a standard coverage request. For an exception, the clock '
                     'starts when the plan has your prescriber&rsquo;s statement.'),
        ('24 hours', 'The same limit for an expedited (urgent) request.'),
        ('65 days', 'The time Medicare gives you to file a first appeal, from the date on the denial '
                    'notice.'),
    ]) + """
      <h2>Before your first refill</h2>

""" + check([
        '<strong>Bring the new card.</strong> Your new plan sends a member card. Give it to the pharmacy so '
        'the claim goes to the right plan.',
        '<strong>Check the pharmacy.</strong> Make sure the pharmacy you use is in the new plan&rsquo;s '
        'network. Some plans also have &ldquo;preferred&rdquo; pharmacies with lower prices.',
        '<strong>Look up each drug.</strong> Use the plan&rsquo;s drug list (formulary) or Medicare&rsquo;s '
        'Plan Finder to see whether each medicine is covered, and whether it needs prior authorization '
        '(approval before it is covered) or step therapy (trying another drug first).',
    ]) + """
      <h2>The temporary refill, and the 90-day window</h2>

      <p>If a drug you take is not on your new plan&rsquo;s list, or it needs prior authorization or step
      therapy, the plan still has to help you at the start. Under the federal rule for Part D plans
      (42 CFR 423.120(b)(3)):</p>

""" + check([
        '<strong>The refill is one month, not 90 days.</strong> The plan must provide a one-time temporary fill '
        'of at least an approved month&rsquo;s supply. If your prescription is written for less than a month, '
        'the plan must allow refills up to a month&rsquo;s supply.',
        '<strong>The 90 days is the window to get it.</strong> The fill must be available &ldquo;within the '
        'first 90 days of coverage under a new plan.&rdquo; CMS guidance says the period begins on your first '
        'day of coverage in the plan.',
        '<strong>You get a notice.</strong> Within 3 business days after the plan processes the temporary fill, '
        'it must send you a written notice saying the supply is temporary. It must also make reasonable efforts '
        'to tell your prescriber.',
        '<strong>It is not free.</strong> You pay the plan&rsquo;s normal cost-sharing for that kind of drug.',
    ]) + """
      <p><strong>Who the rule covers.</strong> The rule lists four groups: people who join a new plan after
      the fall enrollment period, people newly eligible for Medicare who are coming from other coverage,
      people who change plans after the year starts, and people who stayed in their plan but whose plan
      changed its drug list for the new year. It does not apply to certain changes a plan is allowed to make
      at once, such as swapping a brand-name drug for a newly added generic or similar version under the
      rule&rsquo;s conditions, or removing a drug its maker has withdrawn from sale.</p>

      <p>The transition rule is meant to protect people whose current treatment would otherwise be
      interrupted. CMS guidance says that when a plan cannot tell at the pharmacy counter whether a
      prescription is new or ongoing, it must provide the transition fill.</p>

      <p>Residents of nursing homes and other long-term care settings are covered too, but the rules on how
      the supply is dispensed and when notice is sent are different. A SHIP counselor (see below) can explain
      them for your situation.</p>

""" + AD_INLINE + """
      <h2>Use the 90 days, not just the refill</h2>

      <p>The temporary supply buys time. It does not solve the problem. Before it runs out, pick one of
      these:</p>

      <ol>
        <li><strong>Switch to a covered drug.</strong> Ask your prescriber whether a drug on your plan&rsquo;s
        list would work for you.</li>
        <li><strong>Ask the plan for an exception.</strong> This is a &ldquo;coverage determination.&rdquo;
        You, your prescriber or your representative can ask by phone, in writing, or on Medicare&rsquo;s model
        request form. For an exception, your prescriber must send a statement explaining the medical
        reason.</li>
        <li><strong>Know the clock.</strong> CMS says a plan must decide a standard request within 72 hours and
        an expedited (urgent) request within 24 hours. For an exception, the clock starts only when the plan
        receives your prescriber&rsquo;s statement, so ask the office to send it promptly.</li>
        <li><strong>Appeal if you are turned down.</strong> Follow the instructions in the denial notice.
        Medicare says you must file the first appeal within 65 days of the date on that notice.</li>
      </ol>

      <blockquote class="pull">
        <p>The temporary refill is a month of medicine and a deadline. Spend the time on the exception
        request, not on the next refill.</p>
      </blockquote>

      <h2>If the plan itself was the wrong choice</h2>

      <p>People in a Medicare Advantage plan can make one change between 1 January and 31 March. See
      <a href="/medicare-advantage-oep">the other Medicare enrollment window, in January</a> for who
      qualifies and what the one change allows. People with Original Medicare and a stand-alone drug plan
      generally cannot use that window.</p>

      <h2>Where to get help</h2>

""" + check([
        'Your plan&rsquo;s member services number is on the back of your card.',
        '1-800-MEDICARE (<strong>1-800-633-4227</strong>), TTY 1-877-486-2048.',
        'Your State Health Insurance Assistance Program (SHIP) offers free counseling, including help with '
        'appeals: <a href="https://www.shiphelp.org">shiphelp.org</a>.',
    ]) + """
      <p>For the costs behind all this, see <a href="/drug-cap">the Part D out-of-pocket cap</a> and
      <a href="/prescription-payment-plan">the Medicare Prescription Payment Plan</a>.</p>

      <p><em>This article is general information about Medicare rules, not advice for your situation. Your
      plan&rsquo;s Evidence of Coverage is the final word on what it covers.</em></p>
""",
    'sources': [
        ('eCFR &mdash; 42 CFR 423.120(b)(3), transition process',
         'https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-B/part-423/subpart-C/section-423.120'),
        ('CMS &mdash; Coverage determinations (time frames; last modified 10 September 2024)',
         'https://www.cms.gov/medicare/appeals-grievances/prescription-drug/coverage-determinations'),
        ('Medicare.gov &mdash; Appeals in a Medicare drug plan',
         'https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/drug-plans'),
        ('CMS &mdash; Medicare Prescription Drug Benefit Manual, Chapter 6 (Rev. 18, 2016), section 30.4, transition',
         'https://www.cms.gov/medicare/prescription-drug-coverage/prescriptiondrugcovcontra/downloads/part-d-benefits-manual-chapter-6.pdf'),
        ('Medicare.gov &mdash; Talk to someone (1-800-MEDICARE and SHIP)',
         'https://www.medicare.gov/talk-to-someone'),
        ('SHIP national locator', 'https://www.shiphelp.org'),
    ],
    'next': {'slug': 'medicare-advantage-oep',
             'title': 'The other Medicare enrollment window, in January',
             'blurb': 'One change between 1 January and 31 March, and only for people already in Medicare Advantage.'},
}

ARTICLES35['winter-heating-safety-60'] = {
    'title': 'Winter Heating Safety After 60: Hypothermia, Carbon Monoxide, Bills &mdash; The Second Half Guide',
    'eyebrow': 'Home &amp; everyday life',
    'h1': 'Winter heating safety after 60: hypothermia, carbon monoxide and help with energy bills',
    'dek': 'The biggest winter risks for older adults are often inside the house, and most are preventable. '
           'What CDC, CPSC and HHS say about room temperature, carbon monoxide and space heaters.',
    'meta': '5 minute read &middot; Checked against the sources listed below',
    'checked': CHECKED35,
    'recheck': {'due': '2027-11-01', 'why': 'Before next winter, look for a newer HHS or CDC indoor '
                'temperature source to replace the fiscal 2023 fact sheet, recheck the CDC carbon monoxide '
                'figures and CPSC&rsquo;s portable heater figures, and confirm the energy assistance referral '
                'number on acf.gov.'},
    'body': """      <p>Cold weather is harder on older bodies, and the dangers are not only outdoors. A home kept too
      cool, a heater too close to a chair, or a furnace that leaks carbon monoxide can all cause harm. Here
      is what federal safety agencies recommend.</p>

""" + facts('Winter safety at home, in numbers', [
        ('68&deg;F to 70&deg;F', 'The indoor temperature an HHS fact sheet recommends when an older adult or '
                                 'anyone with a chronic illness lives in the home. 64&deg;F or higher is '
                                 'usually safe when everyone is healthy.'),
        ('Below 95&deg;F', 'A body temperature at which CDC says to get medical attention immediately.'),
        ('400+', 'Americans CDC says die each year from accidental carbon monoxide poisoning not linked to '
                 'fires. More than 100,000 visit an emergency department and more than 14,000 are '
                 'hospitalized.'),
        ('3 feet', 'How far CPSC says to keep a portable heater from curtains, furniture, bedding and anything '
                   'else that can burn.'),
        ('20 feet', 'The minimum distance between a portable generator and the house, per CPSC and CDC.'),
        ('(866) 674-6327', 'The National Energy Assistance Referral line, for finding your local heating aid '
                           'office.'),
    ]) + """
      <h2>Keep the house warm enough</h2>

      <p>A fact sheet from the U.S. Department of Health and Human Services (HHS), prepared for its heating
      aid program in fiscal year 2023, says 64&deg;F or higher is usually a safe indoor temperature when
      everyone in the home is healthy. If an older adult or anyone with a chronic illness lives there, the
      same fact sheet says to raise it to <strong>68&deg;F to 70&deg;F</strong>. These are general guidelines,
      not a medical threshold. If you have a health condition or take medicines that affect how you handle
      cold, ask your doctor what is right for you.</p>

      <p>The Centers for Disease Control and Prevention (CDC) lists older adults with inadequate food,
      clothing or heating among the people most often affected by hypothermia, a dangerous drop in body
      temperature.</p>

      <h2>Know the warning signs of hypothermia</h2>

      <p>CDC lists these signs in adults: shivering; exhaustion or feeling very tired; confusion; fumbling
      hands; memory loss; slurred speech; and drowsiness.</p>

      <p>CDC calls hypothermia a medical emergency and says that if a person&rsquo;s temperature is below
      95&deg;F, get medical attention immediately. If signs are severe, call 911.</p>

      <h2>Carbon monoxide: the danger you cannot see or smell</h2>

      <p>Carbon monoxide (CO) is a gas with no color or smell. It comes from furnaces, water heaters, gas
      stoves, fireplaces, generators and cars. CDC estimates that each year, from accidental CO poisoning
      not linked to fires, more than 400 Americans die, more than 100,000 visit an emergency room and more
      than 14,000 are hospitalized. CDC names older adults among those more likely to get sick from it.</p>

      <p><strong>Symptoms</strong> are often described as &ldquo;flu-like&rdquo;: headache, dizziness,
      weakness, upset stomach, vomiting, chest pain and confusion. CDC warns that people who are asleep can
      die before they notice anything.</p>

      <p><strong>If your CO alarm sounds,</strong> the Consumer Product Safety Commission (CPSC) says:</p>

""" + check([
        'Do not ignore it, and do not try to find the source.',
        'Get everyone outside into fresh air immediately.',
        'From outside, call 911 or the fire department.',
        'Do not go back in until emergency responders say it is safe.',
    ]) + """
""" + AD_INLINE + """
      <h2>Preventing carbon monoxide poisoning</h2>

      <p>What CDC and CPSC recommend:</p>

""" + check([
        'Put CO alarms on every level of the home and outside sleeping areas. Use battery-operated alarms or '
        'ones with battery backup.',
        'Test alarms monthly. Replace batteries at least once a year, unless the alarm has a sealed 10-year '
        'battery.',
        'Replace the alarm itself by the replacement age in the maker&rsquo;s instructions. A 10-year battery '
        'does not mean the alarm lasts 10 years. CDC says to follow the maker&rsquo;s instructions or replace '
        'it every 5 years.',
        'Have a professional inspect every fuel-burning heating system each year: furnace, water heater, '
        'fireplace and chimney.',
        'Never heat the home with a gas oven.',
        'Run a portable generator outdoors only, at least 20 feet from the house, with the exhaust pointed '
        'away from windows, doors and vents. Never run one in a home, basement, shed or garage, even with the '
        'door open.',
        'Never run a car in an attached garage, even with the garage door open.',
    ]) + """
      <h2>Space heaters</h2>

      <p>CPSC estimates that portable heaters, including electric space heaters, were involved in an
      average of 1,600 fires a year from 2020 to 2022, causing an average of 70 deaths and 150 injuries a
      year. CPSC&rsquo;s advice:</p>

""" + check([
        'Keep heaters at least 3 feet from curtains, furniture, bedding and anything else that can burn.',
        'Plug an electric space heater directly into a wall outlet. Never use an extension cord or power strip.',
        'Turn heaters off when you go to sleep.',
    ]) + """
      <blockquote class="pull">
        <p>A CO alarm that sounds is not a puzzle to solve. Go outside first, then call.</p>
      </blockquote>

      <h2>Help paying for heat</h2>

      <p>The Low Income Home Energy Assistance Program (LIHEAP) is federal money that states and local
      agencies hand out to help with heating bills. Some offices also offer emergency help when a shutoff is
      threatened, and some fund weatherization repairs such as insulation or furnace work.</p>

""" + check([
        '<strong>You apply locally, not to the federal government.</strong> Each state sets its own income '
        'limits and application dates. HHS says the federal office does not take applications.',
        '<strong>To find your local office,</strong> call the National Energy Assistance Referral line at '
        '<strong>(866) 674-6327</strong>, or use the HHS state contact list linked below.',
        '<strong>Talk to your utility</strong> about payment plans. For complaints about a utility, HHS says to '
        'contact your state&rsquo;s public utility commission.',
    ]) + """
      <h2>Check on each other</h2>

      <p>If you live alone, arrange for a friend or neighbor to check on you during a cold snap or power
      outage, and offer to do the same for someone else. For the longer view of staying safe at home, see
      <a href="/aging-in-place">aging in place</a> and <a href="/falls">falls: what actually reduces
      them</a>.</p>

      <p><em>This article is general safety information, not medical advice. In an emergency, call
      911.</em></p>
""",
    'sources': [
        ('HHS/ACF &mdash; LIHEAP safe indoor temperature fact sheet (fiscal year 2023)',
         'https://www.acf.hhs.gov/sites/default/files/documents/ocs/COMM_LIHEAP_Safe%20Indoor%20Temperature-English_FY2023.pdf'),
        ('CDC &mdash; Preventing hypothermia (reviewed 25 August 2026)',
         'https://www.cdc.gov/winter-weather/prevention/index.html'),
        ('CDC &mdash; Carbon monoxide poisoning basics (reviewed 26 October 2026)',
         'https://www.cdc.gov/carbon-monoxide/about/index.html'),
        ('CPSC &mdash; Carbon monoxide questions and answers',
         'https://www.cpsc.gov/Safety-Education/Safety-Education-Centers/Carbon-Monoxide-Information-Center/Carbon-Monoxide-Questions-and-Answers'),
        ('CPSC &mdash; Keep warm and safe this winter (release 26-217, 23 January 2026)',
         'https://cpsc.gov/Newsroom/News-Releases/2026/Keep-Warm-and-Safe-This-Winter-Tips-for-Using-Generators-Furnaces-and-Space-Heaters'),
        ('HHS/ACF &mdash; LIHEAP FAQs for consumers',
         'https://acf.gov/ocs/faq/liheap-faqs-consumers'),
        ('HHS/ACF &mdash; LIHEAP state and territory contact listing',
         'https://acf.gov/ocs/map/liheap-map-state-and-territory-contact-listing'),
    ],
    'next': {'slug': 'aging-in-place',
             'title': 'Aging in place: staying home is a goal, not a plan',
             'blurb': 'Staying in the house is mostly a decision about stairs, driving, and who lives near enough to help.'},
}

ARTICLES35['free-tax-help-60-ip-pin'] = {
    'title': 'Free Tax Help for People 60 and Older, and the IRS IP PIN &mdash; The Second Half Guide',
    'eyebrow': 'Facts &amp; thresholds',
    'h1': 'Free tax help for people 60 and older, and how to block a fake return in your name',
    'dek': 'Paying someone to file a simple return is often unnecessary. Getting an IRS Identity Protection '
           'PIN is one of the best defenses against tax identity theft.',
    'meta': '6 minute read &middot; Checked against the sources listed below',
    'checked': CHECKED35,
    'recheck': {'due': '2027-01-20', 'why': 'Once the IRS online IP PIN system is back from its year-end '
                'maintenance, update the timing note. Add the 2027 filing-season opening date from the IRS '
                'news release, the 2027 Free File income limit once the IRS states it, and any new VITA '
                'income figure and AARP Tax-Aide season figures.'},
    'body': """      <p>Tax season for 2026 returns opens in the coming weeks. As of 24 December 2026, the IRS had not
      announced the opening date. Two things are worth doing before then: find out whether you qualify for
      free preparation, and protect your Social Security number from a fraudulent return.</p>

""" + facts('Free tax help and the IP PIN, in numbers', [
        ('60 and older', 'Who Tax Counseling for the Elderly (TCE) is for. IRS-certified volunteers prepare '
                         'and file returns free.'),
        ('About $70,244', 'A rough guide to who many VITA sites serve, per the IRS. There is no program-wide '
                          'income limit; individual sites may set their own.'),
        ('800-906-9887', 'The IRS line for finding a VITA or TCE site.'),
        ('888-227-7669', 'AARP Foundation Tax-Aide (1-888-AARPNOW). Sites generally run 1 February to 15 '
                         'April.'),
        ('Mid-January 2027', 'When the IRS says its online IP PIN system comes back. It has been offline for '
                             'maintenance since 16 November 2026.'),
        ('$84,000 / $168,000', 'Form 15227 is for people whose adjusted gross income on their last filed '
                               'return is below these amounts (single / married filing jointly).'),
    ]) + """
      <h2>Free preparation built for older filers</h2>

      <p><strong>Tax Counseling for the Elderly (TCE)</strong> is an IRS program for taxpayers 60 and older.
      IRS-certified volunteers prepare and file returns free, with a focus on pension and retirement
      questions.</p>

      <p><strong>AARP Foundation Tax-Aide</strong> runs most TCE sites, the IRS says. It is free, focuses on
      people over 50 with low to moderate income, and AARP says no AARP membership is required. In February
      2026, AARP said Tax-Aide had helped more than 1.7 million taxpayers the season before. Its sites
      generally run from 1 February to 15 April.</p>

      <p><strong>Volunteer Income Tax Assistance (VITA)</strong> is the IRS&rsquo;s other volunteer program.
      The IRS sets no program-wide income limit. As a rough guide, it says many VITA sites serve people who
      generally make about $70,244 or less, and individual sites may set their own limits.</p>

      <p><strong>How to find a site:</strong> use the IRS VITA/TCE locator or call 800-906-9887, or use the
      AARP Tax-Aide site locator at <a href="https://taxaide.aarpfoundation.org/">taxaide.aarpfoundation.org</a>
      or call 888-227-7669. Services vary by site, and some sites cannot handle complex returns. Call
      ahead.</p>

      <p><strong>IRS Free File</strong> lets people below an income limit use brand-name tax software at no
      cost. The IRS Free File page says the program has closed for now and to check back in January 2027.
      Check the page then for this season&rsquo;s income limit.</p>

      <h2>What to bring to a free tax site</h2>

      <p>The IRS checklist includes:</p>

""" + check([
        'Photo ID for you, and your spouse if filing jointly',
        'Social Security cards for everyone on the return',
        'Birth dates for everyone on the return',
        'All income forms: W-2, 1099-R (pensions and IRA withdrawals), 1099 interest and dividend statements, '
        'and SSA-1099 (Social Security benefits)',
        'Last year&rsquo;s federal and state returns, if you have them',
        'A blank check or other proof of your bank routing and account numbers, for direct deposit',
        'Form 1095-A, if you had Marketplace health coverage',
    ]) + """
      <p>If you are married and filing jointly, the IRS says both spouses must be present to sign for an
      electronically filed return.</p>

      <p>If you are 65 or older, you may qualify for the new senior deduction. See <a
      href="/senior-deduction">the senior deduction</a>, <a href="/standard-deduction-65">the extra standard
      deduction at 65</a> and <a href="/tax-numbers-2027">this year&rsquo;s tax numbers</a>.</p>

""" + AD_INLINE + """
      <h2>Get an Identity Protection PIN</h2>

      <p>An Identity Protection PIN (IP PIN) is a six-digit number from the IRS that prevents anyone else
      from filing a tax return with your Social Security number. It stops a thief from filing a fake return
      in your name to claim a refund. Anyone with a Social Security number or ITIN who can verify their
      identity can get one.</p>

      <p><strong>First, a timing note.</strong> The IRS says its online IP PIN system is offline for
      maintenance from 16 November 2026 until mid-January 2027. The steps below say what works now and what
      works once it returns.</p>

      <p><strong>If you want an IP PIN for the first time:</strong></p>

""" + check([
        '<strong>Once the online system is back,</strong> the fastest way is your IRS Online Account or the '
        'IRS app.',
        '<strong>If you cannot verify your identity online,</strong> you may file Form 15227 if your adjusted '
        'gross income on your last filed return is below $84,000 ($168,000 if married filing jointly) and you '
        'have a phone. The IRS mails the PIN, usually within 4 to 6 weeks. Form 15227 is not the way to replace '
        'a PIN you already have and lost.',
        '<strong>If you do not qualify for Form 15227,</strong> make an appointment at a local IRS Taxpayer '
        'Assistance Center by calling 844-545-5640. The IRS says to bring one federal or state photo ID and '
        'one other form of identification. The PIN arrives by mail, usually within 3 weeks.',
    ]) + """
      <p><strong>If you already have an IP PIN and lost it:</strong></p>

""" + check([
        'Once the online system is back, retrieve it through your IRS Online Account or the IRS app.',
        'You can call the IRS at 800-908-4490, Monday to Friday, 7 a.m. to 7 p.m. local time. After you verify '
        'your identity, the IRS mails the PIN within 21 days. The IRS says it cannot reissue a PIN by mail during '
        'its year-end maintenance period, which normally runs from November to mid-January.',
        'Without the PIN, an electronically filed return will be rejected. A paper return filed without it will '
        'be reviewed to confirm your identity, which can delay a refund.',
    ]) + """
      <p><strong>How it works each year.</strong> An IP PIN is valid for one calendar year, and the IRS
      generates a new one each year. Use the current year&rsquo;s PIN on any return you file during that
      year, including a late return for an earlier year.</p>

      <p><strong>Keep it private.</strong> The IRS says it will never ask for your IP PIN, and calls, emails
      or texts asking for it are scams. Keep it somewhere safe until you file. If a preparer or volunteer
      site does your return, you will give it to them so they can include it on the return.</p>

      <blockquote class="pull">
        <p>The IRS will never call to ask for your IP PIN. The only people who need it are you and whoever
        prepares your return.</p>
      </blockquote>

      <h2>How to tell if it is really the IRS</h2>

      <p>The IRS says it normally contacts people the first time by mail, delivered by the U.S. Postal
      Service. It emails or texts only if you have opted in, and a direct message on social media is never
      from the IRS. Be suspicious of anyone who demands immediate payment, insists on an unusual payment
      method, asks for sensitive personal or financial information, or uses threats. If you are not sure,
      call the IRS at 800-829-1040 using that number, not one the caller gives you. More on scams:
      <a href="/fraud">our fraud guide</a>.</p>

      <p><em>This article is general information, not tax advice. The author holds no tax or accounting
      license. For your own return, use a qualified preparer or one of the free programs above.</em></p>
""",
    'sources': [
        ('IRS &mdash; Get an identity protection PIN (reviewed 18 December 2026; opened directly 24 December 2026)',
         'https://www.irs.gov/ippin'),
        ('IRS &mdash; Didn&rsquo;t receive or lost your IP PIN? (reviewed 18 December 2026)',
         'https://www.irs.gov/identity-theft-fraud-scams/didnt-receive-or-lost-your-identity-protection-pin-ip-pin'),
        ('IRS &mdash; IP PIN frequently asked questions (reviewed 9 November 2026)',
         'https://www.irs.gov/node/7667'),
        ('IRS &mdash; Free tax return preparation for qualifying taxpayers (reviewed 19 October 2026)',
         'https://www.irs.gov/individuals/free-tax-return-preparation-for-qualifying-taxpayers'),
        ('IRS &mdash; Tax Counseling for the Elderly', 'https://www.irs.gov/TCE'),
        ('IRS &mdash; What to bring to your local VITA or TCE site (reviewed 24 October 2026)',
         'https://www.irs.gov/individuals/checklist-for-free-tax-return-preparation'),
        ('IRS &mdash; Free File (reviewed 21 October 2026)',
         'https://www.irs.gov/filing/irs-free-file-do-your-taxes-for-free'),
        ('IRS &mdash; How to know it&rsquo;s really the IRS calling or knocking on your door (reviewed 18 December 2026)',
         'https://www.irs.gov/help/how-to-know-its-the-irs'),
        ('AARP Foundation Tax-Aide', 'https://taxaide.aarpfoundation.org/'),
        ('AARP &mdash; AARP Foundation Tax-Aide sites open nationwide (2 February 2026)',
         'https://www.aarp.org/press/releases/2026-02-02-AARP-Foundation-Tax-Aide-Sites-Open-Nationwide-Providing-Free-Tax-Prep-to-Millions-of-Older-Adults.html'),
    ],
    'next': {'slug': 'senior-deduction',
             'title': 'The new $6,000 senior deduction',
             'blurb': 'Who qualifies, how it stacks with the standard deduction, and where it phases out.'},
}
