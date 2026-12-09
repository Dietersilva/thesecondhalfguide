#!/usr/bin/env python3
"""Thirty-second batch (6 December 2026): SNAP work rules for adults to age 64.

usda.gov, fns.usda.gov and state agency pages were not opened directly: verified per
CLAUDE.md section 2 by agreement across independent search results that cite the FNS
implementation memos (AARP, NCSL, Ballotpedia, state agency pages, FNS memo titles
and snippets). Deliberately omitted because only one source gave it or sources
conflicted: the full list of long-standing exemptions, state-by-state start dates,
the estimate of how many older adults lose benefits, the wage-equivalent route to
the 80 hours, and the exact length and type of the 36-month look-back."""

from build_articles import facts, check, AD_INLINE

ARTICLES32 = {}

CHECKED32 = '6 December 2026'

ARTICLES32['snap-work-requirements-55-64'] = {
    'title': 'SNAP Work Rules Now Reach Age 64: The 3-Month Limit &mdash; The Second Half Guide',
    'eyebrow': 'Facts &amp; thresholds',
    'h1': 'SNAP work rules now reach age 64: the three-month limit',
    'dek': 'A 2025 law raised the age for SNAP&rsquo;s time limit from 54 to 64 and narrowed the '
           'exemptions. What it requires, who is still exempt, and what to ask your state.',
    'meta': '6 minute read &middot; Checked against USDA implementation memos as cited by '
            'independent reporting and state agencies',
    'checked': CHECKED32,
    'recheck': {'due': '2027-01-05', 'why': 'Confirm USDA has not issued new exemption or waiver '
                'guidance and that the page still matches the FNS exemptions and waivers pages; '
                'states were phasing the rule in at different dates. Open the FNS pages directly '
                'if a browser session is available.'},
    'body': """      <p>SNAP, the food benefit program once called food stamps, has had a work rule for years. It
      used to stop at age 54. Since the One Big Beautiful Bill Act, signed on July 4, 2025, it reaches
      <strong>age 64</strong>. For the first time, an adult in their late fifties or early sixties who is
      not exempt can lose benefits after three months for not meeting it. States began applying the change
      at different dates, and many are applying it now.</p>

      <p>This page reports the federal rule. It does not tell any reader what to do, and the details a
      reader will actually face are set by the state SNAP office.</p>

""" + facts('The SNAP time limit, in numbers', [
        ('Ages 18 to 64', 'The adults the time limit now covers, up from 18 to 54. People 65 and older are '
                          'outside it.'),
        ('3 months', 'How long a person who does not meet the requirement can receive benefits within '
                     'a 36-month period.'),
        ('80 hours a month', 'The standard measure: about 20 hours a week of work, a work program or '
                             'volunteering, which can be combined.'),
        ('Under 14', 'The age of a child in the household that qualifies a caregiver for an exemption. '
                     'It used to be under 18.'),
        ('4 July 2025', 'The date the law took effect. States were given until about 1 November 2025 '
                        'to apply the exemption changes.'),
        ('10% unemployment', 'The level an area is generally reported to need before a state can ask '
                             'USDA for a waiver of the time limit.'),
    ]) + """
      <h2>Two different rules, and where the age limit applies</h2>

      <p>SNAP has more than one work rule, and the news often runs them together. The general work
      registration rules apply to adults up to age 59. The <strong>time limit</strong> is a separate rule
      for able-bodied adults without children in the home. It is the time limit that moved from 54 to
      64. A person aged 60 to 64 can therefore be subject to the three-month limit even though they are
      outside the general work rules. Some state pages describe the change in shorthand, and one state
      page says the age moved from 55 to 65, so the state&rsquo;s own notice is the document that
      controls.</p>

      <p>The age band matters because of where it sits. Ages 55 to 64 are the years before Medicare
      begins at 65, and for most people before Social Security reaches its full amount. It is also the band
      the Medicaid work requirement covers, so a reader in these years can meet two work rules at once.
      Anyone who turns 65 leaves both of them behind.</p>

      <h2>What counts toward the 80 hours</h2>

      <p>The measure is 80 hours a month, which federal rules treat as 20 hours a week averaged over the
      month. Work counts whether it is paid, unpaid or volunteer. A work program such as a SNAP
      employment and training program counts, as does workfare, in which a person works off the value of
      the benefit. Hours from different activities can be added together. A person who is
      working part of the month and volunteering the rest can reach the total.</p>

      <p>Meeting the requirement is not the same as being exempt. A person who meets it keeps benefits
      under the ordinary rules. A person who neither meets it nor is exempt receives benefits for three
      months and then loses them until they meet the requirement again, within the three-year window.</p>

      <blockquote class="pull">
        <p>The question is not how old you are. It is whether you are exempt, and whether your state can
        see the 80 hours.</p>
      </blockquote>

""" + AD_INLINE + """
      <h2>Who is exempt, and who lost an exemption</h2>

      <p>The exemptions that matter most to readers in this age range are reported consistently. A person
      who is <strong>pregnant</strong> is exempt. So is someone who is
      <strong>physically or mentally unfit</strong> for work, which a caseworker can decide from the
      person&rsquo;s situation or from a health professional&rsquo;s documentation, even if the person
      receives no disability benefit. A person living with a <strong>child under 14</strong> is exempt.
      Members of federally recognized tribes and certain other Native Americans are exempt under the
      new law. Anyone 65 or older is outside the rule.</p>

      <p>The law also took away three exemptions that earlier legislation had added. <strong>Veterans,
      people experiencing homelessness and former foster youth</strong> no longer qualify for an automatic
      exemption on those grounds alone. A veteran or a person without stable housing who is 58 may
      therefore face the time limit unless another exemption applies. The cutoff for children also
      tightened: a caregiver of a child aged 14 to 17, who was exempt before, is now subject to the limit.
      Other long-standing exemptions exist, and the list a state uses is the state&rsquo;s.</p>

      <h2>Why it is not the same everywhere</h2>

      <p>The time limit has long been waivable for areas with high unemployment. The new law narrows that
      room: reporting describes waivers as limited to areas with unemployment above 10 percent, with
      separate treatment for Alaska and Hawaii. States also began applying the age change at different
      times. Some started the three-month clock in the fall of 2025, others in early 2026, and some
      are still phasing in. Two readers of the same age with the same hours can therefore be at different
      points on the clock.</p>

      <p>It is also a different rule from the Medicaid work requirement, which starts in most states on
      January 1, 2027 for adults 19 to 64 and is covered on
      <a href="/medicaid-work-requirements">the Medicaid work requirements page</a>. A person can be
      subject to both, each with its own count of hours and its own notices.</p>

      <h2>What to check</h2>

""" + check([
        'Whether you are in the rule at all. It applies to able-bodied adults 18 to 64 without a child '
        'under 14 in the home. People 65 and older are not covered.',
        'Which exemption could apply to you, and what documents your state accepts for it. A health '
        'condition is judged by the state, so ask what it needs from a doctor.',
        'Your state&rsquo;s start date for the three-month clock. The notice from the SNAP office '
        'states the months counted.',
        'How hours are reported. Work, a work program and volunteering can be combined, and the state '
        'sets the paperwork.',
        'If you also have or expect Medicaid, read <a href="/medicaid-work-requirements">the Medicaid '
        'page</a> as well. The two rules count hours separately.',
    ]) + """
      <p>The reporting on this rule agrees on its shape and differs on details, and the details are
      where a reader&rsquo;s case is decided. A notice from the state SNAP office is the one document
      worth reading closely, and the office that sent it is the one to ask.</p>
""",
    'sources': [
        ('USDA Food and Nutrition Service &mdash; OBBB ABAWD exemptions implementation',
         'https://www.fns.usda.gov/snap/obbb-abawd-exemptions-implementation'),
        ('USDA Food and Nutrition Service &mdash; OBBB ABAWD waivers implementation',
         'https://www.fns.usda.gov/snap/obbb-abawd-waivers-implementation'),
        ('USDA Food and Nutrition Service &mdash; SNAP work requirements',
         'https://www.fns.usda.gov/snap/work-requirements'),
        ('USDA &mdash; SNAP OBBB time limit questions and answers (guidance document)',
         'https://www.usda.gov/sites/default/files/guidance-documents/fns.snap-obbbTimeLimitQAs1.pdf'),
        ('AARP &mdash; SNAP work requirements: what to know',
         'https://www.aarp.org/advocacy/snap-work-requirements-what-to-know/'),
        ('AARP &mdash; How to meet new SNAP work requirements',
         'https://www.aarp.org/advocacy/how-to-meet-snap-work-requirements/'),
        ('NCSL &mdash; 5 changes the Big Beautiful Bill is bringing to SNAP',
         'https://www.ncsl.org/resources/details/5-changes-the-beautiful-bill-is-bringing-to-snap'),
        ('Ballotpedia News &mdash; Budget reconciliation bill changes SNAP and Medicaid work requirements',
         'https://news.ballotpedia.org/2025/07/16/budget-reconciliation-bill-changes-snap-and-medicaid-work-requirements/'),
    ],
    'next': {'slug': 'medicaid-work-requirements',
             'title': 'Medicaid work requirements in 2027',
             'blurb': 'The second work rule, for adults 19 to 64, and what changed after the court ruling.'},
}
