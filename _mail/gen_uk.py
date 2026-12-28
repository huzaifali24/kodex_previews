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
H='anniwell-plumbing-and-heating.ueniweb.com'
first('uk_anniwell','anniwell-plumbing-and-heating-wellingborough','Anniwell Plumbing And Heating','Anniwell Plumbing And Heating',H,
 'boiler replacements, heating upgrades, underfloor heating, gas installations and servicing in Wellingborough.',
 pairs(H,'Wellingborough','The demo is designed around Anniwell: boiler replacements, heating upgrades, underfloor heating, gas installations and servicing, each as its own clear service, with free consultation and emergency call-outs mentioned.','Your number, 07825 999198, and your email are on every page, with one tap to call.'),
 'Would you like Anniwell Plumbing And Heating live on its own domain?')
H='northside-roofing.ueniweb.com'
first('uk_northside','northside-roofing-harrogate','Northside Roofing','Northside Roofing',H,
 're-roofing, roof repairs, roof maintenance, and fascias and soffits in Harrogate.',
 pairs(H,'Harrogate','The demo is designed around Northside Roofing: re-roofing, roof repairs, roof maintenance, and fascias and soffits, each clearly listed.','Your hours, Mon-Fri 7am-5pm and Sat 8:30am-4pm, and your number, 07587 752784, are on every page.'),
 'Would you like Northside Roofing live on its own domain?')
H='ra-installations.ueniweb.com'
first('uk_ra','ra-installations-bristol','Ra Installations','Ra Installations',H,
 'extensions, plastering, kitchen and bathroom installation, electrical contractor services and plumbing leak repairs in Bristol.',
 pairs(H,'Bristol','The demo is designed around Ra Installations: extensions, plastering, kitchens, bathrooms, electrical work and plumbing leaks, each as its own clear service.','Your number, 07517 341103, and your email are on every page, with one tap to call.'),
 'Would you like Ra Installations live on its own domain?')
def fu(key,slug,biz,short,intro,pairs):
    make(key,slug,biz,'Re: A website for '+short,f'A FREE SITE FOR {short.upper()}, STILL HERE','Three things your site',f'does for {short}.',intro,'View your website',pairs,f'Want this live for {short}?',f'Shall I send the next steps for {short}?')
def co(key,slug,biz,short,pairs):
    make(key,slug,biz,'Re: A website for '+short,f'A LAST NOTE ABOUT {short.upper()}','A last note','about your free site.',
     f'This is my last note, I will not keep emailing. The free concept site I built for {short} is still up at the link. If you would like it live on its own domain, reply YES. If not, reply "no thanks" and I will take it down.',
     'View your website',pairs,f'Want this live for {short}?',f'Shall I keep the preview up for {short}, or take it down?')
FI='A few days ago I sent you a free concept website for {n}, built from what you already list publicly. Here is what it does for you, in case the first email got buried.'
fu('uk_fu_cleaning','cleaning-services-coventry-leamington-spa','Cleaning Services Coventry Ltd','Cleaning Services Coventry',FI.format(n='Cleaning Services Coventry Ltd'),
 [("Without a site of your own, someone who hears your name has nowhere to look you up.","One page you can share by link, with home, office, end-of-tenancy and deep cleaning laid out clearly."),
  ("A phone number alone does not show what you cover.","Each type of clean has its own block, so a visitor sees the range in a few seconds."),
  ("Questions and bookings depend on people finding your contact details first.","Your number, 07970 346549, and your email are on every page, with one tap to call.")])
fu('uk_fu_gd','g-and-d-handyman-leicester','G&D Handyman','G&D Handyman',FI.format(n='G&D Handyman'),
 [("Without a site of your own, someone who hears your name has nowhere to look you up.","One page you can share by link, with plumbing and electrical call-outs, painting, flooring, cleaning, lawn mowing and furniture assembly."),
  ("Your prices are worth showing up front, and they are hard to find on a free page.","Your published labour prices, from £50 an hour for call-outs, sit beside each service."),
  ("Questions and jobs depend on people finding your contact details first.","Your number, 07438 241611, and your email are on every page, with one tap to call.")])
fu('uk_fu_aelec','a-electrician-manchester','A Electrician','A Electrician',FI.format(n='A Electrician'),
 [("Without a site of your own, someone who hears your name has nowhere to look you up.","One page you can share by link, with full rewiring, new circuits and fuse board upgrades laid out clearly."),
  ("A phone number alone does not show the kind of jobs you take.","Each type of work has its own block, so a visitor sees what you do in a few seconds."),
  ("Enquiries depend on people finding your contact details first.","Your number, 07782 504962, and your email are on every page, with one tap to call.")])
LN=[("No website of your own yet.","{a}"),("Hard to see what you offer at a glance.","{b}"),("Customers have to find your number first.","Your number, {p}, on every page.")]
co('uk_co_blays','blays-plumbing-heating-leeds',"Blay's Plumbing & Heating Ltd","Blay's Plumbing & Heating",
 [("No website of your own yet.","Gas Safe plumbing and heating for Leeds and West Yorkshire on one page."),("Hard to see services at a glance.","Boiler installation, servicing, central heating, unvented cylinders and bathrooms, listed clearly."),("Customers have to find your number first.","Your number, 07796 923777, on every page.")])
co('uk_co_sleek','sleek-snouts-dog-grooming-chesterfield','Sleek Snouts Dog Grooming','Sleek Snouts Dog Grooming',
 [("No website of your own yet.","1-2-1 dog grooming in Chesterfield on one page."),("Hard to see how to book.","A clear way to get in touch for an appointment."),("Customers have to find your number first.","Your number, 07985 120999, on every page.")])
