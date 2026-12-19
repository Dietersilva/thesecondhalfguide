#!/usr/bin/env python3
"""Thirty-third batch (18 December 2026): the 2025 law's change to who is eligible for
Medicare (citizenship and immigration status), SSA's November 2026 notices to current
enrollees, and the 1 February 2027 date.

ssa.gov, cms.gov and kff.org were not opened directly: verified per CLAUDE.md section 2 by
agreement across independent search results that cite SSA's 10 November 2026 notice to
advocates and CMS's final rule (KFF, Center for Medicare Advocacy, Medicare Rights Center,
Newsweek, an Alaska Dispatch News wire copy). Deliberately omitted because conflicting or
single-source: any residency-length condition for green-card holders, the exact mailing
dates of the formal termination notices, the rule's own effective date, appeal deadlines,
and an earlier KFF FAQ's 'no later than 4 January 2027' date, which later sources
supersede.

Rechecked 19 December 2026: SSA's notice to advocates and SSA's 'Changes to Medicare
Eligibility' page were opened directly in a browser. They confirm the four groups, coverage
generally in effect through 31 January 2027 and ending 1 February 2027, that Social Security
benefits are not affected, a written appeal within 60 days of the decision letter, the
dedicated phone lines, and the ways to send documents. The 300,000 figure is still KFF's
reporting only, so it is attributed; the 32,000 actuarial estimate was dropped as
single-source and unexplained."""

from build_articles import facts, check, AD_INLINE

ARTICLES33 = {}

CHECKED33 = '19 December 2026'

ARTICLES33['medicare-immigration-status-2027'] = {
    'title': 'Medicare Eligibility and Immigration Status: Coverage May End 1 February 2027 &mdash; The Second Half Guide',
    'eyebrow': 'Facts &amp; thresholds',
    'h1': 'Some lawfully present immigrants lose Medicare on 1 February 2027',
    'dek': 'A 2025 law narrowed who is eligible for Medicare, and current enrollees SSA cannot confirm are '
           'getting notices. Who still qualifies, what the notice says, the appeal window and the dates.',
    'meta': '6 minute read &middot; Checked against the sources listed below',
    'checked': CHECKED33,
    'recheck': {'due': '2027-01-15', 'why': 'Confirm the 1 February 2027 termination date still holds, that '
                'formal termination notices went out in late December, and whether SSA or CMS has published '
                'a count, an extension or new guidance. Open the SSA and CMS pages directly if a browser '
                'session is available.'},
    'body': """      <p>Medicare eligibility used to depend mainly on age, work history and, for people who were not
      born here, on lawful presence. A law signed in July 2025 changed that. Starting in 2027, Medicare is
      limited to a defined list of citizenship and immigration categories, and some people who have been
      enrolled for years are being told their coverage may end on <strong>1 February 2027</strong>.</p>

      <p>This page reports the rule and the dates. It does not tell any reader what to do, and anyone who
      receives a notice should read it closely, because the deadline in it is the one that applies.</p>

""" + facts('Medicare and immigration status, in brief', [
        ('Who stays eligible', 'U.S. citizens and nationals, lawful permanent residents (green-card holders), '
                               'Cuban and Haitian entrants, and people living in the U.S. under the Compacts '
                               'of Free Association.'),
        ('Who loses eligibility', 'Lawfully present immigrants whose status is not one of those four, such '
                                  'as refugees, asylees or people with Temporary Protected Status who have not '
                                  'become permanent residents.'),
        ('Social Security', 'Not affected. SSA says the law makes no change to Social Security benefit '
                            'eligibility or payments.'),
        ('About 300,000', 'Current enrollees sent a notice in November 2026, as reported by KFF. SSA has '
                          'not published a count.'),
        ('10 November 2026', 'The date of SSA&rsquo;s notice to advocates saying it would begin applying the '
                             'new rules that week.'),
        ('1 February 2027', 'The date coverage may end for a current enrollee who has not established '
                            'eligibility within the timeframe in the notice. Until then, SSA says, coverage '
                            'generally stays in effect through 31 January 2027.'),
        ('60 days', 'The time SSA gives to appeal in writing after you receive a decision letter.'),
    ]) + """
      <h2>What the law changed</h2>

      <p>The law is the 2025 budget law, Public Law 119-21. For Medicare, it limits eligibility to four
      groups: U.S. citizens and nationals, lawful permanent residents, Cuban and Haitian entrants, and people
      residing in the U.S. under the Compacts of Free Association. The reporting describes the change as
      one of eligibility categories: what changed is which immigration statuses qualify a person at all,
      and it does not describe the other Medicare rules as changed.</p>

      <p>That leaves out several groups who were lawfully present and eligible before: refugees, asylees,
      people with Temporary Protected Status and some others. For a person in one of those groups who
      became eligible for Medicare through age or disability and has been enrolled for years, the change is
      not about a new application. It is about an existing enrollment that the agency is now reviewing.</p>

      <h2>What SSA has done so far</h2>

      <p>On 10 November 2026, SSA told advocacy groups that it would begin applying the new rules that week
      and would notify current beneficiaries that their Medicare coverage may end on 1 February 2027 unless
      they establish eligibility within the applicable timeframe. Reporting on CMS&rsquo;s final rule says SSA
      sent notices to about 300,000 enrollees in November. SSA&rsquo;s own pages give no count.
      A notice is a warning that SSA&rsquo;s records do not show a qualifying status. It does not by
      itself mean the person has none.</p>

      <h2>The timeline, in order</h2>

      <p>The change was signed into law in July 2025. By September 2026, advocacy groups were warning that
      thousands of enrollees were scheduled to lose coverage in the new year, and CMS has issued a final
      rule to carry out the law. SSA&rsquo;s notice to advocates is dated 10 November. The first warning
      letters went to enrollees that month. Formal termination notices are reported for late December, and
      the end date for those who have not established eligibility is 1 February 2027. Each step has its own
      notice, and the date that counts for any one person is the one printed on theirs.</p>

      <p>A November notice is a warning, not the final decision. An advocacy group&rsquo;s explainer says
      that formal termination notices are to be issued in late December 2026, with coverage ending on
      1 February 2027 for those who still have not established eligibility. SSA&rsquo;s own page says a person whose
      Medicare is ended or denied can appeal, in writing, within <strong>60 days</strong> of receiving the
      decision letter, using SSA&rsquo;s online non-medical appeal form or form SSA-561. The mailing dates
      are not published, so the letter a person receives is the one document that sets their dates.</p>

      <blockquote class="pull">
        <p>A notice is not a termination. It starts a clock, and the notice itself says how long it
        runs.</p>
      </blockquote>

""" + AD_INLINE + """
      <h2>Who is and is not affected</h2>

      <p>Most Medicare enrollees are not touched by this. A citizen, a national, a green-card holder, a Cuban
      or Haitian entrant or a person living under a Compact of Free Association keeps eligibility on this
      ground. The notices went to current enrollees whose records did not show one of those statuses. A
      person who received one may be in a category that no longer qualifies, or may be in a qualifying
      category that SSA&rsquo;s records do not show. Those two situations can lead to very different
      results.</p>

      <p>The people affected are older by definition, since Medicare eligibility starts at 65 for most
      people, or earlier with a disability. That is why the dates matter here, and why the 1 February 2027
      date is described as the date coverage <em>may</em> end, not the date it will. A gap in Medicare
      coverage is not the same as a gap in paperwork, and the notice is the document that says which one a
      person faces.</p>

      <h2>Where to ask</h2>

      <p>Social Security handles the status information behind the notices, and it has set up a
      separate line for them: <strong>1-844-507-7131</strong> in the U.S., 855-522-6939 from outside the
      U.S., and TTY 1-800-325-0778. SSA asks callers to mention the letter. Documents can be uploaded
      through a my Social Security account, using &ldquo;Upload Documents,&rdquo; or taken to a local
      Social Security office. The 1-800-MEDICARE line (1-800-633-4227) answers questions about coverage and claims. Free counseling from
      the State Health Insurance Assistance Program is available in every state, and the Medicare Rights Center
      and Justice in Aging have published explainers on the change. This page does not rank them. It points
      to where the information is.</p>

      <h2>What to check</h2>

""" + check([
        'Whether you got a letter from Social Security about your Medicare. If you did, the date and the '
        'timeframe in it are the ones that apply.',
        'Which status SSA has on record for you. A qualifying status that is missing from the record is a '
        'different problem from a status that no longer qualifies. SSA lists the kind of proof it may ask '
        'for: a U.S. passport or Certificate of Naturalization, or a Permanent Resident Card (I-551), an '
        'I-94 or an Employment Authorization Document (I-766).',
        'The date of any formal termination notice. An appeal has to reach SSA in writing within 60 days '
        'of receiving it.',
        'Whether you have, or could get, other coverage if Medicare ends, and when that coverage would start. '
        'See <a href="/medicare-savings">the Medicare Savings Programs page</a> and '
        '<a href="/aca-unauthorized-enrollment">the Marketplace page</a> for what else exists. SSA itself '
        'points to state social services offices, a working spouse&rsquo;s or your own workplace plan, and '
        'community health centers.',
    ]) + """
      <p>The date is firm on SSA&rsquo;s own page. What happens to an individual before it is not, and the part
      that matters most is in the notice that person holds.</p>
""",
    'sources': [
        ('Social Security Administration &mdash; Changes to Medicare Eligibility Requirements (notice to advocates, 10 November 2026)',
         'https://www.ssa.gov/news/en/advocates/2026-11-10.html'),
        ('Social Security Administration &mdash; Changes to Medicare Eligibility',
         'https://www.ssa.gov/benefits/medicare/eligibility/'),
        ('KFF &mdash; 300,000 Medicare beneficiaries face loss of coverage under new citizenship and immigration status requirements',
         'https://kff.org/medicare/300000-medicare-beneficiaries-face-loss-of-coverage-under-new-citizenship-and-immigration-status-requirements/'),
        ('Center for Medicare Advocacy &mdash; CMS releases final rule: some immigrants will lose Medicare in 2027',
         'https://medicareadvocacy.org/cms-releases-final-rule-some-immigrants-will-lose-medicare-in-2027/'),
        ('Medicare Rights Center &mdash; Thousands of immigrants scheduled to lose Medicare coverage in the new year',
         'https://www.medicarerights.org/medicare-watch/2026/09/17/thousands-of-immigrants-scheduled-to-lose-medicare-coverage-in-the-new-year'),
        ('Justice in Aging &mdash; Older immigrants and Medicare',
         'https://justiceinaging.org/older-immigrants-and-medicare/'),
        ('Newsweek &mdash; Medicare loss deadline approaches for affected immigrants',
         'https://newsweek.com/32000-lose-medicare-2027-deadline-approaches-12705589'),
        ('Alaska Dispatch News &mdash; 300,000 legal immigrants told they are losing Medicare coverage',
         'https://www.adn.com/nation-world/2026/11/25/300000-legal-immigrants-told-theyre-losing-medicare-coverage/'),
    ],
    'next': {'slug': 'medicare-savings',
             'title': 'The Medicare help millions qualify for and never claim',
             'blurb': 'Four Medicare Savings Programs and Extra Help, and the income limits most people overestimate.'},
}
