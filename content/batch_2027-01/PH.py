import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _en_shared import shared

LANG = 'en'; CC = 'PH'
TAGS = ['#PressReleasePH', '#MSMEPH', '#PRtipsPH', '#NegosyoTips', '#PhilippineBusiness']
def times(pillar):
    return {'linkedin': '08:30 PHT', 'instagram_facebook': '12:00 PHT' if pillar in ('EDU', 'PROMO') else '20:00 PHT'}

loc = dict(cc='PH', uk=False, li_market='Philippine',
  nv_weak='"Milk tea brand opens new branch in Quezon City"',
  nv_strong='"Milk tea brand\'s 10th branch runs on solar, cutting power bills 35% in first month"',
  lead_bad='"XYZ Corporation, a pioneering leader in agri-technology, is proud to share that after extensive planning it has formally launched its newest initiative…"',
  lead_good='"Farmers in 12 Nueva Ecija towns can now book harvest drying slots by text message, after a Manila agritech start-up opened 5 solar dryers on 4 January."',
  kit_local='In the Philippines, many desks file in **English and Filipino**. Offer key quotes in both, and add a regional angle (Cebu, Davao, Iloilo) if you pitch outside Metro Manila.',
  peso_ex='A Cebu furniture exporter announces a new US buyer: **owned** newsroom page with photos of the workshop, **earned** release + pitches to business and Visayas desks, **shared** posts by the founder and the city\'s business groups, **paid** boost of the best piece on Facebook.',
  fund_head='"Makati fintech raises ₱150 million to bring digital payroll to 2,000 MSMEs in Visayas"',
  partner_head='"Davao logistics firm and grocery app cut Mindanao delivery times to 2 days from February"',
  launch_head='"Iloilo food brand launches ₱99 ready-to-cook batchoy kits in 300 stores nationwide"',
  w3_li_market='One Philippine addition: prepare quotes in both English and Filipino, and add a regional angle for desks outside Metro Manila.',
  promo_slug='q1-news-before-february', promo_title='Your Q1 news shouldn\'t wait for March',
  promo_tag='end of january', promo_head='your Q1 news *shouldn\'t wait* for March',
  promo_hook='January is almost done. Is your first big announcement of 2027 out yet, or still in a draft? 📣',
  promo_line=['Plans approved in January tend to become announcements in February… or March… or never.', 'With Chinese New Year on Sat 6 Feb and Valentine\'s campaigns right after, the calendar fills fast.'],
  promo_li=['Most Q1 announcements are ready in January and published in March.\nThe delay is rarely the story. It is usually the process.', 'Between Chinese New Year on 6 February and the Valentine\'s rush, February calendars fill quickly. The teams that publish in late January get the quieter window.'],
  promo_fb='Your Q1 announcement is ready. Why wait until March? Here\'s how to get it out before February gets busy 📣')
S = shared(loc)

POSTS = [S['W1Tue'],
dict(slot='W1Thu', pillar='FUN', format='single', slug='msmes-provide-67-percent-of-jobs',
 title='MSMEs provide 66.97% of Philippine jobs', cta='Tag a negosyante whose story deserves coverage', src=['PH1'], tags=['#MSMEPH', '#FunFact'],
 slides=[dict(t='single_stat', tag='fun fact', pre='philippine MSMEs generated', big='66.97%', bsize=230, label='of total *employment*', body='That\'s **6,351,466** jobs in 2023. Two out of three workers. So many stories still untold.', sub='got news? write the release', src='DTI, 2023 MSME Statistics')],
 cap=dict(
  hook='Two in three Philippine jobs come from MSMEs: 66.97% of employment in 2023. 🤔',
  lines=['From DTI\'s 2023 MSME Statistics:', '• MSMEs generated 6,351,466 jobs', '• That\'s 66.97% of total employment', '', 'New branches, first exports, 30 new hires in a province: these are stories for local and business desks.', 'Most are never written up in a format newsrooms can use.'],
  li_hook='MSMEs generated 6,351,466 jobs in the Philippines in 2023, 66.97% of total employment (DTI).\nThe stories behind those jobs rarely reach a newsroom.',
  li_body=['DTI\'s MSME statistics are usually read as an economic indicator. We read them as a communications gap: two of every three jobs sit in businesses that seldom tell their story in a format journalists can use.', 'Stories regional and business desks do run when they are packaged well:'],
  li_points=['Hiring: new jobs in a province, with numbers and a human angle.', 'Expansion: a new branch or facility, with investment and capacity figures.', 'Exports: a first shipment to a new market, with volume and destination.', 'Community impact: suppliers, farmers or barangays involved, with figures.'],
  li_close='If you run an MSME, which of these happened in your business last year?',
  fb='Fun fact: MSMEs provide 66.97% of jobs in the Philippines. If you\'re one of those employers, your story deserves coverage too 💙')),
S['W1Sat'], S['W2Tue'], S['W2Thu'], S['W2Sat'], S['W3Mon'], S['W3Wed'], S['W3Fri'], S['W4Mon'], S['W4Wed'], S['W4Fri']]
