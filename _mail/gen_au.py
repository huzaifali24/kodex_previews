import sys,os
os.chdir('/home/claude/kodex_previews')
src=open('_mail/gen.py').read().split('# ---------- first emails')[0]
exec(src)
PRICE='Christmas deal: 50% off all services. Complete site from A$225 instead of A$450, one-time. Offer ends 5 January 2027.'
def first(key,slug,biz,short,host,fact,pairs,closing):
    make(key,slug,biz,f'A website for {short}',f'WE BUILT A FREE SITE FOR {short.upper()}','You have a page.','Now get a site of your own.',
      f'I found {biz} on its own free page ({host}), which is not on a domain of your own. So I built a free concept website from what you already publish: {fact}',
      'View your website',pairs,f'Want this live for {short}?',closing)
def pairs(host,area,serv,extra):
    return [(f"Your page sits on a free address ({host}), which is hard to remember or say over the phone.",f"The concept is built for a domain of your own, so a customer in {area} can type it and find you."),
      ("A free-builder page carries a template look, not your own.",serv),
      ("Without your own domain you cannot have an email address like you@yourbusiness.",extra)]
H='thomsons-lawn-garden.wixsite.com'
first('au_thomsons','thomsons-lawn-and-garden-care-toowoomba',"Thomson's Lawn & Garden Care","Thomson's Lawn & Garden Care",H,
 'lawn mowing, weeding, watering, garden clearance, pruning and hedging in Toowoomba.',
 pairs(H,'Toowoomba',"The demo is designed around Thomson's: a full lawn and garden service, mowing, weeding, watering, garden clearance, and pruning and hedging, each clearly listed.","Your number, 0431 413 068, and your email are on every page, with one tap to call."),
 "Would you like Thomson's Lawn & Garden Care live on its own domain?")
H='mpapainting.wixsite.com'
first('au_mpa','mpa-painting-geelong','MPA Painting Pty Ltd','MPA Painting',H,
 'interior and exterior painting, colour consultation, high pressure cleaning, protective coatings and timber staircases, from Geelong across Central Victoria.',
 pairs(H,'Geelong',"The demo is designed around MPA Painting: interior and exterior painting for residential, commercial and industrial jobs, colour consultation, protective coatings and timber staircases.","Your number, 0401 953 558, and your email are on every page, with Central Victoria named as your service area."),
 'Would you like MPA Painting live on its own domain?')
H='newcastlediesel.wixsite.com'
first('au_ncd','newcastle-diesel-cardiff','Newcastle Diesel','Newcastle Diesel',H,
 'engine building, injector and pump work, turbo kits, gearbox rebuilds and upgrades from Cardiff, servicing Newcastle and the Hunter region.',
 pairs(H,'Newcastle',"The demo is designed around Newcastle Diesel: engine building, injectors and pumps, turbo kit installs, gearbox rebuilds, intercoolers, and suspension and brake upgrades.","Your hours, Mon-Fri 8am-5pm, your number, (02) 4954 9182, and your email are on every page."),
 'Would you like Newcastle Diesel live on its own domain?')
H='chevtechcairns.wixsite.com'
first('au_chev','chev-tech-automotive-cairns','Chev Tech Automotive','Chev Tech Automotive',H,
 'air conditioning, electrical and EFI work, diagnostics, and module and key programming as a mobile service in Cairns.',
 pairs(H,'Cairns',"The demo is designed around Chev Tech: air conditioning, electrical and EFI, diagnostics, and module and key programming, with your General Motors specialty up front.","Your hours, Mon-Fri 8am-5pm and Sat by appointment, your number, 0417 078 492, and your email are on every page."),
 'Would you like Chev Tech Automotive live on its own domain?')
H='fleetwashsa.wixsite.com'
first('au_fleet','fleetwash-adelaide','Fleetwash','Fleetwash',H,
 'mobile car detailing, full car detailing and headlight restoration in Adelaide.',
 pairs(H,'Adelaide',"The demo is designed around Fleetwash: mobile car detailing, full car detailing and headlight restoration, each clearly listed.","Your number, 0433 065 017, and your email are on every page, with one tap to call."),
 'Would you like Fleetwash live on its own domain?')
def fu(key,slug,biz,short,pairs3):
    make(key,slug,biz,'Re: A website for '+short,f'A FREE SITE FOR {short.upper()}, STILL HERE','Three things your site',f'does for {short}.',
     f'A few days ago I sent you a free concept website for {short}, built from what you already list publicly. Here is what it does for you, in case the first email got buried.',
     'View your website',pairs3,f'Want this live for {short}?',f'Shall I send the next steps for {short}?')
fu('au_fu_truckless','truckless-removals-townsville','Truckless Removals','Truckless Removals',
 [("Without a website, someone who hears your name has nowhere to look you up.","One page you can share by link, with furniture removals, on-site labour, manual handling and packing laid out clearly."),
  ("A phone number and email alone do not show what you do.","Each service has its own block, so a visitor sees the range in a few seconds."),
  ("Questions and bookings depend on people finding your contact details first.","Your number, 0473 068 489, and your email are on every page, with one tap to call.")])
fu('au_fu_mcmahons','mcmahons-odd-jobs-tanilba-bay','McMahons Odd Jobs','McMahons Odd Jobs',
 [("Without a website, someone who hears your name has nowhere to look you up.","One page you can share by link, with pick up and delivery, pressure cleaning, gutter cleaning, gardening, waste removal and household tasks laid out clearly."),
  ("A phone number and email alone do not show what you do.","Each job type has its own block, so a visitor sees the range in a few seconds."),
  ("Questions and bookings depend on people finding your contact details first.","Your number, 0461 381 720, and your email are on every page, with one tap to call.")])
