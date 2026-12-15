# Genera index.html e i QR. Modifica SITE_URL se il tuo indirizzo GitHub Pages è diverso.
from hashlib import sha256
from pathlib import Path
from PIL import Image
import qrcode, html

SITE_URL = "https://lasfinge.github.io/"
WA_NUM = "393532317338"
WA_TEXT = "Ciao, vorrei ordinare:"
TEL = "012329679"

with Image.open('img/logo-menu.webp') as logo:
    LOGO_WIDTH, LOGO_HEIGHT = logo.size

P = "pomodoro, mozzarella"
menu = [
 ("pizze","Le nostre pizze","pizze.jpg",[
  ("Focaccia bianca","",3),("Marinara","pomodoro, aglio, origano",4),
  ("Biancaneve","mozzarella, basilico",5),("Margherita","pomodoro, mozzarella, basilico",5),
  ("Cipolla",P+", cipolla",7),("Funghi",P+", funghi",7),("Greca",P+", olive",7),
  ("Melanzana",P+", melanzane",7),("Napoletana",P+", acciughe",7),
  ("Patate",P+", patatine fritte*",7),("Rucola",P+", rucola",7),("Wurstel",P+", wurstel",7)],
  "* prodotto surgelato"),
 ("speciali","Pizze speciali","speciali.jpg",[
  ("Principessa",P+", wurstel, fontina",8),("Bismark",P+", prosciutto, uovo",8),
  ("Bufala","pomodoro, mozzarella di bufala",8),("Diavola",P+", salamino piccante",8),
  ("Donald Duck",P+", spinaci, gorgonzola",8),("Friarielli",P+", friarielli",8),
  ("Gorgonzola",P+", gorgonzola",8),("Maratona",P+", prosciutto, fontina",8),
  ("Prosciutto",P+", prosciutto cotto",8),("Prosciutto e funghi",P+", prosciutto, funghi",8),
  ("Parmigiana",P+", melanzane, parmigiano",8),("Romana",P+", olive nere, acciughe, capperi",8),
  ("Salsiccia",P+", salsiccia",8),("Tedesca",P+", uovo, wurstel",8),
  ("Tonno e cipolla",P+", tonno, cipolla",8),("Gustosa",P+", fontina, melanzane",8),
  ("Paesana",P+", salsiccia fresca, funghi",8),("Italia","pomodoro fresco, mozzarella, rucola",8),
  ("Vegetariana",P+", verdure di stagione",8),("Salsiccia e wurstel",P+", salsiccia, wurstel",8),
  ("Sfinge",P+", carne di kebab*",8),("Americana",P+", wurstel, patatine fritte*",8),
  ("Quattro formaggi",P+", formaggi misti",8),("Certosino","pomodoro fresco, stracchino, rucola",8),
  ("Acropoli",P+", salamino, prosciutto, funghi, fontina",8),
  ("Marsiglia",P+", cipolla, prosciutto, gorgonzola",8),
  ("Capricciosa",P+", prosciutto, funghi, olive, carciofini, salamino",8),
  ("Quattro stagioni",P+", carciofi, funghi, prosciutto cotto, olive",8),
  ("Simpatica",P+", fontina, funghi, olive, gorgonzola",8),
  ("Salsiccia e friarielli","mozzarella, salsiccia, friarielli",8),
  ("Sorpresa Mimmo","ingredienti a sorpresa",8),
  ("Pizza kebab speciale",P+", carne di kebab*, insalata, pomodoro, cipolla, salse",8)],""),
 ("calzoni","Calzoni","calzoni.jpg",[
  ("Calzone della casa",P+", prosciutto, funghi",8),
  ("Calzone Sfinge",P+", carne di kebab*",8)],""),
 ("maxi","Pizze Maxi Ø 46",None,[
  ("Pizza Maxi Margherita",P,10),("Pizza Maxi Kebab",P+", carne di kebab*, insalata, pomodoro, cipolla, salse",20),
  ("Pizza Maxi a scelta","a scelta tra le nostre pizze",20)],""),
 ("farinata","Farinata","farinata.jpg",[
  ("Classica","",3),("Prosciutto e fontina","",5),("Salamino picc. e gorgonzola","",5),("Salsiccia e friarielli","",5)],""),
 ("kebab","Kebab","kebab.jpg",[
  ("Kebab","kebab*, insalata, pomodoro, cipolla, verza, salse",5),
  ("Kebab Maxi arrotolato","kebab*, insalata, pomodoro, cipolla, verza, salse",8)],"Panino o arrotolato, a tua scelta"),
 ("panini","Panini e arrotolati",None,[
  ("Falafel","panino o arrotolato · falafel*, insalata, pomodoro, cipolla, verza, salse",5),
  ("Hamburger","carne di vitello*, insalata, pomodoro, cipolla, verza, salse",5),
  ("Hot dog","wurstel, salse",3)],""),
 ("tacos","Tacos","tacos.jpg",[
  ("Tacos kebab","kebab*, patatine fritte*, formaggio, salse a scelta",6),
  ("Tacos pollo","cotoletta di pollo*, patatine fritte*, formaggio, salse a scelta",6)],""),
 ("piatti","Piatti",None,[
  ("Piatto kebab","kebab*, insalata, pomodoro, cipolla, verza, patatine fritte*, salse",7),
  ("Piatto falafel","falafel*, insalata, pomodoro, cipolla, verza, patatine fritte*, salse",7),
  ("Piatto hamburger","hamburger*, insalata, pomodoro, cipolla, verza, patatine fritte*, salse",7),
  ("Piatto misto","salsiccia, hamburger, kebab*, insalata, pomodoro, cipolla, verza, salse",10)],""),
 ("menu-piatti","Menù piatti + Coca Cola",None,[
  ("Piatto kebab menù","",9),("Piatto falafel menù","",9),("Piatto hamburger menù","",9),
  ("Piatto chicken menù","",9),("Piatto misto menù","",11)],""),
 ("menu-panini","Menù panini + Coca Cola","menu-panini.jpg",[
  ("Arrotolato kebab menù","",8),("Panino kebab menù","",8),("Hot dog menù","",8),
  ("Hamburger menù","",8),("Panino chicken menù","",9),("Trancio pizza menù","",6)],"Con patatine fritte e Coca Cola"),
 ("snack","Snack e fritti","patatine.jpg",[("Patatine fritte","a porzione*",3)],""),
 ("dolci","Dolci",None,[("Focaccia Nutella","",5),("Baklava","",1)],""),
 ("bevande","Bevande",None,[
  ("Acqua in bottiglietta","50 cl",1),("The","",2),
  ("Bibite in lattina","33 cl · Coca Cola, Fanta, Sprite",2),("Coca Cola 1,5 lt","",3.5)],""),
]
nav = [("pizze","Le nostre pizze"),("speciali","Pizze speciali"),("calzoni","Calzoni"),("maxi","Pizze Maxi"),
       ("farinata","Farinata"),("kebab","Kebab"),("panini","Panini"),("tacos","Tacos"),("piatti","Piatti"),
       ("menu-piatti","Menù piatti"),("menu-panini","Menù panini"),("snack","Snack"),("dolci","Dolci"),
       ("bevande","Bevande"),("contatti","Contatti")]

def eur(v): return f"{v:,.2f}".replace(".", ",") + " €"
def esc(s): return html.escape(s)

secs=[]
for sid,title,img,items,note in menu:
    h=f'<section id="{sid}"><h2><span class="dia"></span>{esc(title)}<i></i></h2>'
    if note and not note.startswith('*'): h+=f'<p class="sub">{esc(note)}</p>'
    if img:
        path = Path('img') / img
        with Image.open(path) as photo:
            W, H = photo.size
        revision = sha256(path.read_bytes()).hexdigest()[:12]
    if img: h+=f'<figure class="ph{" sm" if img in ("speciali.jpg","farinata.jpg","patatine.jpg") else ""}"><img src="img/{img}?v={revision}" alt="{esc(title)}" width="{W}" height="{H}"></figure>'
    h+='<ul>'
    for n,d,p in items:
        h+=f'<li><div class="row"><b>{esc(n)}</b><span class="dots"></span><em>{eur(p)}</em></div>'
        if d: h+=f'<p>{esc(d)}</p>'
        h+='</li>'
    h+='</ul>'
    if note.startswith('*'): h+=f'<p class="foot">{esc(note)}</p>'
    h+='</section>'
    secs.append(h)

wa = f"https://wa.me/{WA_NUM}"
page=f'''<!doctype html>
<html lang="it"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>La Sfinge · Menù · Pizza &amp; Kebab a Lanzo Torinese</title>
<meta name="description" content="Menù di La Sfinge, pizza e kebab. Via Matteotti 32, Lanzo Torinese. Ordina su WhatsApp 353 231 7338.">
<meta property="og:title" content="La Sfinge · Pizza &amp; Kebab">
<meta property="og:description" content="Il nostro menù completo. Ordina su WhatsApp 353 231 7338.">
<meta property="og:image" content="img/hero.jpg">
<meta name="theme-color" content="#101010">
<link rel="icon" href="img/logo-menu.webp">
<style>
@font-face{{font-family:'Montserrat';src:url(fonts/montserrat-latin-400-normal.woff2) format('woff2');font-weight:400;font-display:swap}}
@font-face{{font-family:'Montserrat';src:url(fonts/montserrat-latin-700-normal.woff2) format('woff2');font-weight:700;font-display:swap}}
@font-face{{font-family:'Montserrat';src:url(fonts/montserrat-latin-800-normal.woff2) format('woff2');font-weight:800;font-display:swap}}
@font-face{{font-family:'Playfair';src:url(fonts/playfair-display-latin-600-italic.woff2) format('woff2');font-weight:600;font-style:italic;font-display:swap}}
:root{{--nero:#101010;--oro:#D4AF37;--verde:#76B83F;--bianco:#F5F5F0;--grigio:#C9C7BE}}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{scroll-padding-top:64px;-webkit-text-size-adjust:100%}}
body{{background:#0d0d0c;color:var(--bianco);font-family:'Montserrat',system-ui,sans-serif;-webkit-font-smoothing:antialiased;padding-bottom:84px}}
.wrap{{max-width:760px;margin:0 auto;padding:0 18px}}
header{{text-align:center;padding:28px 0 0;background:radial-gradient(120% 60% at 50% 0%,rgba(212,175,55,.16),transparent 65%)}}
header .logo{{width:min(56vw,260px);height:auto}}
header h1{{font-weight:800;font-size:clamp(30px,9vw,52px);letter-spacing:.5px;margin-top:6px}}
.slogan{{font-family:'Playfair';font-style:italic;font-weight:600;color:var(--oro);text-transform:uppercase;font-size:18px;margin-top:12px}}
.hero{{width:100%;aspect-ratio:2.2/1;object-fit:cover;display:block;margin-top:14px}}
.info{{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;font-size:13px;color:var(--grigio);margin:6px 0 4px}}
.info b{{color:var(--bianco);font-weight:700}}
nav{{position:sticky;top:0;z-index:10;background:#0d0d0c;border-bottom:1px solid rgba(212,175,55,.35)}}
nav .wrap{{position:relative;display:flex;overscroll-behavior-x:contain;-webkit-overflow-scrolling:touch;gap:8px;overflow-x:auto;padding:12px 18px;scrollbar-width:none}}
nav .wrap::-webkit-scrollbar{{display:none}}
nav a{{flex:none;color:var(--oro);text-decoration:none;font-weight:700;font-size:13px;letter-spacing:.4px;text-transform:uppercase;border:1px solid rgba(212,175,55,.55);padding:7px 12px;border-radius:999px;white-space:nowrap}}
nav a:active,nav a.on{{background:var(--oro);color:var(--nero)}}
section{{padding:26px 0 6px}}
h2{{font-weight:800;font-size:24px;color:var(--oro);text-transform:uppercase;letter-spacing:.4px;display:flex;align-items:center;gap:10px}}
.dia{{width:9px;height:9px;background:var(--verde);transform:rotate(45deg);flex:none}}
h2 i{{flex:1;height:1px;background:linear-gradient(90deg,var(--oro),transparent)}}
.sub,.foot{{font-size:13px;font-style:italic;color:var(--grigio);margin:6px 0 2px}}
.ph img{{width:100%;height:auto;border:1.5px solid var(--oro);margin:14px 0 6px;display:block;aspect-ratio:2/1;object-fit:cover}}
.ph.sm img{{width:62%;max-width:300px;aspect-ratio:auto;margin:14px auto 6px}}
section li{{padding:12px 0;border-bottom:1px solid rgba(212,175,55,.25)}}
section li:last-child{{border-bottom:none}}
.row{{display:flex;align-items:baseline;gap:8px}}
.row b{{font-weight:700;font-size:16px;text-transform:uppercase;letter-spacing:.2px}}
.dots{{flex:1;border-bottom:1.5px dotted rgba(212,175,55,.6);transform:translateY(-4px);min-width:10px}}
.row em{{font-style:normal;font-weight:800;font-size:16px;color:var(--oro);white-space:nowrap}}
section li p{{font-size:13.5px;font-style:italic;color:var(--grigio);margin-top:3px;line-height:1.4}}
.whatsapp-qr{{text-align:center;border-top:1px solid rgba(212,175,55,.25);margin-top:24px;padding-top:34px;padding-bottom:42px}}
.whatsapp-qr h3{{color:var(--oro);text-transform:uppercase;display:block;font-size:clamp(16px,4vw,20px);line-height:1.35;margin-bottom:18px}}
.whatsapp-qr a{{display:inline-block;vertical-align:top}}
.whatsapp-qr img{{display:block;background:#fff;padding:15px;border-radius:18px;image-rendering:pixelated}}
footer.wrap{{text-align:center;color:var(--grigio);font-size:12px;padding:26px 0 30px}}
.wa{{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(14px + env(safe-area-inset-bottom));z-index:20;display:flex;align-items:center;gap:10px;background:var(--verde);color:#0d0d0c;text-decoration:none;font-weight:800;font-size:16px;padding:14px 22px;border-radius:999px;box-shadow:0 4px 12px rgba(0,0,0,.45);white-space:nowrap}}
.wa svg{{width:22px;height:22px}}
.call{{color:var(--oro)}}
section ul{{list-style:none}}
#contatti dl{{margin-top:12px}}
#contatti dt{{padding-top:10px;font-size:11px;letter-spacing:2px;font-weight:700;color:var(--oro);text-transform:uppercase}}
#contatti dd{{border-bottom:1px solid rgba(212,175,55,.3);padding:3px 0 10px;font-weight:700;font-size:17px}}
#contatti a{{color:inherit}}
footer .logo{{width:70px;height:auto;opacity:.9}}
</style></head><body>
<header>
  <div class="wrap">
    <img class="logo" src="img/logo-menu.webp" alt="La Sfinge" width="{LOGO_WIDTH}" height="{LOGO_HEIGHT}">
    <h1>PIZZA &amp; KEBAB</h1>
    <p class="slogan">Il gusto che conquista</p>
  </div>
  <img class="hero" src="img/hero.jpg" alt="Pizza e kebab" width="1000" height="445">
  <div class="wrap info">
    <span><b>Via Matteotti 32</b>, Lanzo Torinese</span>
    <span>Tutti i giorni <b>11:00–15:00 · 17:00–23:00</b></span>
  </div>
</header>
<nav><div class="wrap"><a href="{wa}">WhatsApp</a>{"".join(f'<a href="#{i}">{esc(t)}</a>' for i,t in nav)}</div></nav>
<main class="wrap" id="menu">
{"".join(secs)}
<section id="contatti"><h2><span class="dia"></span>Contatti<i></i></h2><dl>
<dt>Ordinazioni su WhatsApp</dt><dd><a href="{wa}">353 231 7338</a></dd>
<dt>Telefono</dt><dd><a href="tel:{TEL}">0123 29679</a></dd>
<dt>Orari</dt><dd>Aperti tutti i giorni<br>11:00 – 15:00 · 17:00 – 23:00</dd>
<dt>Consegna a domicilio</dt><dd>Spesa minima 10 €<br>A Lanzo 2,00 € · Fuori Lanzo 3,00 €</dd>
<dt>Dove siamo</dt><dd><a href="https://maps.google.com/?q=Via+Matteotti+32+Lanzo+Torinese" target="_blank" rel="noopener">Via Matteotti 32, Lanzo Torinese</a></dd></dl>
</section>
</main>
<section class="wrap whatsapp-qr" aria-labelledby="whatsapp-qr-title">
  <h3 id="whatsapp-qr-title">Scansiona e ordina su WhatsApp</h3>
  <a href="{wa}"><img src="img/qr-whatsapp.png" alt="QR per aprire la chat WhatsApp di La Sfinge" width="195" height="195"></a>
</section>
<footer class="wrap">
  <img class="logo" src="img/logo-menu.webp" alt="" width="{LOGO_WIDTH}" height="{LOGO_HEIGHT}"><br>
  LA SFINGE · Pizza &amp; Kebab · Via Matteotti 32, Lanzo Torinese<br>
  Tel. <a class="call" href="tel:{TEL}">0123 29679</a> · WhatsApp <a class="call" href="{wa}">353 231 7338</a>
</footer>
<a class="wa" href="{wa}" aria-label="Ordina su WhatsApp"><svg viewBox="0 0 24 24" fill="#0d0d0c"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.6.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>Ordina su WhatsApp</a>
</body></html>'''
open('index.html','w',encoding='utf-8').write(page)

def qr(data,out):
    q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M,box_size=14,border=3)
    q.add_data(data);q.make(fit=True)
    q.make_image(fill_color="black",back_color="white").save(out)
qr(wa+"?text="+WA_TEXT.replace(" ","%20"),'img/qr-whatsapp.png')
qr(SITE_URL,'qr-menu.png')
open('.nojekyll','w').close()
print("ok")
