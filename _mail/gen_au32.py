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
fu('au32_fu_chev','chev-tech-automotive-cairns','Chev Tech Automotive','Chev Tech Automotive',
 [(P1,"One page you can share by link, built around your General Motors work: Holden, Chevrolet, GMC and HSV."),
  (P2,"Air conditioning, electrical and EFI, diagnostics, and module and key programming each have their own block, so a visitor sees the range quickly."),
  (P3,"Your number, 0417 078 492, your email and your hours, Mon to Fri 8am to 5pm, are on every page, with one tap to call.")])
fu('au32_fu_fleetwash','fleetwash-adelaide','Fleetwash','Fleetwash',
 [(P1,"One page you can share by link, with mobile car detailing, full car detailing and headlight restoration laid out clearly."),
  (P2,"Each service has its own block, so a customer in Adelaide sees what you offer in a few seconds."),
  (P3,"Your number, 0433 065 017, and your email are on every page, with one tap to call.")])
fu('au32_fu_mpa','mpa-painting-geelong','MPA Painting','MPA Painting',
 [(P1,"One page you can share by link, with interior and exterior painting, colour consultation, high pressure cleaning, protective coatings and timber staircases laid out clearly."),
  (P2,"Each service has its own block, so a visitor in Geelong sees the range of work in a few seconds."),
  (P3,"Your number, 0401 953 558, and your email are on every page, with one tap to call.")])
fu('au32_fu_ncd','newcastle-diesel-cardiff','Newcastle Diesel','Newcastle Diesel',
 [(P1,"One page you can share by link, with engine building, injectors and pumps, turbo kit installs, gearbox rebuilds, intercoolers, and suspension and brakes laid out clearly."),
  (P2,"Each service has its own block, so a customer around Newcastle sees the range of work in a few seconds."),
  (P3,"Your number, (02) 4954 9182, your email and your hours, Mon to Fri 8am to 5pm, are on every page.")])
fu('au32_fu_thomsons','thomsons-lawn-and-garden-care-toowoomba',"Thomson's Lawn & Garden Care","Thomson's Lawn & Garden Care",
 [(P1,"One page you can share by link, with the full lawn and garden service, mowing, weeding, watering, garden clearance, and pruning and hedging laid out clearly."),
  (P2,"Each service has its own block, so a homeowner in Toowoomba sees the range in a few seconds."),
  (P3,"Your number, 0431 413 068, and your email are on every page, with one tap to call.")])
co('au32_co_otto','on-the-table-therapies-atherton','On The Table Therapies','On The Table Therapies',
 [(P1,"One page you can share by link, with remedial massage, Bowen therapy, structural integration, structural bodywork and clinical somatics laid out clearly."),
  (P2,"Each therapy has its own block, so a visitor in Atherton sees the range in a few seconds."),
  (P3,"Your number, 0459 547 681, your email and your hours, Tue to Thu 9:30am to 5pm and Fri 9:30am to 12:30pm, are on every page.")])
co('au32_co_skinblitz','skinblitz-tattoo-cessnock','Skinblitz Tattoo','Skinblitz Tattoo',
 [(P1,"One page you can share by link, with tattooing styles, cover-ups, body piercing and laser tattoo removal laid out clearly."),
  (P2,"Each service has its own block, so a visitor in Cessnock sees the range in a few seconds."),
  (P3,"Your number, (02) 4991 6541, your email and your hours, Tue to Sat 10am to 5pm, are on every page, with walk-ins welcome.")])
co('au32_co_eastons',"eastons-anglers-den-hervey-bay","Eastons' Anglers Den","Eastons' Anglers Den",
 [(P1,"One page you can share by link, with bait and tackle laid out clearly."),
  (P2,"A visitor in Hervey Bay sees at a glance that you are open every day, 6am to 5pm."),
  (P3,"Your number, 0478 814 268, and your email are on every page, with one tap to call.")])
