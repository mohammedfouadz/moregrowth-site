"""MoreGrowth home page v4 (Dec 2026 redesign): floating pill nav, fanned service cards,
draggable client logos, gradient service tracks, stats, cases, sectors, Google Partner card,
inline contact form. Rendered by gen2.py into /, /en/ and /nl/.
Shared behaviour (theme, language menu, mobile menu, rotating word, logo slider, consult dialog,
cookie banner) comes from assets/main.js; page-only behaviour from assets/home.js."""
import hashlib
import os
from urllib.parse import quote

from gen import SITE, PARTNER, EMAIL, SOC
from icons import ICONS as I
from privacy import PRIVACY

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def ver(f):
    return hashlib.md5(open(os.path.join(ROOT, "assets", f), "rb").read()).hexdigest()[:8]


G = lambda s: f'<span class="grad">{s}</span>'

# Page copy that is new in v4. Everything else (services, values, sectors, lead...) comes from gen.py / nl.py.
H = {
 "ar": dict(
    nav=[("#services", "خدماتنا"), ("#work", "أعمالنا"), ("#about", "من نحن"), ("#contact", "تواصل")],
    kicker="شريك Google معتمد منذ 2020 · فلسطين · عُمان",
    trust="عشرات العملاء في <b>8 أسواق</b>", btn2="شاهد أعمالنا",
    fan=["جوجل أدز", "مساعد ذكي", "SEO", "أتمتة", "سوشيال", "العائد"],
    svc_h=f"مساران متكاملان {G('لنمو مؤسستك')}",
    ai_chips=["تقييم الجاهزية", "وكلاء أذكياء", "مساعدات عربية", "تدريب الفرق", "الحوكمة"],
    mk_chips=["جوجل أدز", "إعلانات السوشيال", "SEO", "المحتوى", "إدارة الصفحات"],
    chat_me="ما الحملات التي تستنزف ميزانيتنا؟", chat_bot="حملة البحث العامة تستهلك <b>38%</b> بعائد منخفض. أقترح إعادة التوزيع.",
    ai_cta="اطلب تقييم الجاهزية", mk_cta="خطّط حملتك القادمة", kpi="العائد على الإنفاق", mock_note="مثال توضيحي",
    ab_h1="<mark>6 سنوات</mark> شريكاً معتمداً لجوجل", ab_h2="في صناعة نمو رقمي حقيقي",
    ab_p="مورجروث للحلول الرقمية شركة متخصصة في التسويق الرقمي والنمو، مسجلة في فلسطين وسلطنة عُمان. خدمنا شركات ناشئة ومتوسطة ومؤسسات في أسواق عربية عدة، واليوم نضيف إلى خبرتنا التسويقية مساراً جديداً: تمكين المؤسسات بالذكاء الاصطناعي.",
    stats=[("2020", "", "شريك Google منذ"), ("8", "+", "أسواق خدمناها"), ("500", "+", "متدرب ومتدربة في برامجنا المجتمعية"), ("2", "", "دولتان نحن مسجلون فيهما: فلسطين وعُمان")],
    cs_k="قصص نجاح", cs_h=f"أرقام نفخر {G('بها')}", cs_note="أمثلة توضيحية لنوع النتائج التي نعمل عليها.", prev="السابق", next="التالي",
    cases=[("تجارة إلكترونية", "متجر أزياء خليجي", "إعادة هيكلة حملات جوجل للتسوق وإعلانات ميتا مع تتبع كامل للتحويلات.", [("3.8x", "العائد على الإنفاق"), ("−42%", "تكلفة الطلب")], ["جوجل أدز", "ميتا", "GA4"]),
           ("تعليم وتدريب", "منصة تدريب عربية", "مساعد ذكي يرد على استفسارات التسجيل بالعربية ويحوّل المهتمين للفريق.", [("70%", "استفسارات مُجابة آلياً"), ("+2.1x", "طلبات التسجيل")], ["مساعد عربي", "واتساب", "CRM"]),
           ("خدمات B2B", "شركة حلول تقنية", "استراتيجية SEO ومحتوى عربي وإنجليزي مع ظهور في محركات الإجابة بالذكاء الاصطناعي.", [("+185%", "زيارات عضوية"), ("34", "كلمة في الصفحة الأولى")], ["SEO", "محتوى", "GEO"]),
           ("مؤسسات وحكومي", "جهة خدمية", "أتمتة تقارير شهرية وتدريب 40 موظفاً على الاستخدام الآمن للأدوات.", [("120", "ساعة توفير شهرياً"), ("40", "موظفاً مدرّباً")], ["أتمتة", "تدريب", "حوكمة"])],
    sc_k="القطاعات", sc_h=f"خبرة تمتد عبر {G('قطاعات مختلفة')}", sc_p="نفهم خصوصية كل قطاع، ونبني استراتيجية تناسب جمهوره وأهدافه.", sc_more="ناقش مشروعك ←",
    sc_d=["نمو بميزانيات ذكية وعائد واضح.", "حملات تسوق وتتبع تحويلات دقيق.", "تحوّل رقمي آمن ومسؤول.", "استقطاب طلاب ومساعدات تسجيل ذكية.", "حملات تثبيت وتفاعل مستمر.", "إطلاق سريع وتجارب نمو مقاسة."],
    wy_h=f"شريك يفهم السوق العربي {G('ويقيس النتائج')}", verify="تحقق من الاعتماد ↗",
    why=[("نتائج قابلة للقياس", "كل مشروع يبدأ بمؤشرات أداء واضحة وتقارير دورية شفافة."), ("عربي أولاً", "محتوى وأدوات ذكاء اصطناعي تفهم لغة وثقافة جمهورك."),
         ("مساران في فريق واحد", "تسويق وذكاء اصطناعي يعملان معاً بدل وكالتين منفصلتين."), ("تجربة قبل التوسع", "نثبت القيمة بمشروع تجريبي صغير قبل أي التزام كبير.")],
    ct_k="ابدأ مشروعك", ct_h="لنبدأ الحديث<br>عن <mark>نمو</mark> مؤسستك", where="فلسطين · سلطنة عُمان · عن بُعد",
    f_name="الاسم", f_name_ph="اسمك الكامل", f_co="الشركة", f_co_ph="اسم الشركة", f_email="البريد الإلكتروني", f_phone="رقم الهاتف أو واتساب", f_phone_ph="+968 …",
    f_need="ما الذي تحتاجه؟", needs=[("ai", "ذكاء اصطناعي"), ("mk", "تسويق رقمي"), ("both", "الاثنين معاً")], f_msg="تفاصيل المشروع", f_msg_ph="أخبرنا باختصار عن هدفك",
    f_send="أرسل الطلب", f_ok="تم استلام طلبك ✓ سنتواصل معك خلال يوم عمل واحد.", f_req="يرجى تعبئة الحقول المطلوبة", f_err="تعذر الإرسال. حاول مرة أخرى أو راسلنا على info@moregrowth.co", f_sending="جارٍ الإرسال…", f_subject="طلب من نموذج الصفحة الرئيسية",
    ft_p="تسويق رقمي وتحوّل للذكاء الاصطناعي. شريك Google معتمد.", ft_svc="الخدمات", ft_co="الشركة", ft_follow="تابعنا",
    ft_svc_l=["الذكاء الاصطناعي للمؤسسات", "إعلانات جوجل والسوشيال", "SEO والمحتوى"], ft_co_l=["من نحن", "أعمالنا", "تواصل معنا"],
 ),
 "en": dict(
    nav=[("#services", "Services"), ("#work", "Work"), ("#about", "About"), ("#contact", "Contact")],
    kicker="Google Partner since 2020 · Palestine · Oman",
    trust="Dozens of clients across <b>8 markets</b>", btn2="See our work",
    fan=["Ads", "Chat", "SEO", "Flows", "Social", "ROAS"],
    svc_h=f"Two tracks for {G('your growth')}",
    ai_chips=["Readiness check", "AI agents", "Arabic assistants", "Team training", "Governance"],
    mk_chips=["Google Ads", "Social ads", "SEO", "Content", "Page management"],
    chat_me="Which campaigns are draining our budget?", chat_bot="Generic Search uses <b>38%</b> of spend at a low return. I suggest reallocating.",
    ai_cta="Get an AI readiness check", mk_cta="Plan your next campaign", kpi="Return on ad spend", mock_note="Illustrative example",
    ab_h1="<mark>6 years</mark> as a certified Google Partner", ab_h2="building real digital growth",
    ab_p="MoreGrowth Digital Solutions is a digital marketing and growth company registered in Palestine and the Sultanate of Oman. We have served startups, mid-sized companies and organizations across several Arab markets, and today we add a new track to our marketing expertise: helping organizations put AI to work.",
    stats=[("2020", "", "Google Partner since"), ("8", "+", "markets served"), ("500", "+", "trainees in our community programs"), ("2", "", "countries we are registered in: Palestine and Oman")],
    cs_k="Success stories", cs_h=f"Results we are {G('proud of')}", cs_note="Illustrative examples of the results we work towards.", prev="Previous", next="Next",
    cases=[("E-commerce", "Gulf fashion store", "Rebuilt Google Shopping and Meta campaigns with full conversion tracking.", [("3.8x", "Return on ad spend"), ("−42%", "Cost per order")], ["Google Ads", "Meta", "GA4"]),
           ("Education & training", "Arabic training platform", "An AI assistant answers enrollment questions in Arabic and hands warm leads to the team.", [("70%", "Questions answered automatically"), ("+2.1x", "Enrollment requests")], ["Arabic assistant", "WhatsApp", "CRM"]),
           ("B2B services", "Tech solutions company", "SEO and Arabic/English content strategy, with visibility in AI answer engines.", [("+185%", "Organic visits"), ("34", "Page-one keywords")], ["SEO", "Content", "GEO"]),
           ("Public sector", "Service organization", "Automated monthly reports and trained 40 staff on safe use of AI tools.", [("120", "Hours saved per month"), ("40", "Staff trained")], ["Automation", "Training", "Governance"])],
    sc_k="Sectors", sc_h=f"Experience across {G('many sectors')}", sc_p="We understand what makes each sector different and build a strategy that fits its audience and goals.", sc_more="Discuss your project →",
    sc_d=["Growth on smart budgets with a clear return.", "Shopping campaigns and precise conversion tracking.", "Safe, responsible digital transformation.", "Student acquisition and smart enrollment assistants.", "Install campaigns and ongoing engagement.", "Fast launches and measured growth experiments."],
    wy_h=f"A partner who knows the Arab market {G('and measures results')}", verify="Verify our status ↗",
    why=[("Measurable outcomes", "Every engagement starts with clear KPIs and transparent, regular reporting."), ("Arabic first", "Content and AI tools that understand your audience's language and culture."),
         ("Two tracks, one team", "Marketing and AI working together instead of two separate agencies."), ("Pilot before scaling", "We prove the value with a small pilot before any big commitment.")],
    ct_k="Start a project", ct_h="Let's talk about<br>your <mark>growth</mark>", where="Palestine · Sultanate of Oman · Remote",
    f_name="Name", f_name_ph="Your full name", f_co="Company", f_co_ph="Company name", f_email="Work email", f_phone="Phone or WhatsApp", f_phone_ph="+968 …",
    f_need="What do you need?", needs=[("ai", "AI"), ("mk", "Digital marketing"), ("both", "Both")], f_msg="Project details", f_msg_ph="Tell us briefly about your goal",
    f_send="Send request", f_ok="Request received ✓ We will get back to you within one business day.", f_req="Please fill in the required fields", f_err="Could not send. Please try again or email info@moregrowth.co", f_sending="Sending…", f_subject="Request from the home page form",
    ft_p="Digital marketing and AI transformation. Certified Google Partner.", ft_svc="Services", ft_co="Company", ft_follow="Follow us",
    ft_svc_l=["AI for organizations", "Google & social ads", "SEO & content"], ft_co_l=["About", "Work", "Contact"],
 ),
 "nl": dict(
    nav=[("#services", "Diensten"), ("#work", "Werk"), ("#about", "Over ons"), ("#contact", "Contact")],
    kicker="Google Partner sinds 2020 · Palestina · Oman",
    trust="Tientallen klanten in <b>8 markten</b>", btn2="Bekijk ons werk",
    fan=["Ads", "Chat", "SEO", "Flows", "Social", "ROAS"],
    svc_h=f"Twee sporen voor {G('je groei')}",
    ai_chips=["Readiness scan", "AI-agents", "Arabische assistenten", "Teamtraining", "Governance"],
    mk_chips=["Google Ads", "Social ads", "SEO", "Content", "Paginabeheer"],
    chat_me="Welke campagnes kosten ons het meeste budget?", chat_bot="Algemene zoekcampagne gebruikt <b>38%</b> van het budget met laag rendement. Ik stel een herverdeling voor.",
    ai_cta="Vraag een AI-readiness check aan", mk_cta="Plan je volgende campagne", kpi="Rendement op advertentie-uitgaven", mock_note="Illustratief voorbeeld",
    ab_h1="<mark>6 jaar</mark> gecertificeerd Google Partner", ab_h2="voor echte digitale groei",
    ab_p="MoreGrowth Digital Solutions is een bureau voor digitale marketing en groei, geregistreerd in Palestina en het Sultanaat Oman. We hebben startups, middelgrote bedrijven en organisaties in meerdere Arabische markten bediend, en voegen nu een nieuw spoor toe aan onze marketingervaring: organisaties helpen AI in te zetten.",
    stats=[("2020", "", "Google Partner sinds"), ("8", "+", "markten bediend"), ("500", "+", "deelnemers aan onze maatschappelijke programma's"), ("2", "", "landen waar we geregistreerd zijn: Palestina en Oman")],
    cs_k="Succesverhalen", cs_h=f"Resultaten waar we {G('trots op zijn')}", cs_note="Illustratieve voorbeelden van de resultaten waar we naartoe werken.", prev="Vorige", next="Volgende",
    cases=[("E-commerce", "Modewinkel in de Golf", "Google Shopping- en Meta-campagnes opnieuw opgezet met volledige conversietracking.", [("3.8x", "Rendement op advertenties"), ("−42%", "Kosten per bestelling")], ["Google Ads", "Meta", "GA4"]),
           ("Onderwijs & training", "Arabisch trainingsplatform", "Een AI-assistent beantwoordt inschrijfvragen in het Arabisch en geeft warme leads door aan het team.", [("70%", "Vragen automatisch beantwoord"), ("+2.1x", "Inschrijfaanvragen")], ["Arabische assistent", "WhatsApp", "CRM"]),
           ("B2B-diensten", "Techbedrijf", "SEO- en contentstrategie in het Arabisch en Engels, met zichtbaarheid in AI-antwoordmachines.", [("+185%", "Organische bezoeken"), ("34", "Zoekwoorden op pagina één")], ["SEO", "Content", "GEO"]),
           ("Publieke sector", "Dienstverlenende organisatie", "Maandrapportages geautomatiseerd en 40 medewerkers getraind in veilig gebruik van AI-tools.", [("120", "Uur bespaard per maand"), ("40", "Medewerkers getraind")], ["Automatisering", "Training", "Governance"])],
    sc_k="Sectoren", sc_h=f"Ervaring in {G('veel sectoren')}", sc_p="We begrijpen wat elke sector uniek maakt en bouwen een strategie die past bij de doelgroep en doelen.", sc_more="Bespreek je project →",
    sc_d=["Groei met slimme budgetten en helder rendement.", "Shoppingcampagnes en nauwkeurige conversietracking.", "Veilige, verantwoorde digitale transformatie.", "Studentenwerving en slimme inschrijfassistenten.", "Installcampagnes en blijvende betrokkenheid.", "Snelle lanceringen en gemeten groei-experimenten."],
    wy_h=f"Een partner die de Arabische markt kent {G('en resultaten meet')}", verify="Bekijk onze status ↗",
    why=[("Meetbare resultaten", "Elk traject start met heldere KPI's en transparante, regelmatige rapportage."), ("Meertalig", "Content en AI-tools die de taal en cultuur van je doelgroep begrijpen."),
         ("Twee sporen, één team", "Marketing en AI die samenwerken in plaats van twee losse bureaus."), ("Eerst een pilot", "We bewijzen de waarde met een kleine pilot vóór een grote verplichting.")],
    ct_k="Start een project", ct_h="Laten we praten over<br>je <mark>groei</mark>", where="Palestina · Sultanaat Oman · Op afstand",
    f_name="Naam", f_name_ph="Je volledige naam", f_co="Bedrijf", f_co_ph="Bedrijfsnaam", f_email="Zakelijk e-mailadres", f_phone="Telefoon of WhatsApp", f_phone_ph="+31 …",
    f_need="Waar heb je hulp bij nodig?", needs=[("ai", "AI"), ("mk", "Digitale marketing"), ("both", "Beide")], f_msg="Projectdetails", f_msg_ph="Vertel kort over je doel",
    f_send="Verstuur aanvraag", f_ok="Aanvraag ontvangen ✓ We reageren binnen één werkdag.", f_req="Vul de verplichte velden in", f_err="Versturen mislukt. Probeer opnieuw of mail naar info@moregrowth.co", f_sending="Versturen…", f_subject="Aanvraag via het formulier op de homepage",
    ft_p="Digitale marketing en AI-transformatie. Gecertificeerd Google Partner.", ft_svc="Diensten", ft_co="Bedrijf", ft_follow="Volg ons",
    ft_svc_l=["AI voor organisaties", "Google- en social ads", "SEO & content"], ft_co_l=["Over ons", "Werk", "Contact"],
 ),
}

FL = {  # floating channel icons around the hero cards
 "fl1": '<path fill="#4285F4" d="M22 12.2c0-.7-.1-1.4-.2-2H12v3.8h5.6a4.8 4.8 0 0 1-2.1 3.1v2.6h3.4c2-1.8 3.1-4.5 3.1-7.5z"/><path fill="#34A853" d="M12 22c2.8 0 5.2-.9 6.9-2.5l-3.4-2.6c-.9.6-2.1 1-3.5 1-2.7 0-5-1.8-5.8-4.3H2.7v2.7A10 10 0 0 0 12 22z"/><path fill="#FBBC05" d="M6.2 13.6a6 6 0 0 1 0-3.8V7.1H2.7a10 10 0 0 0 0 9.2z"/><path fill="#EA4335" d="M12 6c1.5 0 2.9.5 4 1.5l3-3A10 10 0 0 0 2.7 7.1l3.5 2.7C7 7.8 9.3 6 12 6z"/>',
 "fl2": '<path fill="#0866FF" d="M12 2a10 10 0 0 0-1.6 19.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.3v7A10 10 0 0 0 12 2z"/>',
 "fl3": '<path fill="#0A66C2" d="M20.5 2h-17A1.5 1.5 0 0 0 2 3.5v17A1.5 1.5 0 0 0 3.5 22h17a1.5 1.5 0 0 0 1.5-1.5v-17A1.5 1.5 0 0 0 20.5 2zM8 19H5v-9h3zM6.5 8.3a1.7 1.7 0 1 1 0-3.5 1.7 1.7 0 0 1 0 3.5zM19 19h-3v-4.4c0-1 0-2.4-1.5-2.4S12.8 13.4 12.8 14.5V19h-3v-9h2.9v1.2c.4-.8 1.4-1.5 2.9-1.5 3.1 0 3.6 2 3.6 4.7z"/>',
 "fl4": '<path fill="currentColor" d="M16.6 5.8A4.3 4.3 0 0 1 15.5 3h-3.1v12.4a2.6 2.6 0 1 1-1.8-2.5V9.7a5.7 5.7 0 1 0 4.9 5.7V9a7.4 7.4 0 0 0 4.3 1.4V7.3a4.3 4.3 0 0 1-3.2-1.5z"/>',
 "fl5": '<path fill="#FFFC00" stroke="#111" stroke-width=".8" d="M12 3c3 0 5 2.3 5 5.2v2.3l1.6-.4c.6 0 .8.6.3.9l-1.8 1c.6 1.6 1.9 2.9 3.4 3.4.4.2.3.7-.1.8l-1.6.4-.3 1.2-1.8-.1c-1 0-2 1.3-4.7 1.3s-3.7-1.3-4.7-1.3l-1.8.1-.3-1.2-1.6-.4c-.4-.1-.5-.6-.1-.8 1.5-.5 2.8-1.8 3.4-3.4l-1.8-1c-.5-.3-.3-.9.3-.9l1.6.4V8.2C7 5.3 9 3 12 3z"/>',
 "fl6": '<path fill="none" stroke="#00d97a" stroke-width="1.8" stroke-linecap="round" d="M12 3v3M12 18v3M3 12h3M18 12h3M6 6l2 2M16 16l2 2M6 18l2-2M16 8l2-2"/><circle cx="12" cy="12" r="3" fill="#4fd0f5"/>',
}
MINIS = [
 '<div class="mini mini-bars"><i style="--h:40%"></i><i style="--h:62%"></i><i style="--h:48%"></i><i style="--h:80%"></i><i style="--h:94%"></i></div>',
 '<div class="mini mini-chat"><span class="b in"></span><span class="b out"></span><span class="b in s"></span></div>',
 '<div class="mini mini-search"><span class="q"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6"/><path d="m20 20-4-4"/></svg></span><span class="r r1"></span><span class="r r2"></span><span class="r r3"></span></div>',
 '<div class="mini mini-flow"><span class="n"></span><span class="l"></span><span class="n g"></span><span class="l"></span><span class="n c"></span></div>',
 '<div class="mini mini-social"><span class="post"></span><span class="hearts">♥ 2.4K</span></div>',
 '<div class="mini mini-ring"><svg viewBox="0 0 36 36"><circle cx="18" cy="18" r="14"/><circle class="p" cx="18" cy="18" r="14"/></svg><b>4.6x</b></div>',
]
SECTOR_IC = [
 '<path d="M3 21h18M5 21V8l7-5 7 5v13M9 21v-6h6v6"/>', '<path d="M6 6h15l-1.5 9h-12zM6 6 5 3H2M9 20a1 1 0 1 0 0-.1M18 20a1 1 0 1 0 0-.1"/>',
 '<path d="M3 10h18M5 10v8M9 10v8M15 10v8M19 10v8M2 21h20M12 3l9 5H3z"/>', '<path d="M2 9l10-5 10 5-10 5zM6 11v5c3 2 9 2 12 0v-5"/>',
 '<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>', '<path d="M5 19c2-6 6-10 14-14-1 8-5 12-11 14M5 19l4-4"/>',
]
ARR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'
ARR_LTR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
GLOBE = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3Z"/></svg>'


def render(t, clients, langs, sun, moon):
    h = H[t["lang"]]
    rtl = t["dir"] == "rtl"
    arr = ARR if rtl else ARR_LTR
    r = t["root"]
    a = r + "assets/"
    url = SITE + t["path"]
    mailto = f"mailto:{EMAIL}?subject={quote(t['mail_subject'])}"
    vc, vh, vm = ver("home.css"), ver("home.js"), ver("main.js")
    nav = "".join(f'<li><a href="{x}">{l}</a></li>' for x, l in h["nav"])
    cur = next(x for x in langs if x[0] == t["lang"])
    items = "".join(f'<li><a href="{p}" hreflang="{c}" lang="{c}"' + (' aria-current="page"' if c == t["lang"] else "") + f'><span>{full}</span><b>{short}</b></a></li>' for c, p, short, full in langs)
    langdd = f'<details class="lang-dd"><summary aria-label="{t["lang_label"]}: {cur[3]}">{GLOBE}<span>{cur[2]}</span></summary><ul>{items}</ul></details>'
    rot = "".join(f'<span class="{"on" if i == 0 else ""}">{w}</span>' for i, w in enumerate(t["rot"]))
    floaters = "".join(f'<span class="fl {k}"><svg viewBox="0 0 24 24">{v}</svg></span>' for k, v in FL.items())
    fan = "".join(f'<article class="fcard" style="--i:{i}">{MINIS[i]}<h3>{lab}</h3></article>' for i, lab in enumerate(h["fan"]))
    tiles = "".join(f'<img src="{a}clients/{f}.png" alt="{n}" loading="lazy" width="170" height="72" draggable="false">' for f, n in clients)
    tiles2 = tiles.replace('alt="', 'aria-hidden="true" data-alt="').replace('data-alt="', 'alt="" data-alt="')
    chips = lambda xs: "".join(f"<li>{x}</li>" for x in xs)
    values = "".join(f"<span>{v[0]}</span>" for v in t["values"])
    stats = "".join(
        f'<div class="stat reveal d{i}"><b>{pre if pre != "+" else "+"}<em data-count="{n}">{n}</em></b><span>{lab}</span></div>' if pre else
        f'<div class="stat reveal d{i}"><b data-count="{n}">{n}</b><span>{lab}</span></div>'
        for i, (n, pre, lab) in enumerate(h["stats"]))
    cases = "".join(
        f'<article class="case reveal d{i}"><span class="tag">{tag}</span><h3>{ttl}</h3><p>{p}</p>'
        f'<div class="metrics">' + "".join(f'<div><b>{v}</b><span>{l}</span></div>' for v, l in mets) + '</div>'
        f'<div class="case-foot">' + "".join(f"<span>{x}</span>" for x in foot) + '</div></article>'
        for i, (tag, ttl, p, mets, foot) in enumerate(h["cases"]))
    sectors = "".join(
        f'<a class="sector reveal d{i % 3}" href="{mailto}" data-consult><span class="s-ic"><svg viewBox="0 0 24 24" aria-hidden="true">{SECTOR_IC[i]}</svg></span><h3>{name}</h3><p>{h["sc_d"][i]}</p><span class="more">{h["sc_more"]}</span></a>'
        for i, name in enumerate(t["sectors"]))
    why = "".join(f'<div class="why-item reveal d{i}"><h3>{x}</h3><p>{y}</p></div>' for i, (x, y) in enumerate(h["why"]))
    needs = "".join(f'<label><input type="radio" name="need" value="{k}"' + (" checked" if k == "both" else "") + f'><span>{l}</span></label>' for k, l in h["needs"])
    socials = "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}">{I[k]}</a>' for k, n, u in SOC)
    svc_links = "".join(f'<a href="#services">{x}</a>' for x in h["ft_svc_l"])
    co_links = "".join(f'<a href="{x}">{l}</a>' for x, l in zip(["#about", "#work", "#contact"], h["ft_co_l"]))
    ld = ('{"@context":"https://schema.org","@type":"ProfessionalService","name":"MoreGrowth Digital Solutions",'
          '"alternateName":"مورجروث للحلول الرقمية","url":"' + SITE + '/","email":"' + EMAIL + '",'
          '"logo":"' + SITE + '/assets/favicon.png","areaServed":"Middle East and North Africa",'
          '"sameAs":[' + ",".join(f'"{u}"' for _, _, u in SOC) + f',"{PARTNER}"]' + '}')
    return f"""<!doctype html>
<html lang="{t['lang']}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500}});try{{if(localStorage.getItem('mg-consent')==='granted')gtag('consent','update',{{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'}})}}catch(e){{}}</script>
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','GTM-PMZVHFF');</script>
<!-- End Google Tag Manager -->
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ar" href="{SITE}/">
<link rel="alternate" hreflang="en" href="{SITE}/en/">
<link rel="alternate" hreflang="nl" href="{SITE}/nl/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{t['og_locale']}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@moregrowthco">
<meta name="theme-color" content="#050d1f">
<meta name="color-scheme" content="dark light">
<script>(function(){{var d=document.documentElement,t=null;try{{t=localStorage.getItem("mg-theme")}}catch(e){{}}if(t!=="light"&&t!=="dark")t=matchMedia("(prefers-color-scheme: light)").matches?"light":"dark";d.setAttribute("data-theme",t);d.classList.add("js")}})()</script>
<link rel="icon" type="image/png" href="{a}favicon.png">
<link rel="apple-touch-icon" href="{a}apple-touch-icon.png">
<link rel="preload" href="{a}fonts/shamel-bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a}home.css?v={vc}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-PMZVHFF" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->
<a class="skip" href="#main">{t['skip']}</a>

<header class="nav-wrap">
  <nav class="nav" aria-label="main">
    <a class="brand" href="{t['path']}" aria-label="MoreGrowth"><img class="logo-d" src="{a}logo-white.png" alt="MoreGrowth" width="640" height="162"><img class="logo-l" src="{a}logo-navy.png" alt="MoreGrowth" width="640" height="162"></a>
    <ul class="nav-links" id="nav-links">{nav}</ul>
    <div class="nav-tools">
      {langdd}
      <button class="pill-btn icon theme-btn" type="button" aria-label="{t['theme_label']}" title="{t['theme_label']}">{sun}{moon}</button>
      <a class="btn btn-primary btn-sm" href="{mailto}" data-consult>{t['nav_cta']}</a>
      <button class="pill-btn icon burger menu-btn" type="button" aria-expanded="false" aria-controls="nav-links" aria-label="{t['menu']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
    </div>
  </nav>
</header>

<main id="main">
<section class="hero">
  <div class="hero-grid-bg" aria-hidden="true"></div>
  <div class="hero-glow" aria-hidden="true"></div>
  <div class="container hero-inner">
    <div class="hero-copy">
      <p class="kicker reveal"><i></i>{h['kicker']}</p>
      <h1 class="reveal d1"><span class="ln">{t['h1_a']} <span class="rotator" aria-live="polite">{rot}</span></span><span class="ln">{t['h1_b']} {G(t['h1_grad'])}</span></h1>
      <p class="lead reveal d2">{t['lead']}</p>
      <div class="cta-row reveal d3">
        <a class="btn btn-primary" href="{mailto}" data-consult="ai">{t['btn1']} {arr}</a>
        <a class="btn btn-ghost" href="#work">{h['btn2']}</a>
      </div>
      <div class="hero-trust reveal d4">
        <a href="{PARTNER}" target="_blank" rel="noopener"><img src="{a}partner-h.png" alt="Google Partner" class="partner-chip" width="117" height="40"></a>
        <span>{h['trust']}</span>
      </div>
    </div>
    <div class="fan" id="fan" aria-hidden="true">
      <div class="floaters">{floaters}</div>
      {fan}
    </div>
  </div>
</section>

<section class="logos" aria-label="{t['clients_p']}">
  <p class="logos-title">{t['clients_p']}</p>
  <div class="marquee"><div class="track">{tiles}{tiles2}</div></div>
</section>

<section class="sec" id="services">
  <div class="container">
    <div class="sec-head reveal">
      <span class="eyebrow">{t['svc_k']}</span>
      <h2>{h['svc_h']}</h2>
      <p>{t['svc_p']}</p>
    </div>
    <div class="tracks">
      <article class="track-card t-ai reveal">
        <span class="t-no ltr">01 — AI TRANSFORMATION</span>
        <h3>{t['ai_tag']}</h3>
        <p>{t['ai_p']}</p>
        <ul class="chips">{chips(h['ai_chips'])}</ul>
        <div class="t-mock" aria-hidden="true">
          <div class="chat-ui"><div class="msg me">{h['chat_me']}</div><div class="msg bot">{h['chat_bot']}</div><div class="typing"><i></i><i></i><i></i></div></div>
        </div>
        <a class="t-link" href="{mailto}" data-consult="ai">{h['ai_cta']} <span>{'←' if rtl else '→'}</span></a>
      </article>
      <article class="track-card t-mk reveal d1">
        <span class="t-no ltr">02 — DIGITAL MARKETING</span>
        <h3>{t['mk_tag']}</h3>
        <p>{t['mk_p']}</p>
        <ul class="chips">{chips(h['mk_chips'])}</ul>
        <div class="t-mock" aria-hidden="true">
          <div class="kpi-ui"><div class="kpi"><span>{h['kpi']}</span><b>4.6x</b><span>{h['mock_note']}</span></div><div class="spark"><svg viewBox="0 0 200 60" preserveAspectRatio="none"><path d="M0 50 L25 44 L50 46 L75 34 L100 36 L125 24 L150 26 L175 12 L200 8"/></svg></div></div>
        </div>
        <a class="t-link" href="{mailto}" data-consult="mk">{h['mk_cta']} <span>{'←' if rtl else '→'}</span></a>
      </article>
    </div>
  </div>
</section>

<div class="word-marquee" aria-hidden="true"><div class="wtrack">{'<span>AI</span><i>·</i><span class="o">MARKETING</span><i>·</i><span>GROWTH</span><i>·</i><span class="o">AUTOMATION</span><i>·</i><span>ADS</span><i>·</i><span class="o">CONTENT</span><i>·</i>' * 2}</div></div>

<section class="sec sec-alt" id="about">
  <div class="container about">
    <div class="about-copy reveal">
      <span class="eyebrow">{t['ab_k']}</span>
      <h2><span class="ln">{h['ab_h1']}</span><span class="ln">{h['ab_h2']}</span></h2>
      <p>{h['ab_p']}</p>
      <div class="values">{values}</div>
    </div>
    <div class="stats">{stats}</div>
  </div>
</section>

<section class="sec" id="work">
  <div class="container">
    <div class="sec-head row reveal">
      <div><span class="eyebrow">{h['cs_k']}</span><h2>{h['cs_h']}</h2></div>
      <div class="car-nav"><button class="pill-btn icon" type="button" data-car="prev" aria-label="{h['prev']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{'M9 6l6 6-6 6' if rtl else 'M15 6l-6 6 6 6'}"/></svg></button><button class="pill-btn icon" type="button" data-car="next" aria-label="{h['next']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{'M15 6l-6 6 6 6' if rtl else 'M9 6l6 6-6 6'}"/></svg></button></div>
    </div>
    <div class="cases" id="cases">{cases}</div>
    <p class="cases-note">{h['cs_note']}</p>
  </div>
</section>

<section class="sec sec-alt tint-sky" id="sectors">
  <div class="container">
    <div class="sec-head center reveal"><span class="eyebrow">{h['sc_k']}</span><h2>{h['sc_h']}</h2><p>{h['sc_p']}</p></div>
    <div class="sectors">{sectors}</div>
  </div>
</section>

<section class="sec">
  <div class="container why">
    <div class="why-badge reveal">
      <img src="{a}partner.svg" alt="Google Partner" width="150" height="144">
      <p>{t['why'][0][1]}</p>
      <a href="{PARTNER}" target="_blank" rel="noopener">{h['verify']}</a>
    </div>
    <div class="why-list">
      <div class="sec-head reveal"><span class="eyebrow">{t['why_k']}</span><h2>{h['wy_h']}</h2></div>
      <div class="why-grid">{why}</div>
    </div>
  </div>
</section>

<section class="sec sec-alt" id="contact">
  <div class="container contact">
    <div class="contact-copy reveal">
      <span class="eyebrow">{h['ct_k']}</span>
      <h2>{h['ct_h']}</h2>
      <p>{t['ct_p']}</p>
      <ul class="c-list">
        <li><span class="s-ic">{I['mail']}</span><a class="ltr" href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><span class="s-ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg></span>{h['where']}</li>
      </ul>
    </div>
    <form class="form-card reveal d1" id="contactForm" novalidate data-req="{h['f_req']}" data-err="{h['f_err']}" data-sending="{h['f_sending']}" data-subject="{h['f_subject']}">
      <div class="f-row"><label>{h['f_name']} *<input name="name" autocomplete="name" required placeholder="{h['f_name_ph']}"></label><label>{h['f_co']} *<input name="company" autocomplete="organization" required placeholder="{h['f_co_ph']}"></label></div>
      <div class="f-row"><label>{h['f_email']} *<input name="email" type="email" autocomplete="email" inputmode="email" dir="ltr" required placeholder="name@company.com"></label><label>{h['f_phone']}<input name="phone" type="tel" autocomplete="tel" inputmode="tel" dir="ltr" placeholder="{h['f_phone_ph']}"></label></div>
      <fieldset class="seg"><legend>{h['f_need']}</legend>{needs}</fieldset>
      <label>{h['f_msg']}<textarea name="message" rows="3" placeholder="{h['f_msg_ph']}"></textarea></label>
      <input type="checkbox" name="botcheck" class="c-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <p class="f-err" role="alert" hidden></p>
      <button class="btn btn-primary btn-block" type="submit">{h['f_send']} {arr}</button>
      <p class="ok" role="status" hidden>{h['f_ok']}</p>
    </form>
  </div>
</section>
</main>

<footer class="foot">
  <div class="container">
    <div class="foot-grid">
      <div><img class="logo-d" src="{a}logo-white.png" alt="MoreGrowth" width="134" height="34" loading="lazy"><img class="logo-l" src="{a}logo-navy.png" alt="MoreGrowth" width="134" height="34" loading="lazy"><p>{h['ft_p']}</p></div>
      <div><h4>{h['ft_svc']}</h4>{svc_links}</div>
      <div><h4>{h['ft_co']}</h4>{co_links}<a href="{t['path']}privacy/">{PRIVACY[t['lang']]['link']}</a></div>
      <div><h4>{h['ft_follow']}</h4><div class="socials">{socials}</div><span class="handle">@moregrowthco</span></div>
    </div>
    <div class="foot-bottom"><span>© <span id="y">2026</span> {t['company']}. {t['rights']}.</span><span class="ltr">moregrowth.co</span></div>
  </div>
</footer>
<script src="{a}main.js?v={vm}" defer></script>
<script src="{a}home.js?v={vh}" defer></script>
</body>
</html>
"""
