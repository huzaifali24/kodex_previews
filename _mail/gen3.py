import sys
sys.path.insert(0,'_mail')
src=open('_mail/gen.py').read().split('# ---------- first emails')[0]
exec(src)
def fu(key,slug,biz,short,pairs):
    make(key,slug,biz,'Re: A website for '+short,f'A FREE SITE FOR {short.upper()}, STILL HERE','Three things your site',f'does for {short}.',
     f'A few days ago I sent you a free concept website for {short}, built from what you already list publicly. Here is what it does for you, in case the first email got buried.','View your website',pairs,f'Want this live for {short}?',f'Shall I send the next steps for {short}?')
def co(key,slug,biz,short,pairs):
    make(key,slug,biz,'Re: A website for '+short,f'A LAST NOTE ABOUT {short.upper()}','A last note','about your free site.',
     f'This is my last note, I will not keep emailing. The free concept site I built for {short} is still up at the link. If you would like it live on its own domain, reply YES. If not, reply "no thanks" and I will take it down.','View your website',pairs,f'Want this live for {short}?',f'Shall I keep the preview up for {short}, or take it down?')
A="Without a website, someone who hears your name has nowhere to look you up."
fu('f_papas','papas-candles-and-gifts-valley-city','Papas Candles and Gifts','Papas Candles and Gifts',
 [(A,"One page you can share by link, with waterless snow globes, sand candles and gifts laid out clearly."),
  ("A phone number and email alone do not show what you make.","Each product has its own block, so a visitor sees the range in a few seconds."),
  ("Questions and orders depend on people finding your contact details first.","Your number, 701-269-4665, and your email are on every page, with one tap to call.")])
fu('f_divine','divine-treasures-belfield','Divine Treasures','Divine Treasures',
 [(A,"One page you can share by link, with candles, wax melts, room sprays, spa and bath, and rope art laid out clearly."),
  ("A phone number and email alone do not show what you sell.","Each product group has its own block, so a visitor sees the range in a few seconds."),
  ("Questions and orders depend on people finding your contact details first.","Your number, 701-260-0118, and your email are on every page, with one tap to call.")])
fu('f_enticing','enticing-scents-and-gifts-valley-city','Enticing Scents and Gifts','Enticing Scents and Gifts',
 [(A,"One page you can share by link, with the local makers you carry: Papas Candles and Gifts, Loepp Family Crafts and Mares Creations."),
  ("A phone number and email alone do not show what is on your shelves.","Each maker has its own block, so a visitor sees the range in a few seconds."),
  ("Questions depend on people finding your contact details first.","Your number, (701) 880-0328, and your email are on every page, with one tap to call.")])
N="No website of your own yet."
co('c_libs','libs-sweet-o-keto-bakery-dickinson',"Lib's Sweet-o-Keto Bakery & More","Lib's Sweet-o-Keto Bakery",
 [(N,"Keto and gluten-free baking on one page."),("Hard to see the range at a glance.","Cakes, cheesecakes, breads, cookies, donuts and more, listed clearly."),("Customers have to find your number first.","Your number, 605-641-0840, on every page.")])
co('c_bmd','bake-my-day-saint-thomas','Bake My Day','Bake My Day',
 [(N,"Sourdough and sweet baking on one page."),("Hard to see the range at a glance.","Sourdough breads, scones, cookies, muffins and rolls, listed clearly."),("Customers have to find your number first.","Your number, 701-270-8765, on every page.")])
co('c_rossow','rossow-cakes-flasher','Rossow Cakes','Rossow Cakes',
 [(N,"Custom cakes and cookies on one page."),("Hard to see the range at a glance.","Custom cakes, cupcakes, cookies, candies and breads, listed clearly."),("Customers have to find your number first.","Your number, 701-351-0451, on every page.")])
co('c_prov','provision-market-garden-dickinson','Provision Market Garden','Provision Market Garden',
 [(N,"Microgreens, produce and flowers on one page."),("Hard to see what you grow and make at a glance.","Microgreens, vegetables, cut flowers, wedding bouquets, goat milk soap and gift baskets, listed clearly."),("Customers have to find your email first.","Your email on every page.")])
