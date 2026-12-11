"""Content and accessible layouts for the legal-information update."""
from html import escape
from urllib.parse import quote

AREAS = [
 ('Criminal matters','आपराधिक मामले','personal court','Complaints, defence, bail applications and criminal appeals.'),
 ('Family & matrimonial','पारिवारिक मामले','personal court','Marriage, custody, maintenance and family disputes.'),
 ('Constitutional & service','संवैधानिक मामले','personal court','Constitutional rights, public law and service-related disputes.'),
 ('Property & revenue','संपत्ति एवं राजस्व','personal business','Land, ownership, property disputes and revenue matters.'),
 ('Labour & employment','श्रम एवं रोजगार','personal business court','Workplace disputes, employment rights and service concerns.'),
 ('Environmental matters','पर्यावरण संबंधी मामले','personal business court','Environmental concerns, pollution and regulatory matters.'),
 ('Cyber & data matters','साइबर एवं डेटा मामले','personal business','Online fraud, digital disputes and data-related concerns.'),
 ('Banking & finance','बैंकिंग एवं वित्त','personal business court','Banking disputes, lending issues and financial matters.'),
 ('Human rights','मानवाधिकार','personal court','Concerns involving dignity, equality and fundamental rights.'),
 ('Divorce & separation','तलाक एवं अलगाव','personal court','Divorce, separation and related matrimonial proceedings.'),
 ('Prosecution matters','अभियोजन संबंधी मामले','court','Information about prosecution proceedings and the role of the public prosecutor. Any official appointment must be confirmed separately.'),
 ('Legal advice','कानूनी परामर्श','personal business','Understanding documents, legal questions and available next steps.'),
 ('Civil litigation','दीवानी मामले','personal business court','Civil disputes, recovery, appeals and execution proceedings.'),
 ('Consumer & other matters','उपभोक्ता एवं अन्य मामले','personal business','Consumer complaints, agreements and related disputes.'),
]
VALUES = [
 ('समान न्याय का अधिकार','हर व्यक्ति और अधिवक्ता के लिए निष्पक्ष और सुलभ न्याय के प्रति प्रतिबद्धता।','M12 3v18M5 21h14M3 7h18M6 7l-4 8h8L6 7Zm12 0-4 8h8l-4-8Z'),
 ('नैतिकता और ईमानदारी','कानूनी सेवा में उच्चतम नैतिक मूल्यों का पालन।','m12 3 8 4v6c0 4-8 8-8 8s-8-4-8-8V7l8-4Zm-4 9 3 3 5-6'),
 ('पारदर्शी कार्यप्रणाली','हर निर्णय और प्रक्रिया में स्पष्टता और जवाबदेही।','M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12Zm10-3a3 3 0 1 0 0 6 3 3 0 0 0 0-6'),
 ('अधिवक्ताओं का सशक्तिकरण','नए और अनुभवी वकीलों को समान अवसर और सहयोग।','M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8ZM2 21v-3a7 7 0 0 1 14 0v3M17 4a4 4 0 0 1 0 8m2 3a6 6 0 0 1 3 5'),
 ('निरंतर विकास','आधुनिक कानूनी ज्ञान, प्रशिक्षण और तकनीक को अपनाना।','M3 3v18h18M7 15l4-5 4 3 6-8'),
 ('एकजुटता और सम्मान','अधिवक्ता समुदाय में आपसी सम्मान और सहयोग को बढ़ावा देना।','m2 12 5-5 5 2 5-2 5 5-8 8-4-2-8-6Zm5-5 5-4 5 4m-5 2-3 4 3 2 4-4'),
]
GROUPS = [
 ('Civil & court procedure','दीवानी एवं न्यायालय प्रक्रिया', [('CS','Civil Suit'),('CA','Civil Appeal'),('FA','First Appeal'),('FAO','First Appeal from Order'),('SA','Second Appeal'),('CR','Civil Revision'),('CRP','Civil Revision Petition'),('CMP','Civil Miscellaneous Petition'),('CMA','Civil Miscellaneous Appeal'),('EP','Execution Petition'),('EA','Execution Application'),('IA','Interlocutory Application'),('MA','Miscellaneous Application'),('RA','Review Application')]),
 ('Applications','आवेदन', [('OA','Original Application'),('TA','Transfer Application'),('CP','Contempt Petition'),('CCP','Civil Contempt Petition'),('CRP(C)','Civil Revision Petition (Civil)'),('BA','Bail Application'),('ABA','Anticipatory Bail Application'),('BAPL','Bail Application'),('CRL.BA','Criminal Bail Application')]),
]

def commitments():
    cards=''.join(f'<article class="commitment-card"><span class="value-icon" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"><path d="{path}"/></svg></span><div><h3>{title}</h3><p>{desc}</p></div></article>' for title,desc,path in VALUES)
    return '<section class="commitments section" aria-labelledby="commitments-title"><div class="commitment-heading"><p class="eyebrow">OUR COMMITMENT</p><h2 id="commitments-title" lang="hi">हमारा संकल्प<span>न्याय, सेवा और विश्वास</span></h2><p>Principles that guide our practice, our relationships and every conversation.</p><a href="practice.html" class="commitment-link">Explore practice areas</a></div><div class="commitment-grid" lang="hi">'+cards+'</div></section>'

def practice():
    cards=''.join(f'<article data-category="{category}"><span class="practice-kicker" lang="hi">{hi}</span><h3>{name}</h3><p>{desc}</p><a href="consultation.html?matter={quote(name)}">Prepare for this matter <span aria-hidden="true">+</span></a></article>' for name,hi,category,desc in AREAS)
    return '<section class="practice section" id="practice"><div class="section-top"><div><p class="eyebrow">LEGAL SUPPORT</p><h2>Your matter.<br><em>A considered approach.</em></h2></div><p>Find the area relevant to your concern. Scope and availability of representation are confirmed during consultation.</p></div><div class="filters" role="group" aria-label="Filter practice areas"><button class="active" data-filter="all" aria-pressed="true">All matters</button><button data-filter="personal" aria-pressed="false">Individuals &amp; families</button><button data-filter="business" aria-pressed="false">Business &amp; property</button><button data-filter="court" aria-pressed="false">Court proceedings</button></div><p id="filter-status" class="practice-count" aria-live="polite">14 practice areas shown.</p><div class="practice-grid">'+cards+'</div><p class="practice-note">Need help identifying your matter? <a href="consultation.html">Prepare a consultation.</a></p></section>'

def references():
    groups=''
    for title,hi,rows in GROUPS:
        terms=''.join(f'<div><dt>{escape(short)}</dt><dd>{escape(full)}</dd></div>' for short,full in rows)
        groups+=f'<details class="reference-group"><summary><span>{title}<small lang="hi">{hi}</small></span><span class="reference-total">{len(rows)} terms</span></summary><dl>{terms}</dl></details>'
    return '<section class="legal-reference section" aria-labelledby="reference-title"><div class="section-top"><div><p class="eyebrow">A SIMPLE REFERENCE</p><h2 id="reference-title">Court terms,<br><em>made clearer.</em></h2></div><p>A quick guide to the selected civil procedure and application abbreviations in your reference.</p></div>'+groups+'<p class="reference-note">Abbreviations can differ between courts and case types. Confirm the case description in the relevant court record.</p></section>'

def enhance(parts):
    parts['about'] += commitments()
    parts['index'] += commitments()
    parts['practice'] = practice()
    parts['resources'] += references()
    options=''.join(f'<option>{escape(name)}</option>' for name, *_ in AREAS)+'<option>Not sure yet</option>'
    import re
    parts['consultation']=re.sub(r'(<select id="matter" name="matter">).*?(</select>)',lambda m:m[1]+options+m[2],parts['consultation'],flags=re.S)

def figma_home():
    """Responsive HTML for Figma desktop 2004:14 and mobile 2004:212."""
    values=''.join(f'<article class="design-value"><h3>{t}</h3><p>{d}</p></article>' for t,d,_ in VALUES)
    cards=''.join(f'<article class="design-area" data-category="{c}"><p lang="hi" class="design-kicker">{hi}</p><h3>{escape(n)}</h3><p>{d}</p><a href="consultation.html?matter={quote(n)}">Prepare for this matter <span aria-hidden="true">+</span></a></article>' for n,hi,c,d in AREAS)
    groups=''
    for title,hi,terms in GROUPS:
        rows=''.join(f'<div><dt>{escape(a)}</dt><dd>{escape(b)}</dd></div>' for a,b in terms)
        groups+=f'<h3>{escape(title)}</h3><p lang="hi">{hi}</p><dl class="design-terms">{rows}</dl>'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Legal practice | Adv. Sunil Meena &amp; Adv. Ram Ratan Meena</title><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Devanagari:wght@400;700&family=Playfair+Display:wght@400&family=Roboto:wght@400;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="figma-design.css?v=2"><script src="app.js" defer></script></head><body class="figma-design"><a class="skip" href="#main">Skip to content</a><header class="design-header"><h1>Adv. Sunil Meena &amp; Adv. Ram Ratan Meena</h1><p>KOTA / JAIPUR · LEGAL PRACTICE</p></header><main id="main"><section class="design-section design-commitments" id="commitments"><p class="design-label">OUR COMMITMENT</p><h2 lang="hi">हमारा संकल्प</h2><p class="design-subtitle" lang="hi">न्याय, सेवा और विश्वास</p><p>Principles that guide our practice, our relationships and every conversation.</p><div class="design-grid" lang="hi">{values}</div></section><section class="design-section design-practice" id="practice"><p class="design-label">LEGAL SUPPORT</p><h2>Your matter.<br>A considered approach.</h2><p>Find the area relevant to your concern. Scope and availability are confirmed during consultation.</p><div class="design-filters" role="group" aria-label="Filter practice areas"><button data-filter="all" aria-pressed="true" class="active">All matters</button><button data-filter="personal" aria-pressed="false">Individuals &amp; families</button><button data-filter="business" aria-pressed="false">Business &amp; property</button><button data-filter="court" aria-pressed="false">Court proceedings</button></div><p id="filter-status" class="sr-only" aria-live="polite">14 practice areas shown.</p><div class="design-grid">{cards}</div></section><section class="design-section design-reference" id="resources"><p class="design-label">A SIMPLE REFERENCE</p><h2>Court terms, made clearer.</h2>{groups}<p class="design-note">Abbreviations vary between courts and case types. Confirm the description in the relevant court record.</p></section></main></body></html>'''
