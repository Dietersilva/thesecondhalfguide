#!/usr/bin/env python3
"""Eleventh batch: the Social Security overpayment clawback rate change,
the COBRA-to-Medicare penalty trap, and the Medicare Advantage OEP window
people confuse with AEP."""

from build_articles import facts, check, AD_INLINE

ARTICLES11 = {}

# Verified 27 August 2026, independent of the shared CHECKED constant used
# by earlier batches -- these three are newly researched.
CHECKED11 = '27 August 2026'

# --------------------------------------------------------- overpayment clawback
ARTICLES11['overpayment-clawback'] = {
    'title': 'The Social Security Overpayment Letter, and the Deadline Inside It &mdash; The Second Half Guide',
    'eyebrow': 'Facts &amp; thresholds',
    'h1': 'The Social Security overpayment letter, and the deadline inside it',
    'dek': 'SSA can now take half of your monthly check to recover an overpayment that may not even '
           'have been your fault. Two deadlines inside the letter decide whether that starts '
           'immediately or not at all.',
    'meta': '6 minute read &middot; Verified against SSA guidance and 20 CFR 404.909',
    'checked': '27 September 2026',
    'body': """      <p>An overpayment notice tells you SSA paid you more than it should have and wants the difference
      back. It happens more often than people expect — a return to work that changed the earnings test,
      a marital status change, an administrative error on SSA&rsquo;s own end — and the amount can run into
      the thousands. What decides how badly it hurts is not the letter itself, but how fast you respond to
      it.</p>

""" + facts('The rule, precisely', [
        ('The current default rate', 'Up to <strong>50% of your monthly benefit</strong> withheld, for '
                                     'Title II overpayments (retirement, survivors and disability) on '
                                     'notices sent on or after April 25, 2025.'),
        ('SSI is different', 'Supplemental Security Income overpayments are withheld at a separate, lower '
                             '<strong>10%</strong> default rate, unaffected by the Title II change.'),
        ('It moved twice in two months', 'SSA briefly announced reverting to <strong>100%</strong> '
                                         'withholding in March 2025, then reversed that to the current 50% '
                                         'default a few weeks later, before the 100% rate took effect.'),
        ('Two different remedies', 'A <strong>reconsideration</strong> (Form SSA-561) disputes that you '
                                   'were overpaid, or the amount. A <strong>waiver</strong> (Form SSA-632) '
                                   'does not dispute the overpayment — it asks SSA not to recover it '
                                   'because you were not at fault, and either repayment would keep you '
                                   'from covering necessary living expenses or recovery would otherwise be '
                                   'unfair. SSA permits filing both.'),
        ('No deadline on the waiver', 'There is no time limit to request a waiver. There is a time limit '
                                      'that determines whether withholding pauses while SSA decides.'),
    ]) + """
      <h2>The part that actually decides the outcome</h2>

      <p>File within <strong>30 days</strong> of the date on the notice — either a reconsideration or a
      waiver request — and withholding does not start at all while SSA reviews it. Miss that window and
      file later, and withholding can already be underway by the time your request is filed; filing then
      suspends further withholding while the review is pending, but does not undo what was already taken.
      A reconsideration filed within 60 days still pauses withholding during review. That 60-day window
      is not the same clock as the 30 days above: a reconsideration is generally due within 60 days after
      you <em>receive</em> the notice, not 60 days from the date printed on it, though SSA can accept one
      filed later if you show good cause for the delay.</p>

      <p>The waiver itself has no deadline — you can request one at any time. But requesting it inside
      that first 30 days is what keeps money in your check while you wait for an answer, rather than
      having to get it back later if you win.</p>

      <blockquote class="pull">
        <p>The amount in the letter is fixed by the time it arrives. The calendar isn&rsquo;t: responding
        promptly can decide whether SSA starts withholding your benefit while a challenge or waiver
        request is still pending.</p>
      </blockquote>

""" + AD_INLINE + """
      <h2>What to actually do with the letter</h2>

""" + check([
        'The <strong>30-day</strong> collection-pause window runs from the date on the notice. The '
        '<strong>60-day</strong> reconsideration deadline runs from the date you receive it instead '
        '&mdash; two different clocks, not the same one.',
        'If you think the overpayment is <strong>wrong or the amount is off</strong>, file Form '
        '<strong>SSA-561</strong> (Request for Reconsideration).',
        'If you don&rsquo;t dispute it but <strong>can&rsquo;t afford the withholding</strong> or it '
        'wasn&rsquo;t your fault, file Form <strong>SSA-632</strong> (Request for Waiver).',
        'Reconsideration and waiver <strong>answer different questions</strong>, and SSA permits filing '
        'both at the same time.',
        'If your income comes from <strong>SSI</strong> rather than retirement, survivors or disability '
        'benefits, remember the 10% default rate applies to you, not the 50% Title II rate.',
        'You can also request a <strong>different recovery rate</strong> than SSA&rsquo;s default without '
        'disputing the overpayment at all, if the proposed withholding amount would cause a financial '
        'problem — whether it&rsquo;s approved depends on SSA&rsquo;s rules and your circumstances.',
    ]) + """
      <p>None of this is a reason to ignore a legitimate overpayment — it is a reason to open the letter
      the day it arrives rather than the week after, since the calendar inside it, not the balance, is
      what most people lose control of first.</p>
""",
    'sources': [
        ('SSA &mdash; What can I do if I&rsquo;m notified that I have an overpayment?',
         'https://www.ssa.gov/faqs/en/questions/KA-02345.html'),
        ('SSA &mdash; Resolve an overpayment',
         'https://www.ssa.gov/manage-benefits/resolve-overpayment'),
        ('SSA &mdash; Form SSA-632, Request for Waiver of Overpayment Recovery',
         'https://www.ssa.gov/forms/ssa-632.html'),
        ('SSA &mdash; Understanding SSI Overpayments',
         'https://www.ssa.gov/ssi/text-overpay-ussi.htm'),
        ('20 CFR 404.909 &mdash; How to request reconsideration',
         'https://www.ecfr.gov/current/title-20/chapter-III/part-404/subpart-J/subject-group-ECFRc7e1b6752e731c5/section-404.909'),
    ],
    'next': {'slug': 'cobra-medicare-trap',
             'title': 'The COBRA-to-Medicare trap',
             'blurb': 'Another deadline-driven rule with a permanent penalty for missing it.'},
}

# ------------------------------------------------------- COBRA/Medicare trap
ARTICLES11['cobra-medicare-trap'] = {
    'title': 'The COBRA-to-Medicare Trap &mdash; The Second Half Guide',
    'eyebrow': 'Facts &amp; thresholds',
    'h1': 'The COBRA-to-Medicare trap',
    'dek': 'COBRA can keep your health plan going after a job ends. It does not keep you safe from '
           'Medicare&rsquo;s late-enrollment penalty — and the clock most people think COBRA pauses is '
           'actually already running.',
    'meta': '6 minute read &middot; Verified against CMS, DOL and Medicare rules',
    'checked': CHECKED11,
    'body': """      <p>COBRA lets you keep the exact health plan you had at work after you leave a job, for up to 18
      months, if you pay the full premium yourself. For someone leaving work at 63 or 64, that can look
      like a bridge all the way to Medicare. The mistake it invites is assuming COBRA also bridges the
      Medicare enrollment clock. It does not.</p>

""" + facts('COBRA, briefly', [
        ('How long', 'Generally <strong>18 months</strong> after a qualifying event like job loss, for '
                     'employers with 20 or more workers.'),
        ('What it costs', 'The full premium — employee and employer share combined — plus up to a 2% '
                          'administrative fee. Often several times what was deducted from a paycheck.'),
        ('What you get', 'Generally the same group coverage active employees have. You cannot switch to a '
                         'different plan through COBRA, but if the employer changes its plan for active '
                         'employees — a new carrier, a different network, adjusted benefits — that change '
                         'applies to your COBRA coverage too.'),
        ('The election window', 'Generally <strong>60 days</strong> from losing coverage or from the '
                                'COBRA notice, whichever is later, to elect it.'),
    ]) + """
      <h2>Where it goes wrong at 65</h2>

""" + facts('The trap, precisely', [
        ('The key deadline: 8 months', 'If you&rsquo;re 65 or older when you stop working or your '
                                       'employer coverage ends, whichever happens first, you generally '
                                       'have <strong>8 months</strong> to sign up for Part B without a '
                                       'penalty. Choosing COBRA does not extend it.'),
        ('COBRA is not creditable coverage for Part B', 'Medicare does not treat COBRA as coverage based '
                                                         'on current employment, and does not count losing '
                                                         'COBRA as a qualifying event for a new Special '
                                                         'Enrollment Period. It does not delay or excuse '
                                                         'Medicare enrollment the way an active employer '
                                                         'plan does.'),
        ('The clock starts at job loss, not at COBRA&rsquo;s end', 'The 8-month window starts the day '
                                                                    'active employment (and the group '
                                                                    'health plan that came with it) '
                                                                    'actually ended — not when COBRA runs '
                                                                    'out, even if you elect COBRA '
                                                                    'immediately.'),
        ('The penalty is permanent', 'Miss the window while relying on COBRA and the Part B late-enrollment '
                                     'penalty — roughly 10% of the premium for each full 12-month period '
                                     'you could have enrolled but did not — applies for as long as you '
                                     'have Part B, which for most people is the rest of their life.'),
        ('Part D is treated differently', 'Some COBRA plans do include creditable drug coverage for Part D '
                                          'purposes, but this has to be confirmed with the plan directly — '
                                          'it is not automatic the way it is not automatic for Part B '
                                          'either.'),
    ]) + """
      <blockquote class="pull">
        <p>COBRA and an active employer plan can look identical from the inside — same card, same
        network, same premium structure minus the employer&rsquo;s share. Medicare does not see them the
        same way.</p>
      </blockquote>

""" + AD_INLINE + """
      <h2>What actually protects you</h2>

      <p>The safe route is enrolling in Medicare on the 8-month clock described above, regardless of what
      COBRA is doing. That clock is distinct from the seven-month Initial Enrollment Period centered on
      turning 65, covered in more detail in <a href="/medicare-enrollment">the Medicare enrollment
      deadline piece</a> on this site — the seven-month window is for people with no other coverage
      delaying them; the 8-month window described here is specifically for people who had active employer
      coverage and are enrolling after it ends. If you are still actively working at or after 65 with
      employer coverage, that active coverage is what opens the 8-month window once it ends — COBRA taken
      after that does not reopen or extend it.</p>

""" + check([
        'If you are turning 65 while on COBRA, <strong>enroll in Medicare on schedule anyway</strong>. '
        'Do not wait for COBRA to run out.',
        'Confirm directly with your COBRA plan administrator whether the drug coverage is '
        '<strong>creditable for Part D</strong> — do not assume it, either way.',
        'How Medicare affects COBRA depends on which coverage came first: Medicare warns that '
        '<strong>COBRA you already have will probably end</strong> once you enroll in Medicare '
        'afterward — confirm your plan&rsquo;s specific rule rather than assuming either way.',
        'If you are unsure whether your situation counts as &ldquo;active employment&rdquo; coverage versus '
        '<strong>COBRA continuation</strong>, that distinction is the one to get an SSA or SHIP counselor '
        'to confirm before assuming either way.',
        '<strong>COBRA does not postpone your Medigap Open Enrollment Period.</strong> That six-month <a '
        'href="/medigap-window">federal window</a> generally begins when you are 65 or older and enrolled '
        'in Part B, whether or not other coverage continues alongside it.',
    ]) + """
      <p>Eighteen months of COBRA feels like a plan. The Medicare clock underneath it runs on its own
      schedule regardless, and the penalty for guessing wrong about that does not go away once you
      notice it.</p>
""",
    'sources': [
        ('CMS &mdash; COBRA Continuation Coverage',
         'https://www.cms.gov/cciio/programs-and-initiatives/other-insurance-protections/cobra_fact_sheet'),
        ('U.S. Department of Labor &mdash; FAQs on COBRA Continuation Health Coverage for Workers',
         'https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/faqs/cobra-continuation-health-coverage-workers'),
        ('Medicare &mdash; Part B late enrollment penalty',
         'https://www.medicare.gov/basics/costs/medicare-costs/avoid-penalties'),
        ('Medicare &mdash; COBRA coverage',
         'https://www.medicare.gov/basics/get-started-with-medicare/medicare-basics/working-past-65/cobra-coverage'),
        ('Medicare &mdash; Special Enrollment Periods',
         'https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/joining-a-plan/special-enrollment-periods'),
    ],
    'next': {'slug': 'medicare-advantage-oep',
             'title': 'The other Medicare enrollment window, in January',
             'blurb': 'A second, narrower window that only opens after you are already on Medicare Advantage.'},
}

# --------------------------------------------------- Medicare Advantage OEP
ARTICLES11['medicare-advantage-oep'] = {
    'title': 'The Other Medicare Enrollment Window, in January &mdash; The Second Half Guide',
    'eyebrow': 'Facts &amp; thresholds',
    'h1': 'The other Medicare enrollment window, in January',
    'dek': 'Fall&rsquo;s Annual Enrollment Period isn&rsquo;t the only chance to change Medicare coverage. '
           'A second, narrower window opens every January &mdash; but only for people already on Medicare '
           'Advantage, and only once.',
    'meta': '6 minute read &middot; Checked against the sources listed below',
    'checked': '19 December 2026',
    'body': """      <p>Most of what gets said about changing Medicare coverage points to the fall — the <a
      href="/open-enrollment">Annual Enrollment Period</a>, October 15 through December 7. That is the big
      one, but it is not the only one. A second, considerably narrower window opens every January, and it
      is easy to confuse with the first.</p>

""" + facts('The two windows, side by side', [
        ('Annual Enrollment Period (AEP)', 'October 15 &ndash; December 7. Open to <strong>everyone on '
                                           'Medicare</strong>. Switch between Original Medicare and '
                                           'Medicare Advantage in either direction, change Advantage plans, '
                                           'change Part D plans.'),
        ('Medicare Advantage Open Enrollment Period (MA OEP)', 'January 1 &ndash; March 31. Open only to '
                                                                'people <strong>already enrolled in a '
                                                                'Medicare Advantage plan</strong> on '
                                                                'January 1.'),
        ('What MA OEP allows', 'One change: switch to a <strong>different Medicare Advantage plan</strong>, '
                               'or drop Advantage entirely and return to <strong>Original Medicare</strong> '
                               '(picking up a standalone Part D plan at the same time, if returning to '
                               'Original Medicare).'),
        ('What it does not allow', 'You cannot use MA OEP to switch <em>into</em> Medicare Advantage from '
                                   'Original Medicare, and you cannot use it to change a standalone Part D '
                                   'plan while staying on Original Medicare.'),
        ('One change only', 'Unlike AEP, which allows changing your mind more than once before it ends, '
                            'MA OEP permits a single plan change during the window.'),
        ('Not the only other window', 'AEP and MA OEP are the two recurring, calendar-based windows. '
                                      'Separate Special Enrollment Periods also exist for specific '
                                      'situations — moving, losing other coverage, a plan leaving your '
                                      'area, and others — and a newly-eligible Medicare Advantage enrollee '
                                      'gets a similar one-time trial window in their first three months.'),
    ]) + """
      <h2>Why the two get confused</h2>

      <p>Both are commonly called &ldquo;Medicare open enrollment&rdquo; in casual conversation, which is
      exactly the source of the confusion. AEP is the broad one, open to anyone with Medicare, that most
      marketing and most news coverage is actually about. MA OEP is a narrower do-over, specifically for
      people who used AEP (or any other window) to land on a Medicare Advantage plan and, within the first
      few months of the year, decide it isn&rsquo;t working for them.</p>

      <p>A common real scenario: someone switches to a new Medicare Advantage plan during AEP in the fall,
      the plan takes effect January 1, and within weeks they discover a doctor they need is out of network
      or a drug isn&rsquo;t covered the way they expected. MA OEP exists for exactly that — one more
      chance to correct course before locking in for the rest of the year.</p>

      <blockquote class="pull">
        <p>AEP is where most people make their decision. MA OEP is narrower and available only to people
        already on Medicare Advantage who want to make one more permitted change — whether they&rsquo;re
        correcting a plan that didn&rsquo;t work out or simply switching to a different one.</p>
      </blockquote>

""" + AD_INLINE + """
      <h2>Worth knowing</h2>

""" + check([
        'If you are on <strong>Original Medicare</strong> as of January 1, MA OEP does not apply to you '
        'at all — it only opens for existing Medicare Advantage enrollees.',
        'The change you make during MA OEP takes effect the <strong>first day of the month after</strong> '
        'the plan receives your request, not January 1 retroactively.',
        'If you return to Original Medicare during MA OEP, you can pick up a <strong>standalone Part D '
        'plan</strong> at the same time — this is one of the few times you can newly enroll in Part D '
        'outside AEP without a separate qualifying event.',
        'Returning to Original Medicare here does <strong>not</strong>, by itself, restart your <a '
        'href="/medigap-window">six-month Medigap Open Enrollment Period</a>. You may still have a '
        'guaranteed-issue right — including a federal trial right if this is your first year on Medicare '
        'Advantage — or protections under your state&rsquo;s own rules; those are separate from OEP and '
        'worth checking on their own terms.',
        'Outside those rights, Medicare says an insurer is allowed to deny you a policy if you do not meet '
        'its medical underwriting requirements, and that you may have to pay more. Your State Insurance '
        'Department can say what state law adds, and your State Health Insurance Assistance Program can '
        'walk through it with you. Check whether you can get a policy <strong>before</strong> you leave '
        'Advantage, not after.',
        'Because it is one change only, use it deliberately — this is not a second AEP to shop around in, '
        'it is a single correction.',
    ]) + """
      <h2>If you are on Original Medicare and missed 7 December</h2>

      <p>The January window does not cover you. To change before 15 October, you would need a Special
      Enrollment Period, and Medicare lists several. Moving gives you a window that
      runs for two full months after the move. Losing employer or union coverage gives you two full
      months after the month it ends.</p>

      <p>There is also a <strong>5-star Special Enrollment Period</strong>. If a Medicare Advantage plan,
      drug plan or Cost Plan with a 5-star rating is offered where you live, you can switch into it once
      between 8 December and 30 November of the following year. Medicare warns about one catch: moving
      from an Advantage plan with drug coverage into a 5-star plan without it can leave you with no drug
      coverage, and a late penalty later.</p>

      <h2>The drug coverage penalty that never goes away</h2>

      <p>Go <strong>63 days or more</strong> in a row without Part D or other creditable drug coverage
      after your first chance to enroll, and Medicare adds a penalty when you do join. It is 1% of the
      national base beneficiary premium for each month you went without, rounded to the nearest
      $0.10, and it lasts for as long as you have Medicare drug coverage.</p>

""" + facts('The Part D penalty, in numbers', [
        ('63 days', 'A gap this long or longer in creditable drug coverage triggers the penalty.'),
        ('$38.99', 'The national base beneficiary premium for 2026, the figure the penalty is worked out from.'),
        ('$41.33', 'The same figure for 2027. It is a benchmark for the penalty, not what any plan charges.'),
        ('$5.80 a month', 'Medicare&rsquo;s own example for 2027: a 14% penalty, after 14 months without coverage.'),
        ('Creditable coverage', 'Drug coverage from an employer, union or other source that is similar in '
                                'value to Part D. Coverage like that does not trigger the penalty.'),
        ('Extra Help', 'People who qualify for Extra Help generally do not owe the penalty.'),
    ]) + """
      <h2>Before you use the January window</h2>

""" + check([
        'Your doctors and hospitals, checked against the new plan&rsquo;s network.',
        'Every prescription, checked against the new plan&rsquo;s drug list, with its tier and any '
        'prior-authorization rule.',
        'Your pharmacy, and whether it is preferred or just in network.',
        'The costs that matter: premium, deductible, copays and the plan&rsquo;s out-of-pocket maximum.',
        'The date the change starts, which is the first of the month after the plan gets your request.',
    ]) + """
      <p>Medicare says it will never call you to sell you anything, and that it calls and asks for
      personal information only in limited situations. If someone phones offering to &ldquo;fix&rdquo;
      your enrollment, hang up and call 1-800-MEDICARE (1-800-633-4227) yourself. Your State Health
      Insurance Assistance Program also gives one-on-one help.</p>

      <p>Two windows, seven months apart, serving different purposes — one broad and available to
      everyone with Medicare, the other narrower and available only to people already on Medicare
      Advantage who want to make one permitted change. Confusing which one applies to you is the easiest
      way to miss both.</p>
""",
    'sources': [
        ('Medicare &mdash; Medicare &amp; You handbook (enrollment periods)',
         'https://www.medicare.gov/publications/10050-medicare-and-you.pdf'),
        ('Medicare &mdash; Medicare Plan Finder',
         'https://www.medicare.gov/plan-compare/'),
        ('Medicare &mdash; Understanding Medicare Advantage &amp; Medicare drug plan enrollment periods (March 2026)',
         'https://www.medicare.gov/publications/11219-Understanding-Medicare-Advantage-Medicare-Drug-Plan-Enrollment-Periods.pdf'),
        ('Medicare &mdash; Special Enrollment Periods',
         'https://www.medicare.gov/basics/get-started-with-medicare/get-more-coverage/joining-a-plan/special-enrollment-periods'),
        ('Medicare &mdash; Avoid late enrollment penalties',
         'https://www.medicare.gov/basics/costs/medicare-costs/avoid-penalties'),
        ('CMS &mdash; Medicare Part D 2027 national average monthly bid amount information (28 July 2026)',
         'https://www.cms.gov/newsroom/fact-sheets/medicare-part-d-2027-national-average-monthly-bid-amount-information'),
        ('State Health Insurance Assistance Programs (federally funded by the Administration for Community Living) &mdash; About SHIPs',
         'https://www.shiphelp.org/what-we-do/about-ships/'),
        ('Medicare &mdash; Get ready to buy a Medigap policy',
         'https://www.medicare.gov/health-drug-plans/medigap/ready-to-buy'),
        ('Medicare &mdash; Can I change my Medigap policy?',
         'https://www.medicare.gov/health-drug-plans/medigap/ready-to-buy/change-policies'),
        ('Medicare &mdash; Reporting Medicare fraud &amp; abuse',
         'https://www.medicare.gov/basics/reporting-medicare-fraud-and-abuse'),
    ],
    'next': {'slug': 'overpayment-clawback',
             'title': 'The Social Security overpayment letter, and the deadline inside it',
             'blurb': 'Another rule where the calendar, not the balance, decides the outcome.'},
}
