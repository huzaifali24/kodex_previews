import json,re,hashlib,urllib.parse,html
T=open('_tools/email_template.html').read()
BASE='https://huzaifali24.github.io/kodex_previews/'
FOOT='This is a one-time promotional email from KodeX Solution, Garden West Area, Karachi 74500, Pakistan. Reply "stop" and we will not email you again.'
PRICE='Christmas deal: 50% off all services. Complete site from $150 instead of $300, one-time. Offer ends 5 January 2027.'
def fill(d):
    h=T
    for k,v in d.items():
        h=h.replace('{{'+k+'}}',html.escape(v,quote=False) if k not in('PREVIEW_URL','IMAGE_URL') else v)
    assert '{{' not in h, re.findall(r'\{\{\w+\}\}',h)
    return h
def make(key,slug,biz,subject,pill,hs,he,intro,btn,pairs,cta,closing,host=None):
    url=BASE+slug+'/'
    d=dict(LANG='en',SUBJECT=subject,PREHEADER=intro[:88],PILL=pill,HEADLINE_START=hs,HEADLINE_END=he,INTRO=intro,
      BUTTON_TEXT=btn,PREVIEW_URL=url,PREVIEW_NOTE='Concept preview, not live',PREVIEW_HOST='huzaifali24.github.io/kodex_previews/'+slug,
      IMAGE_URL=url+'preview.jpg',IMAGE_ALT='Preview of the website concept for '+biz,
      PROBLEM_1=pairs[0][0],SOLUTION_1=pairs[0][1],PROBLEM_2=pairs[1][0],SOLUTION_2=pairs[1][1],PROBLEM_3=pairs[2][0],SOLUTION_3=pairs[2][1],
      CTA_TITLE=cta,PRICE_LINE=PRICE,CTA_BUTTON='Yes, send the next steps',
      BUSINESS_ENC=urllib.parse.quote(re.sub(r"[&']",'',biz)),CLOSING_QUESTION=closing,FOOTER=FOOT)
    h=fill(d)
    text=f"""{hs} {he}

{intro}

Your free preview: {url}

"""+"\n".join(f"- {p}\n  -> {s}" for p,s in pairs)+f"""

{cta} {PRICE}
Reply YES and I will send the next steps, or message us on WhatsApp: https://wa.me/923341247822

{closing}

Huzaifa Ali
KodeX Solution
www.kodexsolution.com | hello@kodexsolution.com

{FOOT}
"""
    open(f'_mail/{key}.html','w').write(h); open(f'_mail/{key}.txt','w').write(text)
    print(key,len(h),hashlib.sha256(h.encode()).hexdigest(),hashlib.sha256(text.encode()).hexdigest())
    return d

# ---------- first emails ----------
def first(key,slug,biz,short,src,fact,services,pairs3,closing):
    make(key,slug,biz,f'A website for {short}',f'WE BUILT A FREE SITE FOR {short.upper()}',
      'You have a page.',f'Now get a site of your own.',
      f'I found {biz} on its own free page ({src}), which is not on a domain of your own. So I built a free concept website from what you already publish: {fact}',
      'View your website',pairs3,f'Want this live for {short}?',closing)
first('walters','walters-electrical-easley','Walters Electrical, LLC','Walters Electrical','walterselectrical2.wixsite.com',
 'repairs, panel upgrades, rewires, EV chargers and real estate repairs in Easley.',None,
 [("Your page sits on a free address (walterselectrical2.wixsite.com), which is hard to remember or say over the phone.","The concept is built for a domain of your own, so a customer in Easley can type it and you can put it on a truck or a card."),
  ("A free-builder page carries a template look, not your own.","The demo is designed around Walters Electrical: repairs, panel upgrades, rewires, EV chargers and real estate punch lists, each as its own clear service."),
  ("Without your own domain you cannot have an email address like you@yourbusiness.","Your phone, 864-965-8581, and your email sit on every page, with Powdersville, Piedmont, Greenville and Anderson named as areas you serve.")],
 'Would you like Walters Electrical live on its own domain?')
first('saywatt','say-watt-electric-schuylerville','Say Watt Electric & General Contracting LLC','Say Watt Electric','saywattelectric.wixsite.com',
 'electrical work, decks and remodels, and 24-hour emergency service in Schuylerville.',None,
 [("Your page sits on a free address (saywattelectric.wixsite.com), which is hard to remember or say over the phone.","The concept is built for a domain of your own, so people in Schuylerville can type your name and find you."),
  ("A free-builder page carries a template look, not your own.","The demo separates your electrical work, decks and remodels, and puts 24-hour emergency service up front."),
  ("Without your own domain you cannot have an email address like you@yourbusiness.","Your hours, Mon-Fri 7am-7pm and Sat 10am-2pm, and your number, (518) 858-4459, are on every page.")],
 'Would you like Say Watt Electric live on its own domain?')
first('hutchison','hutchison-lawn-care-and-landscaping-heber-springs','Hutchison Lawn Care & Landscaping LLC','Hutchison Lawn Care','hutchisonlawnandla.wixsite.com',
 'lawn mowing, landscaping design and maintenance across Cleburne County.',None,
 [("Your page sits on a free address (hutchisonlawnandla.wixsite.com), which is hard to remember or say over the phone.","The concept is built for a domain of your own, so a neighbor in Heber Springs can type it and find you."),
  ("A free-builder page carries a template look, not your own.","The demo is designed around Hutchison Lawn Care: weekly or bi-weekly mowing, maintenance-free landscaping, and design and upkeep."),
  ("Without your own domain you cannot have an email address like you@yourbusiness.","Your number, (815) 735-1396, your address and the Cleburne County service area are on every page.")],
 'Would you like Hutchison Lawn Care live on its own domain?')
first('gradys','gradys-mobile-auto-detailing-redmond','Grady\'s Mobile Auto Detailing LLC','Grady\'s Mobile Auto Detailing','gradysdetailing1.wixsite.com',
 'detailing for cars, trucks, motorcycles, semis and farm equipment in Redmond and Bend.',None,
 [("Your page sits on a free address (gradysdetailing1.wixsite.com), which is hard to remember or say over the phone.","The concept is built for a domain of your own, so a customer in Redmond or Bend can type it and book."),
  ("A free-builder page carries a template look, not your own.","The demo is designed around Grady's: cars and trucks, motorcycles, semis and farm equipment, each clearly listed."),
  ("Without your own domain you cannot have an email address like you@yourbusiness.","Your number, 541-980-7314, and the fact that you come to the customer are on every page.")],
 'Would you like Grady\'s live on its own domain?')
first('schneider','schneider-cleaning-langhorne','Schneider Cleaning, LLC','Schneider Cleaning','schneidercleaning.wixsite.com',
 'home, office, salon and move-in/move-out cleaning in Langhorne.',None,
 [("Your page sits on a free address (schneidercleaning.wixsite.com), which is hard to remember or say over the phone.","The concept is built for a domain of your own, so a customer in Langhorne can type it and find you."),
  ("A free-builder page carries a template look, not your own.","The demo is designed around Schneider Cleaning: residential, office, salon and barber shop, move-in/move-out, deep and green cleaning."),
  ("Without your own domain you cannot have an email address like you@yourbusiness.","Your number, 267-778-7870, and the discounts for fire, police, military and senior customers are on the page.")],
 'Would you like Schneider Cleaning live on its own domain?')
