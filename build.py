from pathlib import Path
import re
from urllib.parse import quote

root = Path(__file__).parent
dist = root  # Optional legacy template export; Vite alone writes dist/.
original = (root / 'source/original.html').read_text(encoding='utf-8')
names = 'Adv. Ram Ratan Meena &amp; Adv. Sunil Meena'
plain_names = 'Adv. Ram Ratan Meena & Adv. Sunil Meena'
pages = [('index','Home'),('about','The practice'),('practice','Practice areas'),('advocates','Our advocates'),('approach','Our approach'),('resources','Resources'),('locations','Kota & Jaipur'),('consultation','Consultation'),('privacy','Privacy')]
sections = re.findall(r'<section\b[\s\S]*?</section>', original)
parts = dict(zip(['index','about','practice','advocates','approach','resources','consultation'], sections))
from legal_sections import enhance
enhance(parts)
brand = '<span class="brand-symbol" aria-hidden="true">S<span>/</span>R</span><span class="brand-names">Adv. Ram Ratan Meena<br>Adv. Sunil Meena<small>KOTA &nbsp; / &nbsp; JAIPUR</small></span>'
titles = {'about':('THE PRACTICE','Personal attention.<br><em>Considered counsel.</em>','Get to know the principles behind the practice.'),'practice':('AREAS OF PRACTICE','Different matters.<br><em>The same commitment.</em>','Explore legal assistance for individuals, families and businesses.'),'advocates':('YOUR LEGAL COUNSEL','Two advocates.<br><em>A shared commitment.</em>','Meet Adv. Sunil Meena and Adv. Ram Ratan Meena.'),'approach':('HOW WE WORK','A clear process.<br><em>From the first conversation.</em>','Understand what to expect and how to prepare.'),'resources':('CLIENT RESOURCES','Informed.<br><em>Before the first step.</em>','Practical preparation and useful official resources.'),'locations':('KOTA & JAIPUR','Connected to Rajasthan.<br><em>Focused on your matter.</em>','Kota and Jaipur — two cities, a consistent approach to counsel.'),'consultation':('PLAN YOUR NEXT STEP','A better conversation<br><em>starts with preparation.</em>','Prepare a checklist for the legal matter you would like to discuss.'),'privacy':('WEBSITE INFORMATION','Clarity about<br><em>your privacy.</em>','How this website handles information.')}
parts['locations'] = '''<section class="section location-grid"><article class="location-card"><p class="eyebrow">KOTA · RAJASTHAN</p><h2>Kota</h2><p>For individuals, families and businesses seeking to discuss their legal matters in Kota.</p><dl><dt>Chamber address</dt><dd>Details to be added</dd><dt>Consultation arrangements</dt><dd>Contact information will be added shortly.</dd></dl><a class="button copper" href="consultation.html?city=Kota">Prepare for a Kota consultation</a></article><article class="location-card"><p class="eyebrow">JAIPUR · RAJASTHAN</p><h2>Jaipur</h2><p>Rajasthan High Court, Jaipur Bench, and legal matters connected with Jaipur.</p><dl><dt>Chamber address</dt><dd>Details to be added</dd><dt>Consultation arrangements</dt><dd>Contact information will be added shortly.</dd></dl><a class="button copper" href="consultation.html?city=Jaipur">Prepare for a Jaipur consultation</a></article><p class="location-note">Court imagery identifies the Jaipur Bench. It does not indicate a chamber address or affiliation with the court.</p></section>'''
parts['privacy'] = '''<section class="section reading-page"><h2>Information on this website</h2><p>The consultation checklist is generated in your browser. No case details or personal contact information are requested. Checklists are not sent to the advocates or saved by this site.</p><h3>Cookies and external links</h3><p>This website does not use analytics or tracking cookies. Your selected language is stored on your device. The hosting provider may process technical access logs. External websites have their own privacy policies.</p><h3>Consultation and representation</h3><p>Creating a checklist does not book an appointment, appoint an advocate or establish an advocate–client relationship. Contact and booking services are not yet connected.</p><h3>General information</h3><p>Website content is general information, not legal advice. Representation, fees and scope must be discussed directly with the advocate. This practice is independent of the Rajasthan High Court.</p></section>'''

def rewrite(content):
    content = content.replace('Meena Advocates', names).replace('MEENA ADVOCATES','KOTA · JAIPUR')
    content = content.replace('JAIPUR · RAJASTHAN','KOTA · JAIPUR · RAJASTHAN') if 'location-card' not in content else content
    content = content.replace('ADVOCATES · RAJASTHAN HIGH COURT, JAIPUR','ADVOCATES · KOTA &amp; JAIPUR')
    for route, _ in pages:
        old = 'home' if route == 'index' else route
        content = content.replace(f'href="#{old}"',f'href="{route}.html"')
    content = re.sub(r'href="consultation.html" data-matter="([^"]+)"',lambda m:f'href="consultation.html?matter={quote(m[1])}"',content)
    content = re.sub(r'href="consultation.html" data-advocate="([^"]+)"',lambda m:f'href="consultation.html?advocate={quote(m[1])}"',content)
    return content.replace('SCROLL TO EXPLORE ↓','KOTA / JAIPUR').replace(' ↗','')

for route,label in pages:
    nav = ''.join(f'<a href="{key}.html"'+(' aria-current="page"' if route==key else '')+(' class="nav-contact"' if key=='consultation' else '')+f'>{text}</a>' for key,text in pages if key not in ['privacy','about'])
    header = f'<div class="utility-bar"><span>Independent legal practice</span><a href="locations.html">Kota &nbsp; / &nbsp; Jaipur, Rajasthan</a></div><header><a class="brand" href="index.html" aria-label="Advocate portfolio home">{brand}</a><button class="menu-toggle" aria-expanded="false" aria-controls="navigation">Menu</button><nav id="navigation" aria-label="Main navigation">{nav}</nav></header>'
    footer_links = ''.join(f'<a href="{key}.html">{text}</a>' for key,text in pages if key!='index')
    footer = f'<footer><div class="footer-top"><a class="brand" href="index.html">{brand}</a><p>Thoughtful counsel.<br>A clear way forward.</p><span>Kota / Jaipur</span></div><nav class="footer-links" aria-label="Footer navigation">{footer_links}</nav><p class="disclaimer">This website provides general information, not legal advice. It does not create an advocate–client relationship. The practice is independent of the Rajasthan High Court. Contact details and appointment booking will be added later.</p><div class="footer-bottom"><span>© <span id="year">2026</span> {names}</span><a href="https://hindi.livelaw.in/rajasthan-high-court" target="_blank" rel="noopener noreferrer">Court photograph: LiveLaw</a></div></footer>'
    content = rewrite(parts[route])
    if route == 'index':
        content += '''<section class="section home-explore"><div><p class="eyebrow">FIND YOUR WAY</p><h2>The right place<br><em>to begin.</em></h2><p>Learn about the practice, explore your matter and prepare for a conversation.</p></div><div class="explore-links"><a href="about.html"><span>The practice<small>Our values and commitment</small></span><b>+</b></a><a href="practice.html"><span>Areas of practice<small>Support across the legal spectrum</small></span><b>+</b></a><a href="advocates.html"><span>Meet your advocates<small>Ram Ratan Meena &amp; Sunil Meena</small></span><b>+</b></a><a href="locations.html"><span>Kota &amp; Jaipur<small>Location information</small></span><b>+</b></a></div></section>'''
    else:
        eyebrow,title,description=titles[route]
        banner=f'<section class="page-banner"><div class="breadcrumbs"><a href="index.html">Home</a><span>/</span><span>{label}</span></div><p class="eyebrow">{eyebrow}</p><h1>{title}</h1><p>{description}</p><span class="banner-seal" aria-hidden="true">S / R</span></section>'
        content=banner+content
        if route not in ['consultation','privacy']:
            content+='<aside class="next-step"><div><p class="eyebrow">WHEN YOU ARE READY</p><h2>Prepare for your next conversation.</h2></div><a class="button copper" href="consultation.html">Plan a consultation</a></aside>'
    if route=='about': content=content.replace('Our practice brings together','Based around Kota and Jaipur, our practice brings together')
    if route=='consultation':
        content=content.replace('<label for="matter">','<label for="city">Preferred location</label><select id="city" name="city"><option>Either location</option><option>Kota</option><option>Jaipur</option></select><label for="matter">')
    title=f'{label} | {plain_names} | Kota & Jaipur'
    html=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#142b35"><title>{title.replace("&","&amp;")}</title><meta name="description" content="{label} — Adv. Sunil Meena and Adv. Ram Ratan Meena. Independent legal practice in Kota and Jaipur, Rajasthan."><link rel="icon" href="assets/mark.svg" type="image/svg+xml"><link rel="stylesheet" href="styles.css"><script src="app.js" defer></script></head><body class="page-{route}"><a class="skip" href="#main">Skip to content</a>{header}<main id="main">{content}</main>{footer}</body></html>'
    if route == 'index':
        from premium_home import render
        html = render()
    html = html.replace('<script src=', '<script type="module" src=')
    html = html.replace('premium.css?v=1', 'premium.css').replace('premium.js?v=1', 'premium.js')
    (dist/f'{route}.html').write_text(html,encoding='utf-8')
print(f'Built {len(pages)} standalone pages.')

