import sys,os
os.chdir('/home/claude/kodex_previews')
src=open('_mail/gen.py').read().split('# ---------- first emails')[0]
exec(src)
PRICE='Christmas deal: 50% off all services. Complete site from A$225 instead of A$450, one-time. Offer ends 5 January 2027.'
def fu(key,slug,biz,short,pairs3):
    make(key,slug,biz,'Re: A website for '+short,f'A FREE SITE FOR {short.upper()}, STILL HERE','Three things your site',f'does for {short}.',
     f'A few days ago I sent you a free concept website for {short}, built from what you already publish. Here is what it does for you, in case the first email got buried.',
     'View your website',pairs3,f'Want this live for {short}?',f'Shall I send the next steps for {short}?')
def co(key,slug,biz,short,pairs):
    make(key,slug,biz,'Re: A website for '+short,f'A LAST NOTE ABOUT {short.upper()}','A last note','about your free site.',
     f'This is my last note, I will not keep emailing. The free concept site I built for {short} is still up at the link. If you would like it live on its own domain, reply YES. If not, reply "no thanks" and I will take it down.','View your website',pairs,f'Want this live for {short}?',f'Shall I keep the preview up for {short}, or take it down?')
P1="Without a website, someone who hears your name has nowhere to look you up."
P2="A phone number and email alone do not show what you do."
P3="Questions and bookings depend on people finding your contact details first."
fu('au31_fu_jayden','jayden-pitman-plumbing-and-gas-wodonga','Jayden Pitman Plumbing & Gas','Jayden Pitman Plumbing & Gas',
 [(P1,"One page you can share by link, with residential plumbing, new homes and renovations, gasfitting, excavations, commercial work and maintenance laid out clearly."),
  (P2,"Each service has its own block, so a visitor in Albury-Wodonga sees the range of work in a few seconds."),
  (P3,"Your hours, 7am to 5pm every day, your number, 0431 007 784, and your email are on every page, with one tap to call.")])
fu('au31_fu_thinkrich','think-rich-mobile-bookkeeping-eleebana','Think Rich Mobile Bookkeeping','Think Rich Mobile Bookkeeping',
 [(P1,"One page you can share by link, with bookkeeping, Xero, MYOB, QuickBooks and BAS agent services laid out clearly."),
  (P2,"Each service has its own block, so a business owner in Lake Macquarie sees the range of help in a few seconds."),
  (P3,"Your number, 0414 806 480, and your email are on every page, with one tap to call.")])
fu('au31_fu_robs','robs-handyman-service-newcastle',"Rob's Handyman Service","Rob's Handyman Service",
 [(P1,"One page you can share by link, with maintenance, carpentry, painting, fencing, tiling and gutters, and kitchens and assembly laid out clearly."),
  (P2,"Each job type has its own block, so a visitor in Newcastle sees the range of work in a few seconds."),
  (P3,"Your number, 0422 729 205, and your email are on every page, with one tap to call.")])
fu('au31_fu_thm','thm-services-aveley','THM Services','THM Services',
 [(P1,"One page you can share by link, with bathroom work, carpentry and painting, doors and sliders, crack repairs, 3D printing and laser cutting, and wedding decor hire laid out clearly."),
  (P2,"Each service has its own block, so a visitor sees the range in a few seconds."),
  (P3,"Your number, 0415 991 497, and your email are on every page, with one tap to call.")])
fu('au31_fu_bacta','bactaclean-wurtulla','Bactaclean','Bactaclean',
 [(P1,"One page you can share by link, with split system air conditioner cleaning laid out step by step: indoor coil, fan, and drain pan and drain."),
  ("A phone number and email alone do not show how the clean is done.","Each step has its own block, with your eco-friendly HVAC products mentioned, so a visitor sees what is included."),
  (P3,"Your number, 0456 788 248, and your email are on every page, with one tap to call.")])
co('au31_co_sunny','sunny-days-lawn-services-maryland','Sunny Days Lawn Services','Sunny Days Lawn Services',
 [(P1,"One page you can share by link, with lawn mowing, gardening, custom lawn care and free quotes laid out clearly."),
  (P2,"Each service has its own block, so a visitor around Maryland sees the range in a few seconds."),
  (P3,"Your number, 0424 108 161, and your email are on every page, with one tap to call.")])
co('au31_co_cottage','cottage-clean-moss-vale','Cottage Clean','Cottage Clean',
 [(P1,"One page you can share by link, with holiday cottage cleaning, regular home cleaning and end of lease cleaning laid out clearly."),
  (P2,"Each service has its own block, so a cottage owner in Moss Vale sees the range in a few seconds."),
  (P3,"Your number, 0409 240 553, and your email are on every page, with one tap to call.")])
co('au31_co_mmg','my-maintenance-guy-adelaide','My Maintenance Guy','My Maintenance Guy',
 [(P1,"One page you can share by link, with carpentry, painting, outdoor work, building and maintenance, and garden care laid out clearly."),
  (P2,"Each service has its own block, so a visitor in Adelaide sees the range in a few seconds."),
  (P3,"Your number, 0490 410 096, and your email are on every page, with one tap to call.")])
