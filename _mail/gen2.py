import sys
sys.path.insert(0,'_mail')
src=open('_mail/gen.py').read().split('# ---------- first emails')[0]
exec(src)
def fu(key,slug,biz,short,intro,pairs):
    make(key,slug,biz,'Re: A website for '+short,f'A FREE SITE FOR {short.upper()}, STILL HERE','Three things your site',f'does for {short}.',intro,'View your website',pairs,f'Want this live for {short}?',f'Shall I send the next steps for {short}?')
fu('f_sunshine','sunshine-boutique-leonard','Sunshine Boutique','Sunshine Boutique',
 'A few days ago I sent you a free concept website for Sunshine Boutique, built from what you already list publicly. Here is what it does for you, in case the first email got buried.',
 [("Without a website, someone who hears your name has nowhere to look you up.","One page you can share by link, with clothing, jewelry, home decor, Sunshine Scents candles and wax melts laid out clearly."),
  ("A phone number and email alone do not show what you sell.","Each product group has its own block, so a visitor sees the range in a few seconds."),
  ("Questions and orders depend on people finding your contact details first.","Your number, 701-866-4409, and your email are on every page, with one tap to call.")])
fu('f_jill','jill-edinger-photography-bismarck','Jill Edinger Photography','Jill Edinger Photography',
 'A few days ago I sent you a free concept website for Jill Edinger Photography, built from what you already list publicly. Here is what it does for you, in case the first email got buried.',
 [("Without a website, someone who hears your name has nowhere to look you up.","One page you can share by link, showing printed photos, custom framed pieces, metal prints and canvases, calendars and note cards."),
  ("A phone number and email alone do not show your range.","Each type of print has its own block, and wholesale has a place too."),
  ("Questions and orders depend on people finding your contact details first.","Your number, 701-302-0234, and your email are on every page, with one tap to call.")])
fu('f_hattie','hattie-ks-west-fargo',"Hattie K's","Hattie K's",
 "A few days ago I sent you a free concept website for Hattie K's, built from what you already list publicly. Here is what it does for you, in case the first email got buried.",
 [("Without a website, someone who hears your name has nowhere to look you up.","One page you can share by link, with custom embroidery, cozies, burp cloths, boo boo bags and jar openers laid out clearly."),
  ("A phone number and email alone do not show what you make.","Each item has its own block, so a visitor sees the range in a few seconds."),
  ("Questions and orders depend on people finding your contact details first.","Your number, 320-808-9548, and your email are on every page, with one tap to call.")])
def co(key,slug,biz,short,intro,pairs):
    make(key,slug,biz,'Re: A website for '+short,f'A LAST NOTE ABOUT {short.upper()}','A last note',f'about your free site.',intro,'View your website',pairs,f'Want this live for {short}?',f'Shall I keep the preview up for {short}, or take it down?')
co('c_salon44','salon-44-coldwater','Salon 44','Salon 44',
 'This is my last note, I will not keep emailing. The free concept site I built for Salon 44 is still up at the link. If you would like it live on its own domain, reply YES. If not, reply "no thanks" and I will take it down.',
 [("No website of your own yet.","Cuts, color and beards on one page."),("Hard to see prices and services at a glance.","Services from haircuts to wax and brows, listed clearly."),("Customers have to find your number first.","Your number, (517) 227-0536, on every page.")])
co('c_beauty','beauty-mark-salon-and-spa-quincy','Beauty Mark Salon & Spa','Beauty Mark Salon & Spa',
 'This is my last note, I will not keep emailing. The free concept site I built for Beauty Mark Salon & Spa is still up at the link. If you would like it live on its own domain, reply YES. If not, reply "no thanks" and I will take it down.',
 [("No website of your own yet.","Hair, nails and skin care on one page."),("Hard to see services at a glance.","Hair color, waxing, facials, manicures, lashes and tanning, listed clearly."),("Customers have to find your number first.","Your number, (517) 639-2335, on every page.")])
