import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _en_shared import shared

LANG = 'en'; CC = 'SG'
TAGS = ['#SingaporeSME', '#PressReleaseSG', '#PRtips', '#SGbusiness', '#SGstartups']
def times(pillar):
    return {'linkedin': '08:30 SGT', 'instagram_facebook': '12:30 SGT' if pillar in ('EDU', 'PROMO') else '20:00 SGT'}

loc = dict(cc='SG', uk=True, li_market='Singapore',
  nv_weak='"Local robotics firm launches new cleaning robot"',
  nv_strong='"Hawker-centre cleaning robot cuts night-shift hours by half in 3-month Toa Payoh trial"',
  lead_bad='"DEF Pte Ltd, a trailblazing provider of next-generation solutions, is delighted to unveil its latest milestone, reflecting its unwavering commitment to excellence…"',
  lead_good='"Patients at 14 heartland clinics can book same-day teleconsults from 4 January, after a Singapore health-tech firm linked its app to their queue systems."',
  kit_local='In Singapore, desks expect speed and precision. Put the **embargo time in SGT**, add a 3-line English summary at the top of the fact sheet, and include Chinese, Malay or Tamil quotes only if you pitch those desks.',
  peso_ex='A Singapore B2B SaaS firm announces a regional expansion: **owned** newsroom page with an FAQ for customers, **earned** release + pitches to tech and business desks, **shared** CEO post on LinkedIn and partner reposts, **paid** boost of the best coverage to decision-makers.',
  fund_head='"Singapore climate-tech start-up raises S$10 million to retrofit 300 HDB rooftops with solar"',
  partner_head='"Logistics firm and grocery platform offer 2-hour delivery to all 28 towns from February"',
  launch_head='"Local F&B group launches S$4.90 lunch sets at 12 hawker stalls, with prices fixed for 2027"',
  w3_li_market='One Singapore addition: put the embargo time in SGT and a three-line summary at the top of the fact sheet.',
  promo_slug='announce-before-chinese-new-year', promo_title='Announce before the Chinese New Year break',
  promo_tag='before CNY', promo_head='announce *before* the CNY break',
  promo_hook='Chinese New Year is on 6 February. Is your announcement out before the holiday break? 🧧',
  promo_line=['Late January is the last full working stretch before Chinese New Year (Sat 6 Feb).', 'Many teams, and newsrooms, run lighter over the holiday. News sent now has room to land.'],
  promo_li=['Chinese New Year falls on Saturday 6 February.\nIf you have news for Q1, the last full working stretch before the break is now.', 'Many teams and newsrooms run lighter over the holiday period, and inboxes fill up again when everyone returns. Sending before the break gives a story room to land.'],
  promo_fb='Got news for Q1? Chinese New Year is on 6 February. Here\'s the faster way to get your release out before the break 🧧')
S = shared(loc)

POSTS = [S['W1Tue'],
dict(slot='W1Thu', pillar='FUN', format='single', slug='singapore-has-369500-smes',
 title='Singapore had 369,500 SMEs in 2025', cta='Tag an SME founder whose story deserves coverage', src=['SG2'], tags=['#SingaporeSME', '#FunFact'],
 slides=[dict(t='single_stat', tag='fun fact', pre='in 2025, singapore had', big='369.5k', label='*SMEs*: 99% of all enterprises', body='Hundreds of thousands of businesses. Far fewer press releases. Your news has less competition than you think.', sub='got news? write the release', src='SingStat (2026)')],
 cap=dict(
  hook='Singapore had 369,500 SMEs in 2025, 99% of all enterprises. How many announced anything? 🤔',
  lines=['From SingStat\'s latest enterprise data:', '• 369.5 thousand SMEs in 2025', '• Just 1.5 thousand non-SMEs', '', 'New hires, a first overseas customer, a new product line: these are stories for business and trade desks.', 'Most SMEs never send a single release.'],
  li_hook='Singapore counted 369.5 thousand SMEs in 2025, against 1.5 thousand non-SMEs (SingStat).\nMost of the business news you read still comes from the 1%.',
  li_body=['That gap is less about newsworthiness and more about habit. Large companies announce by default; most SMEs only announce when something huge happens.', 'Stories trade and business desks run when they are packaged well:'],
  li_points=['A first overseas customer or market, with the deal size or volume.', 'A new product line with price, availability and early results.', 'Hiring or training milestones, with numbers.', 'Original data from your own customers, anonymised and clearly sourced.'],
  li_close='If you run an SME: what happened in your business last year that nobody outside it knows about?',
  fb='Fun fact: 99% of Singapore\'s enterprises are SMEs, 369,500 of them in 2025. If yours is one, your story deserves coverage too 💙')),
S['W1Sat'], S['W2Tue'], S['W2Thu'], S['W2Sat'], S['W3Mon'], S['W3Wed'], S['W3Fri'], S['W4Mon'], S['W4Wed'], S['W4Fri']]
