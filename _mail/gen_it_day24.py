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
def fu(key,slug,biz,short,pairs3):
    make(key,slug,biz,'Re: Un sito web per '+short,f'UN SITO GRATUITO PER {short.upper()}, ANCORA QUI','Tre cose che il sito',f'fa per {short}.',
     f'Alcuni giorni fa Le ho inviato un sito di prova gratuito per {short}, creato con ciò che avete già pubblicato. Ecco che cosa fa per la Sua attività, nel caso la prima email Le fosse sfuggita.',
     'Veda il suo sito',pairs3,f'Vuole il sito di {short} online?',
     f'Le interessa? Risponda «sì» a questa email e Le invierò i prossimi passi per {short}.')

G1=lambda s:f"Senza un sito proprio, chi sente il nome di {s} non ha un posto dove cercarla."
G2="Un numero di telefono e un'email da soli non mostrano quante cose sapete fare."
G3="Chi vi cerca deve prima trovare i vostri recapiti."
fu('it_fu_nifra','nifra-servizi-bari','NIFRA servizi','NIFRA servizi',
 [(G1('NIFRA servizi'),"Una pagina da condividere con un link, con sgomberi, traslochi, pulizie, facchinaggio e trasporti e disinfestazioni."),
  (G2,"Ogni servizio ha il suo blocco, così chi cerca uno sgombero o un trasloco a Bari e provincia capisce subito che se ne occupa NIFRA."),
  (G3,"Il numero 389 519 6922 e Bari sono su ogni pagina, con un tocco per chiamare.")])
fu('it_fu_edil','edil-service-ristrutturazioni-torino','Edil Service Ristrutturazioni','Edil Service Ristrutturazioni',
 [(G1('Edil Service Ristrutturazioni'),"Una pagina da condividere con un link, con ristrutturazione bagni, impianti, pavimenti e rivestimenti, porte e finestre, isolamento, climatizzazione e caldaie."),
  (G2,"Ogni lavoro ha il suo blocco, così chi deve rifare un bagno o cambiare le finestre vede subito che potete occuparvene."),
  (G3,"Gli orari (lunedì-venerdì 8:00-17:00) e il numero 011 427 8254 sono su ogni pagina, con un tocco per chiamare.")])
fu('it_fu_leader','autoscuola-leader-perugia','Autoscuola Leader','Autoscuola Leader',
 [(G1('Autoscuola Leader'),"Una pagina da condividere con un link, con informazioni sui corsi, orari di apertura e dove siete a Ponte Pattoli."),
  ("Un numero di telefono e un'email da soli non dicono quando siete aperti.","Gli orari (lunedì-venerdì 16:00-19:30, sabato chiuso) sono scritti chiaramente, senza dover telefonare per saperli."),
  (G3,"Il numero 075 694397 e l'indirizzo in Via del Pino 80, Ponte Pattoli, sono su ogni pagina, con un tocco per chiamare.")])
fu('it_fu_shinici','shinici-hair-nail-bologna','Shinici Hair & Nail','Shinici Hair & Nail',
 [(G1('Shinici Hair & Nail'),"Una pagina da condividere con un link, con taglio donna e piega, taglio uomo, colore e schiariture e trattamenti."),
  (G2,"Ogni servizio ha il suo blocco, dal taglio uomo al colore, così chi vi cerca vede subito che cosa offrite."),
  (G3,"Gli orari (lunedì-sabato 9:00-20:00), il numero 333 444 7015 e Via San Vitale 40/A, Bologna, sono su ogni pagina.")])
