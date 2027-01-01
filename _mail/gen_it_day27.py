import json,re,hashlib,urllib.parse,html,os
os.chdir('/home/claude/kodex_previews')
T=open('_tools/email_template.html').read()
BASE='https://huzaifali24.github.io/kodex_previews/'
FOOT='Questa è una singola email promozionale di KodeX Solution, Garden West Area, Karachi, 74500, Pakistan. Risponda "annulla iscrizione" e non le scriveremo più.'
PRICE="Offerta di Natale: 50% di sconto su tutti i servizi. Sito completo da €175 invece di €350, una tantum. L'offerta termina il 5 gennaio 2027."
TR=[('YOUR FREE PREVIEW','LA SUA ANTEPRIMA GRATUITA'),('Built from your real business details','Creata con i dati reali della sua attività'),
('PROBLEM &rarr; SOLUTION','PROBLEMA &rarr; SOLUZIONE'),('What it costs you, and how we fix it','Cosa le costa e come lo risolviamo'),
('PROBLEM 0','PROBLEMA 0'),('OUR SOLUTION 0','LA NOSTRA SOLUZIONE 0'),('Or message us on WhatsApp','Oppure ci scriva su WhatsApp'),
('OUR WORK','I NOSTRI LAVORI'),('Clients we have worked with','Clienti con cui abbiamo lavorato'),('WHAT WE DO','COSA FACCIAMO'),('Our services','I nostri servizi'),
('>Web Development<','>Sviluppo web<'),('>Ecommerce Stores<','>E-commerce<'),('>AI Automation<','>Automazione con IA<'),('>Custom Software<','>Software su misura<'),
('>SaaS Development<','>Sviluppo SaaS<'),('>Mobile Apps<','>App mobile<'),('>Brand Identity<','>Identità di marca<'),('>Content Marketing<','>Content marketing<'),
('>Video Editing<','>Montaggio video<'),('>Apparel Graphics<','>Grafica per abbigliamento<'),('See all services &rarr;','Vedi tutti i servizi &rarr;'),
('Projects delivered','Progetti consegnati'),('Brands worked with','Marchi con cui abbiamo lavorato'),('Services offered','Servizi offerti'),
('Yes%2C%20send%20me%20the%20next%20steps%20for%20','S%C3%AC%2C%20mi%20invii%20i%20prossimi%20passi%20per%20'),
('Hi%20Huzaifa%2C%20please%20send%20me%20the%20next%20steps.','Buongiorno%20Huzaifa%2C%20mi%20invii%20i%20prossimi%20passi.'),
('Hi%20KodeX%2C%20I%20got%20your%20email%20about%20','Buongiorno%2C%20ho%20ricevuto%20la%20vostra%20email%20su%20')]
def fill(d):
    h=T
    for k,v in d.items():
        h=h.replace('{{'+k+'}}',html.escape(v,quote=False) if k not in('PREVIEW_URL','IMAGE_URL') else v)
    assert '{{' not in h, re.findall(r'\{\{\w+\}\}',h)
    for a,b in TR: h=h.replace(a,b)
    return h
def make(key,slug,biz,subject,pill,hs,he,intro,btn,pairs,cta,closing,cta_btn='Sì, mi invii i prossimi passi'):
    url=BASE+slug+'/'
    d=dict(LANG='it',SUBJECT=subject,PREHEADER=intro[:88],PILL=pill,HEADLINE_START=hs,HEADLINE_END=he,INTRO=intro,
      BUTTON_TEXT=btn,PREVIEW_URL=url,PREVIEW_NOTE='Anteprima di concept, non online',PREVIEW_HOST='huzaifali24.github.io/kodex_previews/'+slug,
      IMAGE_URL=url+'preview.jpg',IMAGE_ALT='Anteprima del sito di '+biz,
      PROBLEM_1=pairs[0][0],SOLUTION_1=pairs[0][1],PROBLEM_2=pairs[1][0],SOLUTION_2=pairs[1][1],PROBLEM_3=pairs[2][0],SOLUTION_3=pairs[2][1],
      CTA_TITLE=cta,PRICE_LINE=PRICE,CTA_BUTTON=cta_btn,
      BUSINESS_ENC=urllib.parse.quote(re.sub(r"[&']",'',biz)),CLOSING_QUESTION=closing,FOOTER=FOOT)
    h=fill(d)
    text=f"""Gentile {biz},

{intro}

"""+"\n".join(f"- {p}\n  -> {s}" for p,s in pairs)+f"""

Anteprima gratuita: {url}

{PRICE}

{closing}

Cordiali saluti,
Huzaifa Ali
KodeX Solution
hello@kodexsolution.com | www.kodexsolution.com

{FOOT}
"""
    open(f'_mail/{key}.html','w').write(h); open(f'_mail/{key}.txt','w').write(text)
    print(key,len(h),hashlib.sha256(h.encode()).hexdigest(),hashlib.sha256(text.encode()).hexdigest())

G=[("La Sua pagina attuale si trova su un indirizzo gratuito di Wix, difficile da ricordare e da riportare su un biglietto da visita o su un furgone.",
    "Un sito con il nome di Trevisani snc e una sezione per ogni gruppo di lavori: tinteggiature e verniciature, cartongesso, resine, pulizie e sanificazioni."),
   ("Sulla pagina attuale i lavori sono un elenco di voci, senza una riga che spieghi che cosa comprende ciascuno.",
    "Ogni lavoro ha il suo blocco con una frase chiara, dal risanamento delle murature (idrosabbiatura, malte deumidificanti, trattamenti idrofobici) ai pavimenti in resina."),
   ("Da telefono, chiamare o chiedere un preventivo dovrebbe richiedere un solo tocco.",
    "Il numero 348 564 4842, l'indirizzo in Via Don Carlo Murena 9, Casale Litta, e l'email info@trevisanisnc.it sono su ogni pagina, con un tocco per chiamare.")]
make('it27_trevisani','trevisani-snc-casale-litta','Trevisani snc','Un sito web per Trevisani snc',
 'UN SITO GRATUITO PER TREVISANI SNC','Abbiamo preparato un sito','per Trevisani snc.',
 "Ho visto la Sua pagina gratuita su Wix e ho preparato, senza impegno, un sito di prova con i lavori che già pubblica: imbiancature, verniciature, cartongesso, pavimenti in resina, pulizie e sanificazioni.",
 'Veda il suo sito',G,'Vuole il sito di Trevisani snc online?',
 "Le interessa? Risponda «sì» a questa email e Le invierò i prossimi passi; se preferisce di no, risponda «no grazie» e rimuoverò l'anteprima.")
