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
def fu(key,slug,biz,short,intro,pairs):
    make(key,slug,biz,'Re: A website for '+short,f'A FREE SITE FOR {short.upper()}, STILL HERE','Three things your site',f'does for {short}.',intro,'View your website',pairs,f'Want this live for {short}?',f'Shall I send the next steps for {short}?')
def co(key,slug,biz,short,pairs):
    make(key,slug,biz,'Re: A website for '+short,f'A LAST NOTE ABOUT {short.upper()}','A last note','about your free site.',
     f'This is my last note, I will not keep emailing. The free concept site I built for {short} is still up at the link. If you would like it live on its own domain, reply YES. If not, reply "no thanks" and I will take it down.',
     'View your website',pairs,f'Want this live for {short}?',f'Shall I keep the preview up for {short}, or take it down?')
FI='A few days ago I sent you a free concept website for {n}, built from what you already list publicly. Here is what it does for you, in case the first email got buried.'
def trio(a,b,p): return [("No website of your own yet.",a),("Hard to see what you offer at a glance.",b),("Customers have to find your number first.",f"Your number, {p}, on every page.")]
if __name__=='__main__' or True:
    fu('uk28_fu_comfy','comfy-tails-pet-services-sunderland','Comfy Tails Pet Services','Comfy Tails Pet Services',FI.format(n='Comfy Tails Pet Services'),
     [("Without a site of your own, someone who hears your name has nowhere to look you up.","One page you can share by link, with solo and group walks, home boarding at £35 a day and 20-minute visits at £10."),
      ("Your prices are worth showing up front, and they are hard to find on a free page.","Your published prices sit beside each service, so a new customer knows what to expect."),
      ("Enquiries depend on people finding your contact details first.","Your number, 07460 428070, and your email are on every page, with one tap to call.")])
    fu('uk28_fu_pawsaround','paws-around-pet-care-nantwich','Paws Around Pet Care','Paws Around Pet Care',FI.format(n='Paws Around Pet Care'),
     [("Without a site of your own, someone who hears your name has nowhere to look you up.","One page you can share by link, with dog walking from £9, pet sitting, puppy sitting and cat visits."),
      ("Your prices and hours are worth showing up front, and they are hard to find on a free page.","Your walk prices and your hours, Mon-Fri 8am-6pm, sit beside each service."),
      ("Enquiries depend on people finding your contact details first.","Your number, 07713 901495, and your email are on every page, with one tap to call.")])
    fu('uk28_fu_walkiees','walkiees-rustington','Walkiees','Walkiees',FI.format(n='Walkiees'),
     [("Without a site of your own, someone who hears your name has nowhere to look you up.","One page you can share by link, with small group walks from £15, one-to-one walks from £20 and socialisation."),
      ("Your prices are worth showing up front, and they are hard to find on a free page.","Your published prices, £15 for a small group walk, £25 for two dogs from one home and £20 one-to-one, sit beside each service."),
      ("Enquiries depend on people finding your contact details first.","Your number, 07967 889151, and your email are on every page, with one tap to call.")])
    co('uk28_co_groomery','the-groomery-gloucester','The Groomery','The Groomery',trio("Your grooming salon at 1A Stanway Road, Coney Hill, on one page.","Grooming for every breed, collection and drop-off, and out-of-hours times on request, listed clearly.","07934 753288"))

if __name__=='__main__':
    H='shafick-electrical-solutions.ueniweb.com'
    first('uk28_shafick','shafick-electrical-solutions-wolverhampton','Shafick Electrical Solutions','Shafick Electrical Solutions',H,
     'rewiring, consumer unit upgrades, landlord certificates and fault finding in Wolverhampton and Birmingham.',
     pairs(H,'Wolverhampton or Birmingham','The demo is designed around Shafick Electrical Solutions: rewiring, consumer unit upgrades from £550, landlord certificates (EICR) at £150, and fault finding, each clearly listed.','Your hours, Mon-Fri 8am-6pm and Sat 8:30am-2:30pm, and your number, 07894 310454, are on every page.'),
     'Would you like Shafick Electrical Solutions live on its own domain?')
    H='graham-hill-electrics.ueniweb.com'
    first('uk28_ghill','graham-hill-electrics-nottingham','Graham Hill Electrics','Graham Hill Electrics',H,
     'rewiring, fuse board upgrades, NICEIC reports, PAT testing and fault finding in Nottingham.',
     pairs(H,'Nottingham','The demo is designed around Graham Hill Electrics: rewiring, fuse board upgrades, NICEIC reports, PAT testing and fault finding, each as its own clear service.','Your hours, Mon-Fri 9am-6pm, and your number, 07583 758747, are on every page.'),
     'Would you like Graham Hill Electrics live on its own domain?')
    H='a1-groundwork-sheffield.ueniweb.com'
    first('uk28_a1','a1-groundwork-sheffield','A1 Groundwork Sheffield','A1 Groundwork Sheffield',H,
     'fencing, paving, patios, decking, drives and garden design in Sheffield and South Yorkshire.',
     pairs(H,'Sheffield or South Yorkshire','The demo is designed around A1 Groundwork Sheffield: fencing, paving and patios, decking, drives, turf, walls and garden design, each clearly listed.','Your number, 07399 693355, and your email are on every page, with one tap to call.'),
     'Would you like A1 Groundwork Sheffield live on its own domain?')
    H='lrj-heating.ueniweb.com'
    first('uk28_lrj','lrj-heating-pontypridd','LRJ Heating','LRJ Heating',H,
     'gas central heating, boiler installs, servicing and repairs, and plumbing in Pontypridd.',
     pairs(H,'Pontypridd','The demo is designed around LRJ Heating: gas central heating, boilers, plumbing, drainage, water softeners and maintenance plans, each clearly listed.','Your hours, Mon-Fri 9am-5pm and Sat 9:30am-2:30pm, and your number, 07741 287088, are on every page.'),
     'Would you like LRJ Heating live on its own domain?')
    H='pw-electrical-shaftesbury.ueniweb.com'
    first('uk28_pw','pw-electrical-shaftesbury','Pw Electrical','Pw Electrical',H,
     'rewiring, fuse boards, electric heating, security systems and CCTV in Shaftesbury.',
     pairs(H,'Shaftesbury','The demo is designed around Pw Electrical: rewiring, fuse boards, electric central and underfloor heating, security systems and CCTV, and commercial and data cabling, each clearly listed.','Your hours, Mon-Fri 8:30am-5pm, and your number, 07969 673831, are on every page.'),
     'Would you like Pw Electrical live on its own domain?')
