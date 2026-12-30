import os
os.chdir('/home/claude/kodex_previews')
src=open('_mail/gen.py').read().split('# ---------- first emails')[0]
exec(src)
def first(key,slug,biz,short,srcdom,fact,pairs3,closing):
    make(key,slug,biz,f'A website for {short}',f'WE BUILT A FREE SITE FOR {short.upper()}',
      'You have a page.','Now get a site of your own.',
      f'I found {biz} on its own free page ({srcdom}), which is not on a domain of your own. So I built a free concept website from what you already publish: {fact}',
      'View your website',pairs3,f'Want this live for {short}?',closing)
first('us29_lr','lr-concrete-des-moines','LR Concrete','LR Concrete','lrconcretedesmoines.godaddysites.com',
 'driveways, patios, sidewalks, concrete repair and steps in Des Moines.',
 [("Your page sits on a free address (lrconcretedesmoines.godaddysites.com), which is hard to remember or say over the phone.","The concept is built for a domain of your own, so a homeowner in Des Moines can type it and you can put it on a truck or a card."),
  ("A free-builder page carries a template look, not your own.","The demo is designed around LR Concrete: driveways, patios, sidewalks, repairs and steps, each as its own clear service."),
  ("Without your own domain you cannot have an email address like you@yourbusiness.","Your phone, 515-414-5863, your email and your hours, Mon-Fri 9am-5pm, sit on every page.")],
 'Would you like LR Concrete live on its own domain?')
first('us29_ninja','ninja-hauling-fulton','Ninja Hauling LLC','Ninja Hauling','ninjahaulingllc.godaddysites.com',
 'dumpster rental, junk and debris removal, cleanouts, gravel, mulch and dirt, and mini excavator work in Fulton.',
 [("Your page sits on a free address (ninjahaulingllc.godaddysites.com), which is hard to remember or say over the phone.","The concept is built for a domain of your own, so people in Fulton can type it and you can put it on a truck or a card."),
  ("A free-builder page carries a template look, not your own.","The demo is designed around Ninja Hauling: dumpster rental, junk removal, cleanouts and excavator work, each as its own clear service."),
  ("Without your own domain you cannot have an email address like you@yourbusiness.","Your phone, 573-220-2144, your email and your hours, Mon-Fri 7am-7pm and Sat 8am-5pm, sit on every page.")],
 'Would you like Ninja Hauling live on its own domain?')
first('us29_valley','valley-tree-care-lompoc','Valley Tree Care LLC','Valley Tree Care','valleytreecarellc.godaddysites.com',
 'tree trimming and tree services in Lompoc.',
 [("Your page sits on a free address (valleytreecarellc.godaddysites.com), which is hard to remember or say over the phone.","The concept is built for a domain of your own, so a homeowner in Lompoc can type it and you can put it on a truck or a card."),
  ("A free-builder page carries a template look, not your own.","The demo is designed around Valley Tree Care: tree trimming and tree services, with a clear way to ask for a quote."),
  ("Without your own domain you cannot have an email address like you@yourbusiness.","Your phone, (805) 363-6859, and your email sit on every page, with one tap to call.")],
 'Would you like Valley Tree Care live on its own domain?')
