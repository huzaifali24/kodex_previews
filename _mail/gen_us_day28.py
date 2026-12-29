import sys,os
os.chdir('/home/claude/kodex_previews')
src=open('_mail/gen.py').read().split('# ---------- first emails')[0]
exec(src)
def fu(key,slug,biz,short,intro,pairs):
    make(key,slug,biz,'Re: A website for '+short,f'A FREE SITE FOR {short.upper()}, STILL HERE','Three things your site',f'does for {short}.',intro,'View your website',pairs,f'Want this live for {short}?',f'Shall I send the next steps for {short}?')
FI='A few days ago I sent you a free concept website for {n}, built from what you already list publicly. Here is what it does for you, in case the first email got buried.'
fu('us28_fu_moonlite','moonlite-crafters-larimore','Moonlite Crafters','Moonlite Crafters',FI.format(n='Moonlite Crafters'),
 [("Without a website, someone who hears your name has nowhere to look you up.","One page you can share by link, with recycled sweater mittens, fleece blankets, hanging kitchen towels and bottle cap keepsakes."),
  ("A phone number and email alone do not show what you make.","Each product has its own block, so a visitor sees the range in a few seconds."),
  ("Questions and orders depend on people finding your contact details first.","Your number, 218-779-6680, and your email are on every page, with one tap to call.")])
fu('us28_fu_doodles','doodles-and-dips-minot','Doodles and Dips','Doodles and Dips',FI.format(n='Doodles and Dips'),
 [("Without a website, someone who hears your name has nowhere to look you up.","One page you can share by link, with your dry dip mixes, wholesale and local shops laid out clearly."),
  ("A phone number and email alone do not show what you make.","Each part of what you offer has its own block, so a visitor sees it in a few seconds."),
  ("Orders depend on people finding your contact details first.","Your number, 701-240-7928, and your email are on every page, with one tap to call.")])
