import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from _en_shared import shared

LANG = 'en'; CC = 'AU'
TAGS = ['#AusBiz', '#SmallBusinessAustralia', '#PRtips', '#MediaRelations', '#AussieStartups']
def times(pillar):
    return {'linkedin': '08:00 AEDT', 'instagram_facebook': '12:00 AEDT' if pillar in ('EDU', 'PROMO') else '19:30 AEDT'}

loc = dict(cc='AU', uk=True, li_market='Australian',
  nv_weak='"Brisbane brewery releases new summer ale"',
  nv_strong='"Brisbane brewery\'s summer ale uses rescued bread, diverting 4 tonnes from landfill"',
  lead_bad='"GHI Pty Ltd, an award-winning innovator in the agtech space, is excited to share that it has reached an important milestone in its ongoing journey…"',
  lead_good='"Grain growers in 40 Wimmera farms can now check soil moisture from their phones, after a Ballarat agtech company switched on 600 sensors on 4 January."',
  kit_local='In Australia, regional and trade press matter. Add a **state or regional angle** for each target outlet, list a spokesperson available on the day, and give embargo times in AEDT.',
  peso_ex='A Melbourne software company announces a new Perth office: **owned** newsroom page with hiring details, **earned** release + pitches to WA business and tech desks, **shared** founder post and team reposts, **paid** a small LinkedIn boost to WA decision-makers.',
  fund_head='"Adelaide medtech raises $6 million to put its rehab app in 50 regional hospitals"',
  partner_head='"Hobart grocer and delivery start-up bring same-day delivery to 12 Tasmanian towns from February"',
  launch_head='"Newcastle skincare brand launches $25 refill range in 80 pharmacies after 6-month trial"',
  w3_li_market='One Australian addition: add a state or regional angle for each outlet you pitch.',
  promo_slug='back-from-summer-announcements', promo_title='Back from summer: time to announce',
  promo_tag='back to work', promo_head='back from summer. *time to announce.*',
  promo_hook='Summer break is over and the working year is in full swing. Is your first announcement of 2027 ready?',
  promo_line=['With Australia Day behind us, February is when plans turn into announcements.', 'Get yours out before every other "new year" story lands at once.'],
  promo_li=['The working year has properly started.\nIf your first announcement of 2027 is still a draft, February is a good time to change that.', 'With the summer break and Australia Day behind us, many teams are turning Q1 plans into announcements. Getting yours out early avoids competing with all of them at once.'],
  promo_fb='Back from the summer break? If your first announcement of 2027 is ready, here\'s a faster way to get it out.')
S = shared(loc)

POSTS = [S['W1Tue'],
dict(slot='W1Thu', pillar='FUN', format='single', slug='small-business-employs-5-36-million',
 title='Small businesses employ 5.36 million Australians', cta='Tag a small business owner whose story deserves coverage', src=['AU2'], tags=['#SmallBusinessAustralia', '#FunFact'],
 slides=[dict(t='single_stat', tag='fun fact', pre='australian small businesses employ', big='5.36m', label='people: *42%* of private-sector jobs', body='A lot of local stories. Far fewer of them make the news.', sub='got news? write the release', src='ASBFEO (2024)')],
 cap=dict(
  hook='Australian small businesses employ 5.36 million people: 42% of private-sector jobs.',
  lines=['From the Australian Small Business and Family Enterprise Ombudsman (2024):', '• 5.36 million jobs in small business', '• 42% of private-sector jobs', '', 'New hires in a regional town, a first export, a local first: these are stories for regional and trade desks.', 'Most never get written up.'],
  li_hook='Small businesses provide jobs for 5.36 million Australians, 42% of private-sector jobs (ASBFEO).\nTheir share of business coverage is much smaller.',
  li_body=['The ASBFEO figure is usually quoted in policy debates. We read it as a communications gap: a big part of the workforce sits in businesses that rarely tell their story in a format journalists can use.', 'Stories regional and trade desks do run when they are packaged well:'],
  li_points=['Hiring: new jobs in a regional town, with numbers.', 'Expansion: a new site or state, with investment and capacity.', 'Exports: a first shipment to a new market, with volume.', 'Local firsts: the first in the region to offer something, with proof.'],
  li_close='If you run a small business, which of these happened last year?',
  fb='Fun fact: small businesses employ 5.36 million Australians. If yours is one of them, your story deserves coverage too.')),
S['W1Sat'], S['W2Tue'], S['W2Thu'], S['W2Sat'], S['W3Mon'], S['W3Wed'], S['W3Fri'], S['W4Mon'], S['W4Wed'], S['W4Fri']]
