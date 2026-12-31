import sys,os
os.chdir('/home/claude/kodex_previews')
src=open('_mail/gen.py').read().split('# ---------- first emails')[0]
exec(src)
def fu(key,slug,biz,short,pairs):
    make(key,slug,biz,'Re: A website for '+short,f'A FREE SITE FOR {short.upper()}, STILL HERE','Three things your site',f'does for {short}.',
     f'A few days ago I sent you a free concept website for {short}, built from what you already list publicly. Here is what it does for you, in case the first email got buried.','View your website',pairs,f'Want this live for {short}?',f'Shall I send the next steps for {short}?')
def co(key,slug,biz,short,pairs):
    make(key,slug,biz,'Re: A website for '+short,f'A LAST NOTE ABOUT {short.upper()}','A last note','about your free site.',
     f'This is my last note, I will not keep emailing. The free concept site I built for {short} is still up at the link. If you would like it live on its own domain, reply YES. If not, reply "no thanks" and I will take it down.','View your website',pairs,f'Want this live for {short}?',f'Shall I keep the preview up for {short}, or take it down?')
A="A free address like wixsite.com is hard to remember or say over the phone."
B="A template page does not show your range in a few seconds."
def call(num): return f"Your number, {num}, and your email are on every page, with one tap to call."
fu('us30_fu_walters','walters-electrical-easley','Walters Electrical, LLC','Walters Electrical',
 [(A,"The concept is built for a domain of your own that you can put on a truck or a card."),(B,"Repairs, panel upgrades, rewires, EV chargers and real estate repairs each get their own clear block."),("Customers need your number first.",call('864-965-8581'))])
fu('us30_fu_saywatt','say-watt-electric-schuylerville','Say Watt Electric & General Contracting LLC','Say Watt Electric',
 [(A,"The concept is built for a domain of your own that people in Schuylerville can type and remember."),(B,"Electrical work, decks and remodels are separate, with 24-hour emergency service up front."),("Customers want to know when you are open.","Your hours, Mon-Fri 7am-7pm and Sat 10am-2pm, and your number, (518) 858-4459, are on every page.")])
fu('us30_fu_hutchison','hutchison-lawn-care-and-landscaping-heber-springs','Hutchison Lawn Care & Landscaping LLC','Hutchison Lawn Care',
 [(A,"The concept is built for a domain of your own that a neighbor in Heber Springs can type and find you."),(B,"Lawn mowing, maintenance-free landscaping, and design and upkeep each get their own block."),("Customers need your number first.",call('(815) 735-1396'))])
fu('us30_fu_gradys','gradys-mobile-auto-detailing-redmond',"Grady's Mobile Auto Detailing LLC","Grady's Mobile Auto Detailing",
 [(A,"The concept is built for a domain of your own that a customer in Redmond or Bend can type."),(B,"Cars and trucks, motorcycles, semis and farm equipment are each clearly listed."),("Customers need your number first.",call('541-980-7314'))])
fu('us30_fu_schneider','schneider-cleaning-langhorne','Schneider Cleaning, LLC','Schneider Cleaning',
 [(A,"The concept is built for a domain of your own that a customer in Langhorne can type and find you."),(B,"Residential, office, salon and barber shop, move-in and move-out, deep and green cleaning each get their own block."),("Customers need your number first.",call('267-778-7870'))])
N="No website of your own yet."
co('us30_co_eatmore','eatmore-home-baked-goods-sanborn','Eatmore Home Baked Goods','Eatmore Home Baked Goods',
 [(N,"Date-filled cookies, buttermilk donuts, pickles and wholesale on one page."),("Hard to see the range at a glance.","Cookies, donuts, pickles and dilly beans, sauerkraut and beet pickles, listed clearly."),("Customers have to find your number first.","Your number, 701-840-3224, on every page.")])
co('us30_co_bakeshop','the-bake-shop-dickinson','The Bake Shop','The Bake Shop',
 [(N,"Decorated sugar cookies, custom orders and pickup or delivery on one page."),("Hard to see what you offer at a glance.","Decorated sugar cookies, custom orders, and pickup and delivery, listed clearly."),("Customers have to find your number first.","Your number, 864-561-3562, on every page.")])
co('us30_co_baked','baked-minot','BAKED','BAKED',
 [(N,"Fresh homemade treats, your community story and how to order on one page."),("Hard to see how to order.","Order direct by phone or email, explained in one place."),("Customers have to find your number first.","Your number, 701-421-0205, on every page.")])
co('us30_co_susieq','susie-qs-craft-emporium-mandan',"Susie Q's Craft Emporium","Susie Q's Craft Emporium",
 [(N,"Soap and bath gifts, coffee and food, handmade crafts and Pride of Dakota products on one page."),("Hard to see the range at a glance.","Four clear sections for what customers can find in the shop."),("Customers have to find you first.","Your number, (701) 751-0568, and your address, 411 West Main Street, Mandan, on every page.")])
