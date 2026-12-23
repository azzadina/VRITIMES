"""Batch 2027-01 — shared English concepts for MY / PH / SG / AU, localised via `loc`.
loc keys: cc, uk, li_market, nv_weak, nv_strong, lead_bad, lead_good, kit_local, peso_ex, fund_head, partner_head, launch_head,
          promo_tag, promo_hook, promo_line, promo_li, promo_fb, w3_li_market"""


def sp(loc, uk, us):
    return uk if loc['uk'] else us


def shared(loc):
    cc = loc['cc']; cl = cc.lower()
    org = sp(loc, 'organisation', 'organization')
    P = {}

    # ── W1Tue EDU carousel: news values ────────────────────────────────────
    P['W1Tue'] = dict(slot='W1Tue', pillar='EDU', format='carousel', slug='news-values-why-editors-pick-stories',
     title='Why editors pick some stories: 15 news values, tested', cta='Save and check your next story against it', src=['HN'], tags=['#NewsValues', '#PRtips'],
     slides=[
      dict(t='cover', tag='press release 101', title='why editors pick *some* stories and skip yours', sub='15 news values, tested'),
      dict(t='point', n='711', title='stories, *read one by one*', body='Journalism researchers Tony Harcup and Deirdre O\'Neill coded 711 stories from UK national papers. Their conclusion: a story must generally satisfy **one and preferably more** of 15 news values.', src='Harcup & O\'Neill, Journalism Studies (2017)'),
      dict(t='stat', big='#2', label='*surprise* came second', body='Bad news ranked first (442 stories). Surprise was second (345). Good news, the type most company announcements are, ranked only 9th (137).', src='Harcup & O\'Neill, Journalism Studies (2017)'),
      dict(t='list', title='6 values a business can *actually use*', items=['**Exclusivity**: data or access no one else has', '**Surprise**: a contrast or something unusual', '**Magnitude**: how many people it affects', '**Relevance**: why this audience should care', '**Audio-visuals**: a photo or chart worth running', '**Follow-up**: a link to a story already in the news']),
      dict(t='compare', title='same news, *different odds*', left=dict(h='one value (good news)', items=[loc['nv_weak']]), right=dict(h='three values', items=[loc['nv_strong']])),
      dict(t='point', title='good news needs a *second engine*', body='"We launched" is good news, and good news alone sits near the bottom of the list. Pair it with a number (magnitude), a local angle (relevance) or a finding nobody expected (surprise).'),
      dict(t='cta', title='before you send: which *2 values* does it hit?', items=['Circle them in your draft', 'If only one, add data or a local angle', 'Lead with the strongest one'], sources=['Harcup & O\'Neill, Journalism Studies (2017)']),
     ],
     cap=dict(
      hook='Why do editors pick some stories and skip yours? Researchers tested it on 711 stories. 📰',
      lines=['Harcup & O\'Neill (Journalism Studies) found stories generally need one, and preferably more, of 15 news values.', '', 'The surprising bit: good news ranked 9th. Bad news was 1st, surprise 2nd.', '', '6 values businesses can use:', '• Exclusivity (your own data)', '• Surprise (contrast, the unusual)', '• Magnitude (how many people)', '• Relevance (why this audience cares)', '• Audio-visuals (a photo worth running)', '• Follow-up (tie to a story already in the news)'],
      li_hook='Most company announcements are "good news". In a study of 711 news stories, good news ranked 9th of 10.\nThat explains a lot of unanswered pitches.',
      li_body=['Tony Harcup and Deirdre O\'Neill (Journalism Studies, 2017) coded 711 stories from UK national papers. They concluded a story must generally satisfy one and preferably more of 15 news values. Coding against their earlier list, bad news came first (442 stories), surprise second (345) and good news ninth (137).', f'For {loc["li_market"]} businesses that doesn\'t mean manufacturing drama. It means giving a good-news story a second engine:'],
      li_points=['Exclusivity: original data or first access for one outlet.', 'Surprise: a contrast or result nobody expected.', 'Magnitude: the number of people, shops or customers affected.', 'Relevance: a clear reason this audience should care.', 'Audio-visuals and follow-up: a photo worth running, or a link to a story already in the news.'],
      li_close='Take your next announcement and circle the values it hits. If it is only one, the draft isn\'t ready yet.',
      fb='Why do editors pick some stories and skip others? Researchers tested 15 "news values" on 711 stories. Here\'s how to use them for your next announcement 👇'))

    # ── W1Sat VIRAL single: hot take 86% ───────────────────────────────────
    P['W1Sat'] = dict(slot='W1Sat', pillar='VIRAL', format='single', slug='unpopular-opinion-stop-blasting-500-inboxes',
     title='Unpopular opinion: blasting 500 inboxes is not a strategy', cta='Send to the person who owns your media list', src=['CI26'], tags=['#PRlife', '#MediaRelations'],
     slides=[dict(t='single_stat', tag='unpopular opinion', pre='blasting your release to 500 inboxes isn\'t a strategy.', tsize=62, big='86%',
       label='of journalists reject pitches that *aren\'t relevant*', body='Send it to 20 people who cover your beat, not 500 who don\'t.', sub='2027 resolution: send less, send better', src='Cision, State of the Media 2026')],
     cap=dict(
      hook='Unpopular opinion: blasting your release to 500 inboxes isn\'t a strategy. 🙃',
      lines=['86% of journalists say they\'ll reject a pitch that isn\'t relevant to their audience or beat (Cision, State of the Media 2026).', '79% are more likely to engage when it is.', '', 'A shorter list that fits beats a long list that doesn\'t.', '', 'Agree or disagree? 👇'],
      ig_cta='Send this to whoever owns your media list. Link in bio.',
      li_hook='86% of journalists say they will reject a pitch that isn\'t relevant to their audience or beat.\nSo why do so many media lists keep getting longer?',
      li_body=['That figure comes from Cision\'s 2026 State of the Media Report (1,800+ reporters worldwide). The flip side: 79% say they are more likely to engage with a pitch that is relevant to them.', 'Long lists feel safe because they look like effort. In practice they train journalists to ignore your name. A better 2027 habit:'],
      li_points=['Start from the story, then find the 20 people who cover that beat.', 'Read their last three pieces before you write a word.', 'Say in the first line why it fits their readers.', 'Use wide distribution for reach and records, and personal pitches for the reporters who matter most.'],
      li_close='Where does your team stand: long list or short list?',
      fb='Hot take for PR and marketing teams: a longer media list isn\'t a better one. 86% of journalists reject pitches that aren\'t relevant 👇'))

    # ── W2Tue EDU carousel: PESO ───────────────────────────────────────────
    P['W2Tue'] = dict(slot='W2Tue', pillar='EDU', format='carousel', slug='peso-model-where-a-press-release-fits',
     title='The PESO model: where a press release fits', cta='Save it for your next campaign plan', src=['PESO'], tags=['#PESOmodel', '#MarketingStrategy'],
     slides=[
      dict(t='cover', tag='pr strategy', title='where does a press release *fit* in PESO?', sub='paid · earned · shared · owned'),
      dict(t='list', title='the *4 media types*', intro='Gini Dietrich\'s PESO model (launched 2014):', items=['**Paid**: ads, sponsored content, email marketing', '**Earned**: publicity and media relations', '**Shared**: social media', '**Owned**: what lives on your website or blog'], src='Spin Sucks, PESO Model'),
      dict(t='point', n='3 of 4', title='one release touches *three* media types', body='**Earned** when a newsroom runs it. **Owned** when it lives on your newsroom page. **Shared** when your team and partners post it. Paid is optional: boost what already works.'),
      dict(t='compare', title='one-off vs *integrated*', left=dict(h='one-off', items=['Release goes out', 'Nobody posts it', 'No page on your site', 'Results: "we got some links"']), right=dict(h='integrated', items=['Release + newsroom page', 'Founder post on LinkedIn', 'Pitch to 3 relevant reporters', 'Boost the best-performing post'])),
      dict(t='list', title='a *4-week* PESO plan for one announcement', items=['Week 1 **owned**: newsroom page, FAQ, visuals', 'Week 2 **earned**: release + tailored pitches', 'Week 3 **shared**: coverage reposted by team & partners', 'Week 4 **paid**: small boost on the best piece']),
      dict(t='point', title='example', body=loc['peso_ex']),
      dict(t='cta', title='plan the release *with* the other three', items=['Map each asset to P, E, S or O', 'Give every announcement an owned page', 'Boost only what earned media already proved'], sources=['Spin Sucks, PESO Model']),
     ],
     cap=dict(
      hook='Where does a press release fit in the PESO model? It covers three of the four. 🧩',
      lines=['PESO = Paid, Earned, Shared, Owned (Gini Dietrich, 2014).', '', 'One release can be:', '• Earned (a newsroom runs it)', '• Owned (your newsroom page)', '• Shared (team & partners post it)', '', 'Paid comes last: boost what already works.', '', 'Swipe for a 4-week plan for one announcement.'],
      li_hook='A press release isn\'t "just PR". In the PESO model it touches three of the four media types.\nMost teams only use one of them.',
      li_body=['Gini Dietrich\'s PESO model (launched in 2014 with the book Spin Sucks) splits communications into paid, earned, shared and owned media. A single announcement can work across most of it, if it is planned that way from the start.', 'A simple 4-week structure we see work:'],
      li_points=['Week 1, owned: a newsroom page with the release, FAQ and downloadable visuals.', 'Week 2, earned: distribute the release and send tailored pitches to a short list of relevant reporters.', 'Week 3, shared: the founder and team post the coverage; partners reshare.', 'Week 4, paid: put a small budget behind whichever piece performed best organically.'],
      li_close='Which letter does your team skip most often?',
      fb='Paid, Earned, Shared, Owned: one press release can work across three of them. Here\'s a simple 4-week plan 👇'))

    # ── W2Thu EDU carousel: inverted pyramid ───────────────────────────────
    P['W2Thu'] = dict(slot='W2Thu', pillar='EDU', format='carousel', slug='inverted-pyramid-rewrite-your-lead',
     title='Rewrite your lead with the inverted pyramid', cta='Save it for your next draft', src=['NNG'], tags=['#PressRelease', '#WritingTips'],
     slides=[
      dict(t='cover', tag='writing clinic', title='rewrite your lead with the *inverted pyramid*', sub='before & after inside'),
      dict(t='point', title='most important *first*', body='The inverted pyramid puts the key facts (who, what, when, where, why) at the top and details below. Nielsen Norman Group found it improves comprehension and suits people who skim.', src='Nielsen Norman Group (2018)'),
      dict(t='point', title='before', exlab='before', body='Sounds familiar?', ex=loc['lead_bad']),
      dict(t='point', title='after', exlab='after', body='Same facts, reordered. An editor can stop after one sentence and still have the story.', ex=loc['lead_good']),
      dict(t='list', title='the *order* that works', items=['Lead: 5W1H in one or two sentences', 'The number that proves it matters', 'One quote with a point of view', 'Background and context', 'Boilerplate and media contact']),
      dict(t='point', title='the *cut-from-the-bottom* test', body='Delete your last two paragraphs. Is the news still there? If the real story was hiding at the end, move it to the top.'),
      dict(t='cta', title='three questions for *every lead*', items=['Could a reader stop here and know the news?', 'Is there a number in the first two sentences?', 'Is the company name doing the work, or the news?'], sources=['Nielsen Norman Group (2018)']),
     ],
     cap=dict(
      hook='Your press release lead, before and after the inverted pyramid. Same facts, different result. ✍️',
      lines=['Inverted pyramid = the most important information first, details after.', 'Nielsen Norman Group: it improves comprehension and suits skimmers.', '', 'The order:', '1. Lead (5W1H)', '2. The number that proves it matters', '3. One quote with a point of view', '4. Background', '5. Boilerplate + contact', '', 'Try the cut-from-the-bottom test on your next draft.'],
      li_hook='Most press release leads open with the company and close with the news.\nReaders, and editors, read it the other way round.',
      li_body=['The inverted pyramid puts the most important information first. Nielsen Norman Group\'s research (Amy Schade, 2018) notes it improves comprehension, lowers the effort of reading and matches how people read on screens.', 'Three checks we use on every lead:'],
      li_points=['Could a reader stop after the first sentence and still know the news?', 'Is there a concrete number in the first two sentences?', 'Does the sentence start with what changed, rather than with "Company X is pleased to"?', 'The cut-from-the-bottom test: delete the last two paragraphs. If the news disappears, it was in the wrong place.'],
      li_close='The before/after example is in the PDF above. Which version would your editor pick?',
      fb='A small rewrite that makes a big difference: put the news first. Before & after example inside 👇'))

    # ── W2Sat FUN carousel: journalists in 2026 ────────────────────────────
    P['W2Sat'] = dict(slot='W2Sat', pillar='FUN', format='carousel', slug='journalists-in-2026-in-6-numbers',
     title='Journalists in 2026, in 6 numbers', cta='Share with your comms team', src=['CI26'], tags=['#Journalism', '#FunFact'],
     slides=[
      dict(t='cover', tag='fun fact', title='journalists in 2026, *in 6 numbers*', sub='1,800+ reporters surveyed', icons=['news', 'chart', 'mega'], art='frames'),
      dict(t='stat', big='50%', label='say *misinformation* is their biggest challenge', body='Make your release easy to verify: named spokesperson, data with a source, a working contact.', src='Cision, State of the Media 2026'),
      dict(t='stat', big='49%', label='cite *resource constraints*', body='Smaller teams, bigger workloads. Copy they can use as is wins.', src='Cision, State of the Media 2026'),
      dict(t='stat', big='62%', label='use *LinkedIn* for work, the top platform', body='Your company page and your founder\'s profile are part of your press room now.', src='Cision, State of the Media 2026'),
      dict(t='stat', big='53%', label='oppose PR people *using AI*', body='Only 21% are in favour. Their worries: spam, low-quality writing, no personalisation.' if loc['uk'] else 'Only 21% are in favor. Their worries: spam, low-quality writing, no personalization.', src='Cision, State of the Media 2026'),
      dict(t='stat', big='84%', label='welcome an *intro email*', body='Even without a story to pitch. Introduce yourself before you need them.', src='Cision, State of the Media 2026'),
      dict(t='cta', title='what it means for *your next release*', items=['Make every fact checkable', 'Write copy a busy desk can run', 'Use AI for drafts, never for facts or quotes'], sources=['Cision, State of the Media 2026']),
     ],
     cap=dict(
      hook='Journalists in 2026, in 6 numbers. Number 5 might change how your team uses AI. 🤖',
      lines=['From Cision\'s 2026 State of the Media Report (1,800+ reporters):', '', '50% → misinformation is their biggest challenge', '49% → resource constraints', '62% → LinkedIn is their top platform for work', '53% → oppose PR people using AI (21% in favour)' if loc['uk'] else '53% → oppose PR people using AI (21% in favor)', '84% → welcome an intro email, even without a story', '', 'Translation: checkable facts, ready-to-run copy, human pitches.'],
      li_hook='53% of journalists oppose PR professionals using AI. 21% are in favour.\nThat\'s one of six numbers from Cision\'s 2026 report worth sharing with your team.' if loc['uk'] else '53% of journalists oppose PR professionals using AI. 21% are in favor.\nThat\'s one of six numbers from Cision\'s 2026 report worth sharing with your team.',
      li_body=['Cision surveyed more than 1,800 reporters for its 2026 State of the Media Report. A few findings stood out for anyone sending news to a newsroom:'],
      li_points=['50% say misinformation is their biggest challenge, just ahead of resource constraints (49%).', '62% use LinkedIn for work, making it the top platform, ahead of Instagram (54%) and Facebook (53%).', 'On AI, the concerns are spam, low-quality writing and a lack of personalisation, not the tool itself.' if loc['uk'] else 'On AI, the concerns are spam, low-quality writing and a lack of personalization, not the tool itself.', '84% say the best way to start a relationship is a simple introductory email, even without a story.'],
      li_close='Our read: use AI to draft, never to invent facts or quotes, and make every number in a release easy to check. Which figure surprised you?',
      fb='What are journalists dealing with in 2026? Six numbers from a survey of 1,800+ reporters 👇'))

    # ── W3Mon EDU carousel: press kit ──────────────────────────────────────
    P['W3Mon'] = dict(slot='W3Mon', pillar='EDU', format='carousel', slug='press-kit-checklist-editors-open',
     title='The press kit checklist editors actually open', cta='Save it as your press kit checklist', src=['CI26'], tags=['#PressKit', '#PRtips'],
     slides=[
      dict(t='cover', tag='pr checklist', title='the press kit checklist editors *actually open*', sub='one link, not nine attachments'),
      dict(t='stat', big='47%', label='want *compelling data* in the ideal pitch', body='Put your numbers in a fact sheet, with the source next to each one.', src='Cision, State of the Media 2026'),
      dict(t='stat', big='45%', label='want *embargoed or early access*', body='If the story can wait, give key reporters time. State the embargo date, time and time zone.', src='Cision, State of the Media 2026'),
      dict(t='list', title='the *essentials*', items=['The release as text (and a link to the live page)', '3–5 high-res photos with captions & credits', 'Logo files: colour + white, PNG/SVG' if loc['uk'] else 'Logo files: color + white, PNG/SVG', 'Fact sheet: numbers, dates, sources', 'Spokesperson bio + headshot', 'Contact who answers the phone today']),
      dict(t='point', title='make it *local*', body=loc['kit_local']),
      dict(t='compare', title='what gets *opened*', left=dict(h='ignored', items=['9 attachments, 40 MB', 'IMG_2031.jpg', 'Logo pasted in a Word file']), right=dict(h='opened', items=['One folder link', 'brand_launch_photo1_credit.jpg', 'Logo as PNG + SVG'])),
      dict(t='cta', title='build it once, *update it every launch*', items=['Keep one evergreen folder', 'Add a dated subfolder per announcement', 'Check every link works before sending'], sources=['Cision, State of the Media 2026']),
     ],
     cap=dict(
      hook='The press kit checklist editors actually open (hint: one link, not nine attachments). 📁',
      lines=['Cision\'s 2026 survey of 1,800+ reporters:', '• 47% want compelling data in the ideal pitch', '• 45% want embargoed or early access', '', 'Your kit:', '✓ Release as text + live link', '✓ 3–5 captioned high-res photos', '✓ Logo files (PNG + SVG)', '✓ Fact sheet with sources', '✓ Spokesperson bio + headshot', '✓ A contact who picks up'],
      li_hook='47% of journalists want compelling data in a pitch. 45% want embargoed or early access.\nA good press kit delivers both before anyone has to ask.',
      li_body=['Those figures come from Cision\'s 2026 State of the Media Report (1,800+ reporters). Yet many press kits are still a pile of attachments with file names like IMG_2031.jpg.', 'The structure we recommend:'],
      li_points=['One folder link instead of attachments, with an evergreen section and a dated subfolder per announcement.', 'The release as plain text plus a link to its live page.', '3–5 high-resolution photos with captions and credits, and logo files in PNG and SVG.', 'A fact sheet where every number sits next to its source.', 'Spokesperson bio, headshot and a contact who answers that day. If there is an embargo, state date, time and time zone.'],
      li_close=f'{loc["w3_li_market"]} Save the checklist in the PDF above.',
      fb='Before your next launch, run through this press kit checklist. It is built around what journalists say they want 👇'))

    # ── W3Wed VIRAL carousel: jargon translator ────────────────────────────
    P['W3Wed'] = dict(slot='W3Wed', pillar='VIRAL', format='carousel', slug='pr-jargon-translated',
     title='PR jargon, translated', cta='Tag the colleague who writes "synergy"', src=['CI'], tags=['#PRlife', '#Copywriting'],
     slides=[
      dict(t='cover', tag='what editors actually read', title='PR jargon, *translated*', sub='no offence. ok, a little.' if loc['uk'] else 'no offense. ok, a little.'),
      dict(t='compare', title='you wrote / *they read*', left=dict(h='you wrote', items=['"industry-leading"', '"innovative solution"', '"we are pleased to announce"']), right=dict(h='editor reads', items=['"no proof attached"', '"what does it actually do?"', '"skip to paragraph two"'])),
      dict(t='compare', title='you wrote / *they read*', left=dict(h='you wrote', items=['"strategic synergy"', '"game-changer"', '"world-class team"']), right=dict(h='editor reads', items=['"two logos, no news"', '"changed which game?"', '"says who?"'])),
      dict(t='stat', big='72%', label='of journalists call releases the *most useful* thing PR sends', body='Useful means usable. Jargon is the first thing they delete.', src='Cision, State of the Media 2025'),
      dict(t='list', title='swap the adjective for *a fact*', items=['"industry-leading" → "used by 1,200 clinics"', '"innovative" → what it does in one sentence', '"game-changer" → before vs after, in numbers', '"pleased to announce" → just announce it']),
      dict(t='cta', title='if a journalist can\'t *quote it*, cut it', items=['Search your draft for adjectives', 'Replace each one with a number or example', 'Read the lead out loud'], sources=['Cision, State of the Media 2025']),
     ],
     cap=dict(
      hook='PR jargon, translated into what editors actually read. 😅',
      lines=['"industry-leading" → no proof attached', '"innovative solution" → what does it do?', '"we are pleased to announce" → skip to paragraph two', '"strategic synergy" → two logos, no news', '"game-changer" → changed which game?', '', 'Swap every adjective for a fact.', '', 'Which one have you written this year? 👇'],
      ig_cta='Tag the colleague who writes "synergy". Link in bio.',
      li_hook='"Industry-leading", "innovative", "game-changer".\nEvery one of these words makes a release harder for a journalist to use.',
      li_body=['72% of journalists still call press releases the most useful resource PR teams provide (Cision, State of the Media 2025). Useful means usable: copy a reporter can quote without checking what it means.', 'A quick edit pass that removes most jargon:'],
      li_points=['Search the draft for adjectives and superlatives.', 'Replace each with a number, a customer type or a concrete example.', 'Replace "we are pleased to announce" with the announcement itself.', 'Read the lead out loud. If it sounds like a brochure, rewrite it.'],
      li_close='What is the phrase you would ban from every release in 2027?',
      fb='We translated common PR jargon into what editors actually read 😅 Which one is your team guilty of?'))

    # ── W3Fri PROMO single: feature ────────────────────────────────────────
    P['W3Fri'] = dict(slot='W3Fri', pillar='PROMO', format='single', slug='one-release-three-layers-of-reach',
     title='One release, three layers of reach', cta='See plans via the link', src=['SERVICE', 'PRICE'], tags=['#PressRelease', '#VRITIMES'],
     slides=[dict(t='promo', tag='how vritimes works', title='one release. *three* places it works for you.',
       items=['**Media network**: guaranteed placements per release (number depends on plan)', '**Your release page** with a backlink to your site', '**VRITIMES social channels** + a post-distribution report'],
       price='plans & current pricing — see link', src=f'vritimes.com/{cl}/service', ribbon=True)],
     cap=dict(
      hook='One press release, three places it keeps working for you. 💙',
      lines=['With VRITIMES, one release goes to:', '', '1️⃣ Our media network: guaranteed placements per release (number depends on plan)', '2️⃣ Your release page, with a backlink to your site', '3️⃣ VRITIMES social channels, plus a post-distribution report', '', 'Write it, send it and track it from one dashboard.'],
      ig_cta='See plans and current pricing via the link in bio.',
      li_hook='A press release shouldn\'t disappear after the day it goes out.\nHere is where one VRITIMES release keeps working.',
      li_body=['VRITIMES is a press release distribution platform built for startups and SMEs: create, distribute and report from one dashboard. Each release works on three layers:'],
      li_points=['Earned reach: guaranteed placements across our media network (the number depends on your plan).', 'Owned reach: a release page with a backlink to your website.', 'Shared reach: the release is shared on VRITIMES social channels, followed by a post-distribution report you can show your team or client.'],
      li_close='Plan details and current pricing are on the pricing page. We don\'t quote numbers in posts because plans change; the link always shows the live version.',
      fb='One press release, three layers of reach: media network, your own release page with a backlink, and VRITIMES social channels. See how it works 👇'))

    # ── W4Mon EDU carousel: announcement templates ─────────────────────────
    P['W4Mon'] = dict(slot='W4Mon', pillar='EDU', format='carousel', slug='funding-partnership-launch-release-templates',
     title='Funding, partnership, launch: what each release must include', cta='Save the three templates', src=['CI26', 'HN'], tags=['#PressRelease', '#StartupPR'],
     slides=[
      dict(t='cover', tag='templates', title='3 announcements, *3 templates*', sub='funding · partnership · launch'),
      dict(t='point', n='01', title='funding', body='Amount, round, lead investor (if disclosed), **what the money is for, in numbers**, and a quote on why now.', ex=loc['fund_head'], exlab='headline'),
      dict(t='point', n='02', title='partnership', body='Who does what for whom, **what changes for customers**, where and from when. One quote from each side, not two thank-yous.', ex=loc['partner_head'], exlab='headline'),
      dict(t='point', n='03', title='product launch', body='Problem → product → **price & availability** → proof (pilot or early results) → visuals.', ex=loc['launch_head'], exlab='headline'),
      dict(t='stat', big='47%', label='want *compelling data* in a pitch', body='45% want embargoed or early access. For big announcements, offer key outlets an embargo.', src='Cision, State of the Media 2026'),
      dict(t='list', title='add a *second news value*', items=['**Magnitude**: how many customers, outlets, jobs', '**Relevance**: why it matters here', '**Surprise**: the result nobody expected', '**Follow-up**: link to a trend already in the news'], src='Harcup & O\'Neill, Journalism Studies (2017)'),
      dict(t='cta', title='same skeleton, *different must-haves*', items=['Funding → use of funds in numbers', 'Partnership → what changes for customers', 'Launch → price, date, where to buy'], sources=['Cision, State of the Media 2026', 'Harcup & O\'Neill, Journalism Studies (2017)']),
     ],
     cap=dict(
      hook='Funding, partnership or launch? Each release needs different must-haves. 3 templates inside. 📋',
      lines=['01 Funding: amount, round, investor, use of funds in numbers, why now', '02 Partnership: who does what for whom, what changes for customers', '03 Launch: problem → product → price & availability → proof → visuals', '', '47% of journalists want compelling data in a pitch; 45% want embargoed or early access (Cision, 2026).', '', 'Then add a second news value: magnitude, relevance, surprise or follow-up.'],
      li_hook='Funding, partnership and product launch releases look alike. Editors judge them on different things.\nThree templates, with the must-haves for each.',
      li_body=['Cision\'s 2026 State of the Media Report found 47% of reporters want compelling data in a pitch and 45% want embargoed or early access. What counts as "data" depends on the announcement:'],
      li_points=['Funding: amount, round, lead investor if disclosed, and what the money will do in numbers (hires, markets, capacity). "To accelerate growth" is not a use of funds.', 'Partnership: who does what for whom and what changes for customers, with a date and market. One substantive quote from each side.', 'Launch: the problem, the product, price and availability, early proof and visuals.', 'For all three, add a second news value (Harcup & O\'Neill): magnitude, relevance, surprise or follow-up.'],
      li_close='Which of the three does your team announce most often?',
      fb='Three common announcements, three different templates. Save these before your next release 👇'))

    # ── W4Wed FUN single: boilerplate 1893 ─────────────────────────────────
    P['W4Wed'] = dict(slot='W4Wed', pillar='FUN', format='single', slug='why-its-called-boilerplate',
     title='Why it\'s called a "boilerplate"', cta='Share with someone who writes boilerplates', src=['MW'], tags=['#FunFact', '#PRhistory'],
     slides=[dict(t='single_stat', tag='fun fact', pre='your "boilerplate" is named after *steam boilers*', tsize=62, big='1893', bsize=250,
       label='first known use in the *newspaper* sense', body='Syndicates sent ready-made stories to small papers on metal plates that looked like boiler plating. Today it\'s the "About us" paragraph journalists copy as is.', src='Merriam-Webster, "boilerplate"')],
     cap=dict(
      hook='Fun fact: the "boilerplate" at the end of your press release is named after steam boilers. 🚂',
      lines=['Before computers, syndicates sent ready-made stories to small (often weekly) papers as metal plates.', 'Printers nicknamed them "boiler plates" because they looked like the plating used to make steam boilers.', 'First known use in this sense: 1893 (Merriam-Webster).', '', 'Today: the 3-sentence "About us" that journalists copy word for word. Worth updating every quarter.'],
      li_hook='The "boilerplate" at the end of every press release is named after steam-boiler plating.\nA small piece of history, and a reminder to update yours.',
      li_body=['According to Merriam-Webster, the newspaper sense of "boilerplate" dates to 1893: syndicated material sent to (mostly weekly) papers in plate form. Printers apparently named the plates after the plating used to build steam boilers.', 'Over time the word came to mean any standard, reusable text. In a press release it is the paragraph journalists copy without editing, which is exactly why it deserves more attention than it gets:'],
      li_points=['Who you are and what you do, in one sentence.', 'Since when, where, and how big (customers, team, markets) with numbers you can stand behind.', 'Your official link, and nothing promotional that a journalist would have to cut.'],
      li_close='When did your company last update its boilerplate?',
      fb='Fun fact for PR people: "boilerplate" comes from 19th-century printing plates that looked like steam-boiler plating 🚂'))

    # ── W4Fri PROMO single: offer / timing ─────────────────────────────────
    P['W4Fri'] = dict(slot='W4Fri', pillar='PROMO', format='single', slug=loc['promo_slug'],
     title=loc['promo_title'], cta='Check current pricing via the link', src=['PRICE'], tags=['#PressRelease', '#VRITIMES'],
     slides=[dict(t='promo', tag=loc['promo_tag'], title=loc['promo_head'],
       items=['**DIY**: build a list, find emails, write every pitch, chase follow-ups', '**VRITIMES**: write once → choose a plan → published → report', 'Guaranteed placements per release (number depends on plan)'],
       price='current pricing — see link', src=f'vritimes.com/{cl}/service/pricing', ribbon=True)],
     cap=dict(
      hook=loc['promo_hook'],
      lines=loc['promo_line'] + ['', 'DIY pitching: build a list, find emails, write every pitch, chase follow-ups.', 'With VRITIMES: write once → choose a plan → published → report.', '', 'Current plans & pricing: link in bio.'],
      ig_cta='Check current plans and pricing via the link in bio.',
      li_hook=loc['promo_li'][0],
      li_body=loc['promo_li'][1:] + ['Compare the two routes honestly:'],
      li_points=['DIY: build and verify a media list, find the right emails, write and personalise every pitch, follow up, then track coverage yourself.' if loc['uk'] else 'DIY: build and verify a media list, find the right emails, write and personalize every pitch, follow up, then track coverage yourself.', 'VRITIMES: write the release once, choose a plan, get guaranteed placements across our media network (number depends on plan), a release page with a backlink and a post-distribution report.', 'Both routes work best with a newsworthy story. Distribution saves the hours; it doesn\'t replace the news.'],
      li_close='We don\'t put prices in posts because plans change. The pricing page always shows the current version.',
      fb=loc['promo_fb']))
    return P
