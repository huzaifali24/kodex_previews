import sys,os
os.chdir('/home/claude/kodex_previews')
src=open('_mail/gen.py').read().split('# ---------- first emails')[0]
exec(src)
exec(open('_mail/gen_au32.py').read().split("P1=")[0].split("PRICE=")[1].join(["PRICE=",""]) if False else "")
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
fu('au33_fu_quickauto','quick-auto-services-kilkenny','Quick Auto Services','Quick Auto Services',
 [(P1,"One page you can share by link, with tyres, servicing and repairs, logbook servicing, auto electrical and air conditioning laid out clearly."),
  (P2,"Each service has its own block, and the servicing price you list, from $69.99, is easy to spot, so a driver in Adelaide's north-west sees the range in a few seconds."),
  (P3,"Your address, 379 Torrens Road, your number, (08) 8244 4393, your email and your hours, Mon to Fri 8am to 5pm and Sat 8:30am to 4pm, are on every page.")])
co('au33_co_truckless','truckless-removals-townsville','Truckless Removals','Truckless Removals',
 [(P1,"One page you can share by link, with furniture removals, on-site labour, manual handling and packing laid out clearly."),
  (P2,"Each service has its own block, so a visitor in Townsville sees the range in a few seconds."),
  (P3,"Your number, 0473 068 489, and your email are on every page, with one tap to call.")])
co('au33_co_mcmahons','mcmahons-odd-jobs-tanilba-bay','McMahons Odd Jobs','McMahons Odd Jobs',
 [(P1,"One page you can share by link, with pick up and delivery, pressure cleaning, gutter cleaning, gardening, waste removal and household tasks laid out clearly."),
  (P2,"Each job type has its own block, so a visitor in Tanilba Bay sees the range in a few seconds."),
  (P3,"Your number, 0461 381 720, and your email are on every page, with one tap to call.")])
