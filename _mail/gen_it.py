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
fu('it_fu_fast','fast-impianti-arezzo','Fast Impianti S.r.l.','Fast Impianti',
 [(G1('Fast Impianti'),"Una pagina da condividere con un link, con impianti idraulici, climatizzazione e riscaldamento, energie rinnovabili e impianti elettrici e TV."),
  (G2,"Ogni servizio ha il suo blocco, dalla ricerca delle perdite d'acqua al fotovoltaico, così chi visita vede la gamma in pochi secondi."),
  (G3,"Il numero 335 578 8459 e l'indirizzo in Località Vitiano 8, Arezzo sono su ogni pagina, con un tocco per chiamare.")])
fu('it_fu_unuomo','un-uomo-x-casa-monticello-conte-otto','Un uomo x casa','Un uomo x casa',
 [(G1('Un uomo x casa'),"Una pagina da condividere con un link, con giardinaggio, tinteggiature, traslochi e sgomberi, lavori edili e lavori su impianti."),
  (G2,"Ogni attività ha il suo blocco, dal taglio del prato e delle siepi ai lavori su mobili, porte e finestre."),
  (G3,"Il numero 328 864 8634 e Monticello Conte Otto sono su ogni pagina, con un tocco per chiamare.")])
fu('it_fu_merceria','merceria-e-sartoria-lecce','Merceria e Sartoria','Merceria e Sartoria',
 [(G1('Merceria e Sartoria'),"Una pagina da condividere con un link, con riparazioni e modifiche, abiti su misura, ricami personalizzati e merceria."),
  ("Un numero di telefono e un'email da soli non mostrano quello che sapete fare.","Ogni servizio ha il suo blocco, dalle cerniere e dagli orli ai ricami su richiesta."),
  (G3,"Gli orari (lunedì-sabato 9:00-13:00 e 16:00-20:00), il numero 0832 700658 e Viale Marconi 35 sono su ogni pagina.")])
fu('it_fu_sartwash','sart-e-wash-cosenza','Sart. & Wash','Sart. & Wash',
 [(G1('Sart. & Wash'),"Una pagina da condividere con un link, con lavaggio e lavanderia, sartoria e servizi di igiene."),
  ("Un numero di telefono e un'email da soli non mostrano che da voi si trovano lavanderia e sartoria insieme.","Ogni servizio ha il suo blocco, così chi visita capisce subito che può fare tutto in un solo posto."),
  (G3,"Il numero 351 511 2015 e l'indirizzo in Traversa corso G. Mazzini 252 M, Cosenza, sono su ogni pagina.")])
fu('it_fu_samy','centro-estetico-samy-verona','Centro Estetico Samy','Centro Estetico Samy',
 [(G1('Centro Estetico Samy'),"Una pagina da condividere con un link, con depilazione per donna e per uomo e la prenotazione per telefono."),
  ("Un numero di telefono e un'email da soli non mostrano i trattamenti che offrite.","Depilazione donna e depilazione uomo hanno ciascuna il proprio spazio, ben visibile."),
  (G3,"Gli orari (lunedì-venerdì 9:00-20:00, sabato 9:00-19:00), il numero 345 258 6544 e Via Golosine 129, Verona, sono su ogni pagina.")])
