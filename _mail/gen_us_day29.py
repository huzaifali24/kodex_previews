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
A="Without a website, someone who hears your name has nowhere to look you up."
B="A phone number and email alone do not show what you do."
C="Calls and quotes depend on people finding your number first."
def call(num): return f"Your number, {num}, and your email are on every page, with one tap to call."
fu('us29_fu_sewer','sewer-ratz-plumbing-wichita','Sewer Ratz Plumbing LLC','Sewer Ratz Plumbing',
 [(A,"One page you can share by link, with drain cleaning, sewer cleaning, water heaters, sump pumps, garbage disposals and faucets laid out clearly."),(B,"Each service has its own block, so a visitor sees the range in a few seconds."),(C,call('(316) 200-9588'))])
fu('us29_fu_coldco','cold-co-mechanical-houston','Cold-co Mechanical Services','Cold-co Mechanical',
 [(A,"One page you can share by link, with AC installation, maintenance, repair and heating services laid out clearly."),(B,"Each service has its own block, so a visitor sees the range in a few seconds."),(C,call('346-636-9714'))])
fu('us29_fu_manuels','manuels-auto-repair-fredericksburg',"Manuel's Auto Repair","Manuel's Auto Repair",
 [(A,"One page you can share by link, with body work repair, vehicle customization and preventative maintenance laid out clearly."),("Customers want to know when you are open and where to find you.","Your hours, Mon-Fri 9am-5pm and Sat 9am-3pm, and your Potomac Creek Dr address are on every page."),(C,call('(540) 602-7516'))])
fu('us29_fu_maldonado','maldonado-painting-gilberts','Maldonado Painting','Maldonado Painting',
 [(A,"One page you can share by link, with residential, interior and exterior painting and power washing laid out clearly."),(B,"Each service has its own block, so a visitor sees the range in a few seconds."),(C,call('847-331-9088'))])
fu('us29_fu_vicksburg','vicksburg-cooling-and-heating-vicksburg','Vicksburg Cooling & Heating, Inc','Vicksburg Cooling & Heating',
 [(A,"One page you can share by link, with air conditioning repair, heating repair, HVAC system replacement and preventive maintenance laid out clearly."),("Customers want to know where to find you.","Your address, 4397 Mt. Alban Rd., is on every page."),(C,call('(601) 636-3193'))])
N="No website of your own yet."
co('us29_co_dough','dough-and-joe-cresco','Dough & Joe','Dough & Joe',
 [(N,"Doughnuts, cookies, pastries, breads and cakes on one page."),("Hard to see the range at a glance.","Doughnuts, cookies and pastries, breads and buns, cakes and coffee, listed clearly."),("Customers have to find your number first.","Your number, 563-547-2811, on every page.")])
co('us29_co_grami','grami-caffe-malverne','GRAMI Caffé','GRAMI Caffé',
 [(N,"Savory pies, Greek sweets and coffee on one page."),("Hard to see the range at a glance.","Savory pies, Greek sweets, the bakery case, coffee and Greek yogurt, listed clearly."),("Customers have to find your number first.","Your number, (516) 788-0385, on every page.")])
co('us29_co_westafrican','west-african-cuisine-grand-forks','West African Cuisine','West African Cuisine',
 [(N,"Jollof rice, suya, soups and fufu on one page."),("Hard to see the menu at a glance.","Jollof rice, suya, soups and fufu, stews, attieke and couscous, and kala, listed clearly."),("Customers have to find your number first.","Your number, (701) 213-8699, on every page.")])
