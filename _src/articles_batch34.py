#!/usr/bin/env python3
"""Thirty-fourth batch (19 December 2026): the two Dec 15 holiday drafts that were not already
covered by a live page, rewritten after the 18 December editorial audit held them.

  holiday-gift-card-delivery-scams  AARP's November 2026 holiday scams research, read on AARP's
                                    own page (methodology included), plus FTC consumer alerts.
  holiday-flying                    The FAA's 18 December 2026 holiday release, TSA's own pages
                                    on ID, ConfirmID, TSA Cares and medical items.

Every figure was read on the issuing organization's full page, not a search snippet:
aarp.org and tsa.gov in a real browser (both refuse the cloud browser), consumer.ftc.gov and
faa.gov by full-page fetch. Left out because no primary page supports them: any 2026 TSA
winter passenger forecast (TSA had published none as of 19 December 2026), third-party crowd
forecasts, the exact AARP question wording (AARP publishes only summary wording), and any
breakdown of the AARP figures by age (none is published).

The other two Dec 15 drafts (RMD deadline, missed Medicare open enrollment) duplicated live
pages, so their verified material went into /rmd-deadline and /medicare-advantage-oep
instead of new pages. The Christmas Bird Count already has /christmas-bird-count."""

from build_articles import facts, check, AD_INLINE

ARTICLES34 = {}

CHECKED34 = '19 December 2026'

ARTICLES34['holiday-gift-card-delivery-scams'] = {
    'title': 'Holiday Gift Card and Delivery Text Scams: What AARP Found &mdash; The Second Half Guide',
    'eyebrow': 'Scams &amp; fraud',
    'h1': 'The gift card that was empty, and the delivery text that wasn&rsquo;t',
    'dek': 'AARP&rsquo;s 2026 holiday research found that 35% of adults have given or received a gift card '
           'with no money on it, and 47% have had a fake shipping message. What the numbers measure, and '
           'what the FTC says to do.',
    'meta': '6 minute read &middot; Checked against the sources listed below',
    'checked': CHECKED34,
    'recheck': {'due': '2027-11-15', 'why': 'AARP publishes holiday scam research each November. Replace '
                'the 2026 figures with the new release, read on AARP&rsquo;s own page with its '
                'methodology, and recheck the FTC alerts and the AARP helpline hours.'},
    'body': """      <p>The two holiday scams that reach the most people are not clever. One drains a gift card
      before the person you gave it to ever uses it. The other is a text about a package that has a
      problem, and a link to fix it. Neither needs you to make a mistake in the moment you think you are
      being careful. They work in the moments you are not thinking about fraud at all: in a checkout line,
      or glancing at a phone between other things.</p>

      <p>AARP published new research on both in November. The figures are worth having, and so is a clear
      sense of what they do and do not measure.</p>

""" + facts('AARP&rsquo;s 2026 holiday scam research, in numbers', [
        ('84%', 'Adults who say they have been <strong>targeted by or experienced</strong> at least one '
                'common type of fraud. Targeted is not the same as losing money.'),
        ('47%', 'Adults who have received a fraudulent message claiming a problem with a shipment.'),
        ('35%', 'Adults who have given or received a gift card that had no funds available.'),
        ('31%', 'Adults who have received a donation request that appeared fake or suspicious.'),
        ('30%', 'Adults who have experienced package theft.'),
        ('71%', 'Adults planning to buy gift cards this holiday season.'),
        ('1,801', 'U.S. adults 18 and older, who use the internet and shop during the holidays, surveyed '
                  'by phone and online between 22 June and 3 July 2026.'),
    ]) + """
      <h2>What the survey measures</h2>

      <p>It is a survey of all adults who shop online and over the holidays, not of people over 55. AARP
      has not published the figures by age, so nothing here says older shoppers are hit more or less often
      than anyone else. The questions also ask whether something has ever happened to you, not whether it
      happened this year.</p>

      <p>The headline 84% is the one most often misquoted. AARP&rsquo;s wording is &ldquo;targeted by or
      experienced,&rdquo; which counts a scam text you deleted the same way as money you lost. That makes it
      a measure of how common the attempts are, which is useful in its own way: the attempt is close to
      universal, so the habits below are worth having whoever you are.</p>

      <h2>Gift cards: the problem starts before you buy</h2>

      <p>The empty-card scam usually does not involve the buyer at all. The FTC describes how it works:
      thieves get the card number and PIN while the card is still on the rack, often by peeling off the
      protective sticker or scratching the back and covering it up again. When you pay, the card is
      loaded, and they spend the balance before the person you gave it to can.</p>

""" + check([
        'Look at the back before you buy. If the PIN area is scratched or a sticker looks removed or '
        'replaced, the FTC says to tell a cashier or manager.',
        'If one card on a rack looks tampered with, the FTC suggests trying a different store, since '
        'thieves often work through a whole batch.',
        'Keep a copy of the card and the store receipt. The FTC says they are what you need to report a '
        'card that turns out to be empty.',
        'Nobody legitimate asks to be paid in gift cards. The FTC is blunt about it: only scammers tell '
        'you to buy a gift card to pay them.',
    ]) + """
""" + AD_INLINE + """
      <h2>The delivery text</h2>

      <p>Nearly half of adults in AARP&rsquo;s survey have had one: a message saying a package cannot be
      delivered, an address needs confirming, or a small fee is due, with a link. The FTC&rsquo;s advice
      is simple and has not changed. Do not click the link and do not reply with any information. If you
      are expecting something, check its status through the retailer or account you ordered it from, not
      through anything in the message.</p>

      <p>To report the text, use the report option in your phone&rsquo;s messaging app, or forward the
      message to <strong>7726</strong> (the digits spell SPAM), which reports it to your mobile
      carrier.</p>

      <h2>Charity requests and payments</h2>

      <p>The holidays are when people give, and 31% of adults in the survey have had a donation request
      that looked fake or suspicious. AARP also found that 62% do not consistently look into an
      organization before giving. Looking a charity up yourself, by typing its name into a search rather
      than using the link in a message, takes a minute.</p>

      <p>How you pay matters as well. Seven in ten adults in the survey plan to use a credit card for
      holiday shopping, but only 59% correctly identified credit cards as the safest way to pay online,
      by AARP&rsquo;s measure. Three in four used a peer-to-peer app such as Zelle, Venmo or Cash App in the
      past year, and AARP notes that many people are unsure what protection each payment method gives.</p>

      <blockquote class="pull">
        <p>A drained gift card is reported to the company that issued it, and the sooner the better. The
        receipt is what makes the report possible.</p>
      </blockquote>

      <h2>If it has already happened</h2>

      <p>For a gift card, the FTC says to report it to the gift card company right away, whenever the
      scam happened, and to have the card and the store receipt to hand. Some companies give money back.
      Then report it to the FTC at <a href="https://reportfraud.ftc.gov/">ReportFraud.ftc.gov</a>.</p>

      <p>If you paid a fake delivery fee or a fake charity with a credit or debit card, call the number on
      the back of the card. Card issuers have their own dispute processes and their own deadlines.</p>

      <p>AARP runs the Fraud Watch Network helpline at <strong>877-908-3360</strong>, Monday to Friday,
      8 a.m. to 8 p.m. Eastern. AARP says it offers guidance and support, not investigation or recovery of
      money. More numbers worth keeping are on <a href="/numbers">the printable numbers page</a>, and the
      habit underneath all of these scams is on <a href="/five-minute-rule">the five-minute rule
      page</a>.</p>

      <h2>What to keep in mind</h2>

""" + check([
        'AARP&rsquo;s 84% means targeted by <em>or</em> experienced fraud, among all adults who shop online '
        'and over the holidays. It is not a loss rate, and it is not a figure about older adults.',
        'Check the back of a gift card before you buy it, and keep the receipt.',
        'Do not use the link in a delivery text. Check the order through the retailer, and forward the '
        'text to 7726.',
        'An empty gift card goes to the card company first, then to ReportFraud.ftc.gov.',
    ]),
    'sources': [
        ('AARP Research &mdash; Unwrapping the Truth: Holiday Shopping Scams (11 November 2026), with methodology',
         'https://www.aarp.org/pri/topics/work-finances-retirement/fraud-consumer-protection/holiday-shopping-scams-2026/'),
        ('AARP &mdash; Fraud Watch Network helpline',
         'https://www.aarp.org/money/scams-fraud/helpline/'),
        ('FTC &mdash; Check out gift cards before you buy them',
         'https://consumer.ftc.gov/consumer-alerts/2024/12/check-out-gift-cards-you-buy-them'),
        ('FTC &mdash; Only scammers tell you to buy a gift card to pay them',
         'https://consumer.ftc.gov/consumer-alerts/2024/10/only-scammers-tell-you-buy-gift-card-pay-them'),
        ('FTC &mdash; Think that text message is from USPS? It could be a scam',
         'https://consumer.ftc.gov/consumer-alerts/2025/04/think-text-message-usps-it-could-be-scam'),
        ('FTC &mdash; ReportFraud.ftc.gov', 'https://reportfraud.ftc.gov/'),
    ],
    'next': {'slug': 'five-minute-rule',
             'title': 'The five-minute rule: why scammers need you to act right now',
             'blurb': 'Most fraud is an attack on decision time. One boring habit beats memorizing every scam.'},
}

ARTICLES34['holiday-flying'] = {
    'title': 'Flying Over the Holidays: The Busiest Day, the ID Rules and the Help to Ask For &mdash; The Second Half Guide',
    'eyebrow': 'Travel &amp; rules',
    'h1': 'Flying over the holidays: the busiest day, the ID rules, and the help to ask for',
    'dek': 'The FAA expects more than 305,000 flights over the holiday week, with nearly 50,000 on '
           'Wednesday 23 December. What TSA accepts as ID, what the $45 backup costs, and how to arrange '
           'help at the checkpoint.',
    'meta': '6 minute read &middot; Domestic flights &middot; Checked against the sources listed below',
    'checked': CHECKED34,
    'recheck': {'due': '2027-11-20', 'why': 'Replace the FAA figures with the 2027 holiday release, check '
                'whether TSA published a winter forecast, and recheck the ID list, ConfirmID terms and '
                'the TSA Cares number on tsa.gov.'},
    'body': """      <p>Holiday flying is not harder than flying at any other time. It is the same trip with less
      slack in it: fuller flights, longer lines, and weather that can move a whole day&rsquo;s schedule.
      The things that turn a busy day into a missed flight are mostly settled before you leave home, and
      most of them are about one document and one phone call.</p>

""" + facts('Holiday flying, in numbers', [
        ('305,000+', 'Flights the FAA forecast over its seven-day holiday period, in a release dated '
                     '18 December 2026. These are flights, not passengers.'),
        ('Wed 23 December', 'The FAA&rsquo;s expected busiest day, with nearly 50,000 flights.'),
        ('$45', 'TSA ConfirmID, the optional fee for an adult without an accepted ID. Non-refundable, '
                'paid only on Pay.gov, good for 10 days.'),
        ('2 years', 'How long after expiration TSA currently accepts an ID from its list.'),
        ('(855) 787-2227', 'TSA Cares, for help with screening. TSA asks you to call 72 hours before you '
                           'travel.'),
        ('Under 18', 'Children do not need ID from TSA for domestic flights. Airlines may have their own '
                     'rules.'),
    ]) + """
      <p>TSA had not published a passenger forecast for the winter holidays when this was written. Its
      most recent figures were for Thanksgiving, when it screened about 17.8 million travelers between
      24 and 30 November, more than the 17.6 million it had projected. Any number you see for
      Christmas crowds at the checkpoint is someone else&rsquo;s estimate.</p>

      <h2>The document that decides the day</h2>

      <p>Since 7 May 2025, a state license without the REAL ID star is not accepted at a TSA checkpoint.
      Plenty of other documents are. TSA&rsquo;s list includes a U.S. passport or passport card, a DHS
      trusted-traveler card such as Global Entry, a state Enhanced Driver&rsquo;s License, a permanent
      resident card and a U.S. Department of War (military) ID. Two rules on that page are worth
      knowing:</p>

""" + check([
        'TSA currently accepts an ID from its list for up to <strong>two years after it expires</strong>. '
        'A passport that lapsed last year still works for a domestic flight.',
        'A <strong>temporary driver&rsquo;s license</strong>, the paper one issued while the new card is in '
        'the mail, is not acceptable on its own.',
    ]) + """
      <p>A phone can now stand in for the card in some places. TSA accepts certain mobile driver&rsquo;s
      licenses from states it has approved, as long as the license behind it is a REAL ID or Enhanced
      license, and it is testing several digital IDs held in phone wallets. TSA&rsquo;s page lists which
      states and which wallets. A phone is also a single point of failure on a long travel day, so the
      physical card is worth carrying too.</p>

      <p>TSA&rsquo;s page closes with the sentence that matters most: if your identity cannot be verified,
      you will not be allowed into the screening checkpoint. It also says the list can change without
      notice, and asks travelers to check it again before each trip.</p>

      <p>If you have none of the documents on TSA&rsquo;s list, TSA ConfirmID is the fallback. You pay <strong>$45</strong> on Pay.gov,
      reached through TSA&rsquo;s own ConfirmID page, before you go. The payment is valid for 10 days from
      the travel start date you enter, so a return flight more than ten days later means paying again. TSA
      says the fee is non-refundable under any circumstance and that it cannot guarantee it will verify
      your identity. Someone else can pay for you, as long as your legal name is entered correctly. The
      details are on <a href="/tsa-confirmid-fee">the ConfirmID page</a>. Type the TSA address yourself
      rather than following a link in a text or a search ad.</p>

""" + AD_INLINE + """
      <h2>Two kinds of help, from two different places</h2>

      <p>People often treat airport help as one thing. It is two.</p>

      <p><strong>Help at the security checkpoint comes from TSA.</strong> TSA Cares is its helpline for
      travelers with disabilities, medical conditions and other circumstances that make screening harder.
      Call <strong>(855) 787-2227</strong>, or use its online form, about 72 hours before you fly, with
      questions about what screening will involve. If you are already inside that window, call anyway, and
      tell the officer at the checkpoint what you need before screening starts.</p>

      <p><strong>Help getting through the airport comes from the airline.</strong> A wheelchair from the
      curb to the gate, an escort between connecting flights, or help boarding is arranged with the
      airline, not with TSA. Under the Department of Transportation&rsquo;s rules the airline cannot charge
      for help the rules require. DOT suggests telling the airline what you need when you book, then
      telling airline staff when you arrive, because otherwise they will not know you are the person who
      asked. <a href="/airport-help">The airport help page</a> covers what you are entitled to.</p>

      <h2>Medications, devices and gifts</h2>

      <p>TSA allows medically necessary liquids, gels and aerosols in larger amounts than the usual
      3.4-ounce limit, in reasonable quantities for the trip, as long as you declare them at the
      checkpoint. It recommends, but does not require, that medications be labeled. Keeping them in their
      original containers is a sensible habit rather than a TSA rule. On an international trip, the
      destination country&rsquo;s rules on medicines apply as well. Pack enough for a day or two of delays, in your carry-on. More is on <a
      href="/travel-medications">the medications page</a>.</p>

      <p>The FAA&rsquo;s holiday release singles out one thing about gifts: anything with lithium batteries
      goes in your carry-on, and spare lithium batteries must never go in checked baggage. That covers
      the tablet, the electric toothbrush and the power bank for a grandchild&rsquo;s game.</p>

      <blockquote class="pull">
        <p>The checkpoint is TSA&rsquo;s. The wheelchair is the airline&rsquo;s. Ask each for its own part,
        and ask before the day.</p>
      </blockquote>

      <h2>On the day</h2>

      <p>Winter weather is the variable nobody controls. The FAA&rsquo;s advice is to check your
      airline&rsquo;s flight status before you leave for the airport. On a day with nearly 50,000 flights,
      one storm moves a lot of them.</p>

      <h2>What to check before you leave</h2>

""" + check([
        'Your ID against TSA&rsquo;s list. An expired one within two years works; a temporary paper license '
        'does not.',
        'If you have no accepted ID, whether 10 days covers your return before paying the $45.',
        'A call to TSA Cares at (855) 787-2227, about 72 hours ahead, if screening needs special handling.',
        'A request to the airline for a wheelchair or escort, made when you book or as soon as you can.',
        'Medications in your carry-on, with a few extra days&rsquo; supply, and anything with lithium '
        'batteries out of the checked bag.',
        'Your flight&rsquo;s status, from the airline, before you leave home.',
    ]),
    'sources': [
        ('FAA &mdash; Busiest holiday air travel season (18 December 2026)',
         'https://www.faa.gov/newsroom/trumps-transportation-secretary-sean-p-duffy-highlights-busiest-holiday-air-travel-season'),
        ('TSA &mdash; Acceptable identification at the TSA checkpoint',
         'https://www.tsa.gov/travel/security-screening/identification'),
        ('TSA &mdash; TSA ConfirmID', 'https://www.tsa.gov/tsaconfirm-id'),
        ('U.S. Department of Transportation &mdash; Wheelchair and guided assistance',
         'https://www.transportation.gov/individuals/aviation-consumer-protection/wheelchair-and-guided-assistance'),
        ('eCFR &mdash; 14 CFR 382.31, no charges for required accommodations',
         'https://www.ecfr.gov/current/title-14/chapter-II/subchapter-D/part-382/subpart-B/section-382.31'),
        ('TSA &mdash; TSA Cares: special assistance during screening',
         'https://www.tsa.gov/travel/frequently-asked-questions/i-need-special-assistance-during-screening-whom-can-i-contact'),
        ('TSA &mdash; What can I bring? Medical',
         'https://www.tsa.gov/travel/security-screening/whatcanibring/medical'),
        ('TSA &mdash; Press releases (Thanksgiving 2026 figures, 30 November 2026)',
         'https://www.tsa.gov/news/press/releases'),
    ],
    'next': {'slug': 'airport-help',
             'title': 'The airport help you&rsquo;re entitled to, and nobody mentions',
             'blurb': 'Wheelchairs, escorts through the terminal and help through security, all free and yours by law.'},
}
