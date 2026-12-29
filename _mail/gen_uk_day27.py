import sys,os
os.chdir('/home/claude/kodex_previews')
src=open('_mail/gen.py').read().split('# ---------- first emails')[0]
exec(src)
PRICE='Christmas deal: 50% off all services. Complete site from £125 instead of £250, one-time. Offer ends 5 January 2027.'
def first(key,slug,biz,short,host,fact,pairs,closing):
    make(key,slug,biz,f'A website for {short}',f'WE BUILT A FREE SITE FOR {short.upper()}','You have a page.','Now get a site of your own.',
      f'I found {biz} on its own free page ({host}), which is not on a domain of your own. So I built a free concept website from what you already publish: {fact}',
      'View your website',pairs,f'Want this live for {short}?',closing)
def pairs(host,area,serv,extra):
    return [(f"Your page sits on a free address ({host}), which is hard to remember or say over the phone.",f"The concept is built for a domain of your own, so a customer in {area} can type it and find you."),
      ("A free-builder page carries a template look, not your own.",serv),
      ("Without your own domain you cannot have an email address like you@yourbusiness.",extra)]
H='pleasants-plumbing.ueniweb.com'
first('uk27_pleasants','pleasants-plumbing-cambridge','Pleasants Plumbing','Pleasants Plumbing',H,
 'bathroom installation, heating systems, underfloor heating and drainage in Cambridge.',
 pairs(H,'Cambridge','The demo is designed around Pleasants Plumbing: bathroom installation, heating systems, underfloor heating and drainage, each clearly listed.','Your number, 07747 111566, and your email are on every page, with one tap to call.'),
 'Would you like Pleasants Plumbing live on its own domain?')
H='am-vehicle-repairs.ueniweb.com'
first('uk27_am','am-vehicle-repairs-insch','Am Vehicle Repairs','Am Vehicle Repairs',H,
 'servicing, repairs, MOTs, bodywork and restoration in Insch.',
 pairs(H,'Insch','The demo is designed around Am Vehicle Repairs: servicing, repairs, MOTs, bodywork and resprays, and restoration, each as its own clear service.','Your hours, Mon-Fri 8am-5pm, and your number, 01464 820876, are on every page.'),
 'Would you like Am Vehicle Repairs live on its own domain?')
H='harrison-garage.ueniweb.com'
first('uk27_harrison','harrison-garage-hull','Harrison Garage','Harrison Garage',H,
 'servicing, MOT repairs, diagnostics, air conditioning and clutches in Hull.',
 pairs(H,'Hull','The demo is designed around Harrison Garage: servicing from £90, air conditioning from £40, engine carbon cleaning from £50, plus MOT repairs and diagnostics, with your published prices shown.','Your hours, Mon-Fri 8:30am-5:30pm and Sat 9am-3pm, and your number, 01482 352161, are on every page.'),
 'Would you like Harrison Garage live on its own domain?')
def fu(key,slug,biz,short,intro,pairs):
    make(key,slug,biz,'Re: A website for '+short,f'A FREE SITE FOR {short.upper()}, STILL HERE','Three things your site',f'does for {short}.',intro,'View your website',pairs,f'Want this live for {short}?',f'Shall I send the next steps for {short}?')
def co(key,slug,biz,short,pairs):
    make(key,slug,biz,'Re: A website for '+short,f'A LAST NOTE ABOUT {short.upper()}','A last note','about your free site.',
     f'This is my last note, I will not keep emailing. The free concept site I built for {short} is still up at the link. If you would like it live on its own domain, reply YES. If not, reply "no thanks" and I will take it down.',
     'View your website',pairs,f'Want this live for {short}?',f'Shall I keep the preview up for {short}, or take it down?')
FI='A few days ago I sent you a free concept website for {n}, built from what you already list publicly. Here is what it does for you, in case the first email got buried.'
fu('uk27_fu_razzles','razzles-dog-grooming-clifton','Razzles Dog Grooming','Razzles Dog Grooming',FI.format(n='Razzles Dog Grooming'),
 [("Without a site of your own, someone who hears your name has nowhere to look you up.","One page you can share by link, with bath and blow-dry, trims and shave-downs, coat maintenance and the deshed package from £30."),
  ("A phone number alone does not show which grooming services you offer.","Each service has its own block, so a visitor sees the range in a few seconds."),
  ("Bookings depend on people finding your contact details first.","Your number, 07378 531641, and your email are on every page, with one tap to call.")])
fu('uk27_fu_pawsup','paws-up-pet-care-charlton','Paws Up Pet Care','Paws Up Pet Care',FI.format(n='Paws Up Pet Care'),
 [("Without a site of your own, someone who hears your name has nowhere to look you up.","One page you can share by link, with group walks from £16, solo walks from £20 and pet visits from £12."),
  ("Your prices are worth showing up front, and they are hard to find on a free page.","Your published prices sit beside each service, so a new customer knows what to expect."),
  ("Enquiries depend on people finding your contact details first.","Your number, 07494 177047, and your email are on every page, with one tap to call.")])
fu('uk27_fu_decades','decades-dance-fitness-glasgow','Decades Dance Fitness','Decades Dance Fitness',FI.format(n='Decades Dance Fitness'),
 [("Without a site of your own, someone who hears your name has nowhere to look you up.","One page you can share by link, with upbeat cardio dance fitness, low impact dance fitness and chair-based boogie."),
  ("Class prices are worth showing up front, and they are hard to find on a free page.","Your published prices, £6 a class or 10 for £45 (chair-based £4 or 10 for £30), sit beside each class."),
  ("New members depend on finding your contact details first.","Your number, 07495 935520, and your email are on every page, with one tap to call.")])
def trio(a,b,p): return [("No website of your own yet.",a),("Hard to see what you offer at a glance.",b),("Customers have to find your number first.",f"Your number, {p}, on every page.")]
co('uk27_co_sixstar','sixstar-handwash-hebburn','Sixstar Handwash','Sixstar Handwash',trio("Valeting and detailing in Hebburn on one page, with the full valet from £85.","Full valet, machine polishing, ceramic coatings and bespoke packages, listed clearly.","07540 737059"))
co('uk27_co_klix','klix-hair-studio-canvey-island','Klix Hair Studio','Klix Hair Studio',trio("Your salon at 104 High Street, Canvey Island, on one page.","Cutting and styling, hair colouring, bridal hair and men's hair, listed clearly.","01702 555710"))
co('uk27_co_jr','jr-window-cleaning-cholsey','JR Window Cleaning Oxfordshire','JR Window Cleaning',trio("Window, conservatory roof, gutter and solar panel cleaning around Cholsey on one page.","Each service has its own block, with your hours, Mon-Fri 9am-5pm, shown.","07714 242305"))
co('uk27_co_me','m-and-e-cleaning-service-liverpool','M&E Cleaning Service Liverpool','M&E Cleaning Service',trio("Home and company cleaning in Liverpool on one page, with your published prices.","General cleaning from £15 an hour, deep clean from £129, oven clean £45 and carpet and mattress cleaning, listed clearly.","07307 152008"))
co('uk27_co_petsworth','petsworth-dog-salon-watton','Petsworth Dog Salon','Petsworth Dog Salon',trio("Dog grooming and spa in Watton on one page.","Nail trim from £10, bathing from £35, full groom £45 to £100 and the puppy package £75, listed clearly.","07414 910713"))
