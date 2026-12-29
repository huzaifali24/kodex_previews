import sys,os
os.chdir('/home/claude/kodex_previews')
src=open('_mail/gen.py').read().split('# ---------- first emails')[0]
exec(src)
PRICE='Christmas deal: 50% off all services. Complete site from A$225 instead of A$450, one-time. Offer ends 5 January 2027.'
def fu(key,slug,biz,short,pairs3):
    make(key,slug,biz,'Re: A website for '+short,f'A FREE SITE FOR {short.upper()}, STILL HERE','Three things your site',f'does for {short}.',
     f'A few days ago I sent you a free concept website for {short}, built from what you already publish. Here is what it does for you, in case the first email got buried.',
     'View your website',pairs3,f'Want this live for {short}?',f'Shall I send the next steps for {short}?')
P1="Without a website, someone who hears your name has nowhere to look you up."
P2="A phone number and email alone do not show what you do."
P3="Questions and bookings depend on people finding your contact details first."
fu('au30_fu_pjack','plumbing-jack-geilston-bay','Plumbing Jack','Plumbing Jack',
 [(P1,"One page you can share by link, with maintenance, hot water, new housing and renovation plumbing laid out clearly."),
  (P2,"Each service has its own block, so a visitor in Hobart sees the range of work in a few seconds."),
  (P3,"Your hours, Mon-Fri 8am-4pm and weekends by appointment, your number, 0447 578 957, and your email are on every page.")])
fu('au30_fu_vip','vip-gas-and-plumbing-adelaide','VIP Gas and Plumbing','VIP Gas and Plumbing',
 [(P1,"One page you can share by link, with plumbing maintenance, renovations, gas work and emergency plumbing laid out clearly."),
  (P2,"Each service has its own block, so a visitor in Adelaide sees the range of work in a few seconds."),
  (P3,"Your number, 0406 544 301, and your email are on every page, with one tap to call.")])
fu('au30_fu_fenn','fenn-electrical-wakerley','Fenn Electrical','Fenn Electrical',
 [(P1,"One page you can share by link, with new builds and renovations, lighting and power, safety, TV, data and AV, and commercial work laid out clearly."),
  (P2,"Each service has its own block, so a visitor sees the range of electrical work in a few seconds."),
  (P3,"Your number, 0469 118 228, and your email are on every page, with one tap to call.")])
fu('au30_fu_miket','michael-tn-electrical-forest-lake','Michael TN Electrical','Michael TN Electrical',
 [(P1,"One page you can share by link, with electrical work, air conditioning and solar power laid out clearly."),
  (P2,"Each service has its own block, so a visitor sees the range of work in a few seconds."),
  (P3,"Your number, 0432 613 331, and your email are on every page, with one tap to call.")])
fu('au30_fu_jolene','jolenes-pet-styling-narangba',"Jolene's Pet Styling","Jolene's Pet Styling",
 [(P1,"One page you can share by link, with dog grooming and poodle styling laid out clearly."),
  ("A phone number and email alone do not show how you work.","Your hours, Tue-Fri 9am-3pm by appointment, are on the page, so owners know when to book."),
  (P3,"Your number, 0400 390 977, and your email are on every page, with one tap to call.")])
