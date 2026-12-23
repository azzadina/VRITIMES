import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _en_shared import shared

LANG = 'en'; CC = 'MY'
TAGS = ['#PressReleaseMalaysia', '#MalaysiaSME', '#PRtips', '#MSMEMalaysia', '#KLbusiness']
def times(pillar):
    return {'linkedin': '08:30 MYT', 'instagram_facebook': '12:30 MYT' if pillar in ('EDU', 'PROMO') else '20:30 MYT'}

loc = dict(cc='MY', uk=True, li_market='Malaysian',
  nv_weak='"Café chain opens new outlet in Petaling Jaya"',
  nv_strong='"Café chain\'s 6th outlet hires 40 B40 youths; trial cut food waste 30%"',
  lead_bad='"ABC Sdn Bhd, a leading innovator in sustainable packaging, is pleased to announce that, following months of research, it has officially commenced operations at a new facility…"',
  lead_good='"A Shah Alam packaging maker opened a RM12 million plant on 4 January that will turn 3,000 tonnes of used cooking-oil bottles into food containers each year."',
  kit_local='In Malaysia, prepare the fact sheet and photo captions in **Bahasa Malaysia and English** (Chinese too if you pitch Chinese-language dailies). Same facts in every version.',
  peso_ex='A Penang e-commerce enabler announces a new fulfilment hub: **owned** newsroom page with a map and FAQ, **earned** release + pitches to logistics and northern-region desks, **shared** founder post and partner reposts, **paid** boost of the best-performing coverage on LinkedIn.',
  fund_head='"KL agritech start-up raises RM8 million to bring cold storage to 200 Pahang farms"',
  partner_head='"Johor clinic group and payments start-up let 30,000 patients pay by instalment from February"',
  launch_head='"Ipoh bakery launches RM9 low-sugar range in 40 stores after 3-month trial"',
  w3_li_market='One Malaysian addition: keep BM and English versions of the fact sheet side by side, with identical numbers.',
  promo_slug='announce-before-chinese-new-year', promo_title='Announce before the Chinese New Year break',
  promo_tag='before CNY', promo_head='announce *before* the CNY break',
  promo_hook='Chinese New Year is on 6 February. Is your announcement out before the holiday break? 🧧',
  promo_line=['Late January is the last full working stretch before Chinese New Year (Sat 6 Feb).', 'Many teams, and newsrooms, run lighter over the holiday. News sent now has room to land.'],
  promo_li=['Chinese New Year falls on Saturday 6 February.\nIf you have news for Q1, the last full working stretch before the break is now.', 'Many teams and newsrooms run lighter over the holiday period, and inboxes fill up again when everyone returns. Sending before the break gives a story room to land.'],
  promo_fb='Got news for Q1? Chinese New Year is on 6 February. Here\'s the faster way to get your release out before the break 🧧')
S = shared(loc)

POSTS = [S['W1Tue'],
dict(slot='W1Thu', pillar='FUN', format='single', slug='msmes-employ-48-7-percent-of-workers',
 title='MSMEs employ 48.7% of Malaysia\'s workforce', cta='Tag an SME employer whose story deserves coverage', src=['MY3'], tags=['#MalaysiaSME', '#FunFact'],
 slides=[dict(t='single_stat', tag='fun fact', pre='malaysian MSMEs employed', big='8.10m', label='people: *48.7%* of all employment', body='Almost half of the country\'s jobs. Every new outlet, export deal or 20 new hires is a local story.', sub='got news? write the release', src='DOSM, MSMEs Performance 2024')],
 cap=dict(
  hook='Malaysian MSMEs employed 8.10 million people in 2024. That\'s 48.7% of all jobs. 🤔',
  lines=['From DOSM\'s MSMEs Performance 2024:', '• 8.10 million people work in MSMEs', '• That\'s 48.7% of total employment', '', 'Every new outlet, export deal or batch of new hires is a story for a local desk.', 'Most of them never get written up in a format newsrooms can use.'],
  li_hook='Malaysian MSMEs employed 8.10 million people in 2024, 48.7% of total employment (DOSM).\nThe stories behind those jobs rarely reach a newsroom.',
  li_body=['DOSM\'s MSME release is usually read as an economic indicator. We read it as a communications gap: almost half of the country\'s jobs sit in businesses that seldom tell their story in a format journalists can use.', 'Stories that local and trade desks do run when they are packaged well:'],
  li_points=['Hiring: 20 new jobs in a town is local news, especially with a youth or B40 angle.', 'Expansion: a new outlet or plant, with investment and capacity numbers.', 'Exports: a first shipment to a new market, with volume and destination.', 'Milestones: years in business, customers served, community impact, all with figures.'],
  li_close='If you run an SME, which of these happened in your business last year?',
  fb='Fun fact: Malaysian MSMEs employ 48.7% of the workforce. If you\'re one of those employers, your story deserves coverage too 💙')),
S['W1Sat'], S['W2Tue'], S['W2Thu'], S['W2Sat'], S['W3Mon'], S['W3Wed'], S['W3Fri'], S['W4Mon'], S['W4Wed'], S['W4Fri']]
