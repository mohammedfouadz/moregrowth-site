"""Rebuild / support campaign page (AR + EN), unlisted and noindex.

Run from the repo root:  python3 _source/rebuild.py
Writes /rebuild/index.html and /en/rebuild/index.html, reusing the head,
header and footer of the privacy pages so the chrome stays identical.
Edit the TEXT dicts and BUDGET below, then re-run.
"""
import re, pathlib, html, json, datetime
import hashlib as _hl
def _ver(path):
    with open(path,'rb') as f: return _hl.md5(f.read()).hexdigest()[:8]
VER_CSS=_ver('assets/rebuild.css'); VER_JS=_ver('assets/rebuild.js')

ROOT = pathlib.Path(__file__).resolve().parent.parent
# All campaign numbers live in assets/rebuild/campaign.json (also read live by the page).
DATA = json.loads((ROOT / "assets/rebuild/campaign.json").read_text(encoding="utf-8"))
GOAL = DATA["goal"]
RAISED = DATA["raised"]
SUPPORTERS = DATA["supporters"]
DONATE_URL = DATA["donate_url"]

# Team cards (names/roles from Mohammed 2026-12-16). photo: path under assets/rebuild/team/ or "".
# bio_ar / bio_en: short story, filled in when Mohammed sends them.
TEAM = [
    dict(ar="أحمد حسونة", en="Ahmed Hassouna", role_ar="مصمم جرافيك", role_en="Graphic Designer", photo="", bio_ar="", bio_en=""),
    dict(ar="إيمان الزعلان", en="Eman Alzaalan", role_ar="مديرة حسابات", role_en="Account Manager", photo="", bio_ar="", bio_en=""),
    dict(ar="محمد فؤاد", en="Mohammed Fouad", role_ar="المدير التنفيذي", role_en="Chief Executive Officer", photo="", bio_ar="", bio_en=""),
    dict(ar="بشرى أبو معيلق", en="Bushra Abu Mueileq", role_ar="متخصصة إعلانات ممولة", role_en="Paid Ads Specialist", photo="", bio_ar="", bio_en=""),
    dict(ar="نهلة جعرور", en="Nahla Jarour", role_ar="متخصصة SEO", role_en="SEO Specialist", photo="", bio_ar="", bio_en=""),
    dict(ar="محمد قاسم", en="Mohammed Qasem", role_ar="مطور برمجيات", role_en="Software Developer", photo="", bio_ar="", bio_en=""),
]

# (ar, en, amount for 3 months) — salaries/workspace from Mohammed, rest estimates
BUDGET = [
    ("رواتب فريق غزة (6 موظفين × 600 دولار شهريًا)", "Gaza team salaries (6 people × $600/month)", 10800),
    ("جلب عقود العملاء لضمان الرواتب بعد الحملة (1,500 دولار شهريًا)", "Winning client contracts to keep salaries going after the campaign ($1,500/month)", 4500),
    ("أجهزة بدل التي فُقدت", "Laptops and phones to replace what was lost", 5000),
    ("غرفة العمل في غزة (600 دولار شهريًا)", "Gaza workspace room ($600/month)", 1800),
    ("الأدوات والاشتراكات (300 دولار شهريًا)", "Software and subscriptions ($300/month)", 900),
    ("الأوراق القانونية في فلسطين", "Legal papers in Palestine", 1500),
    ("مزودو الخدمات المحاسبية والقانونية (150 دولار شهريًا)", "Accounting and legal providers ($150/month)", 450),
]
assert sum(b[2] for b in BUDGET) == GOAL

ICON_IMG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="2"/><path d="m21 16-5-5-9 9"/></svg>'
ICON_USER = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6"/></svg>'
ARROW = '<svg class="arrow" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

T = {
"ar": dict(
    tpl="privacy/index.html", out="rebuild/index.html", url="https://moregrowth.co/rebuild/",
    assets="../assets", locale="ar_AR", cur="عربي",
    title="نعيد البناء لنُمكّن | ساعد فريق مورجروث في غزة على إعالة نفسه من جديد",
    desc="لا نطلب منك أن تعيلنا، بل أن تساعدنا لنعود قادرين على إعالة أنفسنا. 6 أشخاص في غزة، 6 مصادر دخل، وفرصة جديدة للبدء.",
    mani="لا نطلب منك أن تعيلنا، بل أن تساعدنا لنعود قادرين على إعالة أنفسنا.", mani_sub="6 أشخاص. 6 مصادر دخل. فرصة جديدة للبدء.",
    kicker="MOREGROWTH | نعيد البناء لنُمكّن",
    h1="دُمّر مكتبنا ثلاث مرات،<br><span class=\"grad\">لكن أحلام فريقنا لم تُدمّر.</span>",
    sub="ساعدنا في إعادة 6 أشخاص في غزة إلى وظائفهم، واستعادة مصدر دخلهم وبناء مستقبلهم من جديد.",
    lead="مورجروث للحلول الرقمية شركة تسويق رقمي من غزة، وشريك معتمد من Google منذ 2020.",
    hstats=[("6", "فرص عمل"), ("90", "يومًا لإعادة التشغيل"), ("24,950$", "هدف الحملة")], every="كل مساهمة، مهما كان حجمها، تقرّبنا من العودة.",
    cta="ساهم في عودتهم إلى العمل", cta2="اقرأ قصتنا",
    raised="جُمع حتى الآن", of="من هدف", supporters="داعمًا", soon="تنطلق الحملة قريبًا", count="عدد الداعمين حتى الآن:", goal="الهدف",
    photo_cap="مبنى مكتبنا في غزة بعد القصف",
    slides=[("بعد القصف", "مبنى مكتبنا في غزة بعد القصف"), ("قبل الحرب", "مدخل مكتبنا في غزة"), ("قبل الحرب", "من داخل مكتبنا في غزة"), ("قبل الحرب", "يوم عمل عادي في مكتبنا"), ("الفريق", "جزء من فريقنا في غزة"), ("الفريق", "إفطار جماعي للفريق في رمضان"), ("أثرنا", "تدريب الطلاب والخريجين على العمل الحر مع حاضنة يوكاس التكنولوجية")],
    sl_prev="الصورة السابقة", sl_next="الصورة التالية", sl_label="صور من مورجروث", sl_go="الانتقال إلى الصورة",
    stats=[("15+", "موظفًا قبل الحرب، يعيلون عائلات كثيرة"), ("عشرات", "العملاء في السعودية وفلسطين والكويت والبحرين"), ("3", "مرات دُمّر فيها مكتبنا"), ("2020", "شريك معتمد من Google منذ")],
    story_k="قصتنا", story_h="من فريق يكبر إلى مكتب تحت الركام",
    ch=[
        ("ما بنيناه", "في غزة بنينا مورجروث للحلول الرقمية: فريق من أكثر من 15 موظفًا وموظفة، يعيل عملهم عائلات كثيرة. منذ 2020 ونحن شريك معتمد من Google، وخدمنا عشرات العملاء في السعودية وفلسطين والكويت والبحرين في التسويق الرقمي والإعلانات المدفوعة وكتابة المحتوى والاستشارات التسويقية."),
        ("ما حدث", "في الحرب دُمّر مكتبنا ثلاث مرات. في كل مرة كنا نجمع ما تبقى ونبدأ من جديد، حتى لم يبقَ ما نجمعه. توقفت العقود، وضاعت المشاريع، وتفرّق الفريق."),
        ("لماذا لم نتوقف", "الشركة ما زالت قائمة، لكن عملها متوقف اليوم. لدينا فريق جاهز للعمل في فلسطين وعُمان، يملك الخبرة والعلاقات، لكنه بلا مكتب ولا تمويل يغطي تكاليف التشغيل. أعدنا بناء موقعنا وهويتنا استعدادًا للعودة. ما ينقصنا هو الشيء الوحيد الذي لا يُبنى بالإصرار وحده: ثلاثة أشهر من التكاليف الجارية حتى نستأنف العمل وتقف الشركة على قدميها من جديد."),
    ],
    ph_team="صورة الفريق في المكتب (قريبًا)",
    ba_k="قبل وبعد", ba_h="المكتب الذي عملنا منه",
    before="قبل الحرب", after="بعد القصف", ph_before="صورة المكتب قبل الحرب (قريبًا)",
    tl=[("المرة الأولى", "التاريخ قريبًا"), ("المرة الثانية", "التاريخ قريبًا"), ("المرة الثالثة", "التاريخ قريبًا")],
    team_k="الفريق", team_h="تعرّف على الأشخاص الذين ستساعدهم في العودة إلى العمل", team_p="خلف كل راتب في هذه الميزانية شخص وعائلة. هؤلاء زملاؤنا الذين يعودون إلى العمل بدعمك.", ph_member="زميل من الفريق",
    impact_k="مسؤوليتنا المجتمعية", impact_h="لم نكن شركة أرباح فقط",
    impact_p="جزء من عملنا كان دائمًا لمجتمعنا في غزة، وإعادة الفريق تعني عودة هذا الأثر أيضًا.",
    impact=[
        ("+500", "طالب وخريج في آخر سنة", "قدّمنا دورات تدريبية تعزز ثقافة العمل الحر وبناء الدخل لدى الأفراد وخريجي الجامعات."),
        ("UCAS", "بالشراكة مع حاضنة UCAS", "دعمنا بالشراكة مع مؤسسات مثل حاضنة UCAS التابعة للكلية الجامعية للعلوم التطبيقية التسويق والمبيعات لمشاريع نسائية منزلية عديدة، تعزيزًا لدور المرأة في المجتمع."),
        ("غزة", "مع مجتمع غزة التقني", "ساهمنا في الأعمال الخيرية من خلال مجتمع غزة التقني، كجزء من مسؤوليتنا كشركة."),
    ],
    road_k="خارطة الطريق", road_h="من المساهمة إلى الاستدامة", road_p="هدف هذه الحملة ألا نحتاج إلى حملة أخرى. هذه خطتنا للأيام التسعين:",
    road=[("الشهر الأول | العودة إلى العمل", "تجهيز مساحة العمل والأجهزة، وإعادة تشغيل الفريق، وبدء التواصل مع العملاء السابقين."),
          ("الشهر الثاني | استعادة النشاط التجاري", "تنفيذ حملات استقطاب العملاء، وتقديم العروض التجارية، والعمل على المشاريع الجديدة."),
          ("الشهر الثالث | بناء الدخل المستدام", "توقيع عقود متكررة، وتغطية أكبر قدر ممكن من التكاليف التشغيلية من إيرادات الشركة.")],
    road_goal_h="الهدف النهائي", road_goal="شركة قادرة على الاستمرار من إيراداتها بدلًا من الاعتماد على التبرعات.",
    plan_k="ما سنبنيه", plan_h="نعيد تشغيل فريق غزة أولًا",
    plan=[
        ("الأولوية", "إعادة تشغيل فريق غزة", "6 من زملائنا يعودون إلى العمل برواتب منتظمة، من غرفة عمل مستقلة نستأجرها في غزة ومجهزة بالكهرباء والإنترنت، ليداوموا منها ويخدموا عملاء من المنطقة العربية والعالم."),
        ("بالتوازي", "التوسع في المنطقة العربية", "انطلاقًا من مقرنا المسجل في سلطنة عُمان، نبني قاعدة عملاء في المنطقة في التسويق الرقمي والتحول بالذكاء الاصطناعي، حتى يتحول هذا الدعم إلى دخل مستدام بعد الأشهر الثلاثة."),
    ],
    legal_h="ولنعمل بشكل قانوني سليم، نسوّي أوراقنا",
    legal=[("في فلسطين", ["تجديد السجل التجاري", "عضوية اتحاد شركات أنظمة المعلومات الفلسطيني (PITA)", "تخليص الضرائب المتراكمة"])],
    mk_h="لماذا نخصص 4,500 دولار لجلب العملاء؟",
    mk_p="التبرعات تغطي ثلاثة أشهر فقط، والعقود التجارية هي ما يضمن استمرار الرواتب بعدها. هذا المبلغ ليس للترويج لاسمنا، بل لاستقطاب عملاء يدفعون رواتب الفريق من دخل حقيقي، حتى لا نحتاج إلى حملة أخرى.",
    mk_how_h="كيف نستقطب العملاء", mk_how=["تواصل مباشر مع الشركات في الخليج عبر LinkedIn والبريد، بعروض مخصصة لكل شركة.", "حملات إعلانية صغيرة ومستهدفة لأصحاب الشركات في السعودية وعُمان والخليج، نقيس فيها تكلفة كل طلب.", "منصات العمل الحر مثل Upwork، ودراسات حالة من نتائج عملائنا السابقين."],
    mk_goal_h="النتيجة التي نستهدفها", mk_goal="بنهاية الأشهر الثلاثة: عقود شهرية لا تقل عن 3,600 دولار، وهي رواتب الفريق الستة، ليستمر الفريق دون تبرعات جديدة. وسننشر عدد العقود الموقعة في التقرير الشهري.",
    budget_k="أين تذهب الأموال", budget_h="24,950 دولار لثلاثة أشهر",
    budget_p="الرواتب هي الجزء الأكبر من المبلغ، ويليها جلب عقود العملاء. الأرقام أدناه خطتنا الحالية، وسننشر ما يُصرف فعلًا كل شهر.",
    total="المجموع", phases=[("المرحلة الأولى: 24,700 دولار", "الأجهزة، والأوراق القانونية، وأول ثلاثة أشهر من التشغيل."), ("المرحلة الثانية: 24,700 دولار", "الأشهر من الرابع إلى السادس، والتوسع في المنطقة.")],
    ways_k="طرق الدعم", ways_h="أربع طرق لتكون جزءًا من العودة", ways_p="لسنا حملة إنسانية تقليدية: فريقنا يملك مهارات يمكنك الاستفادة منها مباشرة.",
    ways=[("heart", "ساهم ماليًا", "ادعم تكاليف إعادة التشغيل ورواتب الفريق.", "الأفراد", "تبرّع الآن", "give"),
          ("brief", "امنحنا مشروعًا", "تعاقد مع الفريق لتنفيذ خدمات التسويق لشركتك.", "الشركات وأصحاب الأعمال", "اطلب عرضًا", "project"),
          ("hands", "كن راعيًا للعودة", "ساهم في تغطية راتب موظف أو تجهيز مساحة العمل.", "المؤسسات والرعاة", "تواصل للرعاية", "sponsor"),
          ("share", "شارك قصتنا", "ساعدنا في الوصول إلى داعمين وعملاء محتملين.", "الجميع", "", "share")],
    ways_note="بحكم طبيعة عملنا، قد يكون عقد تسويق مستمر مع شركة واحدة أكثر قيمة على المدى الطويل من تبرعات فردية كثيرة.",
    share_txt="دُمّر مكتب مورجروث في غزة ثلاث مرات، والفريق يعود إلى العمل. ادعمهم أو شارك قصتهم:", copy="نسخ الرابط", copied="تم النسخ",
    proj_subj="طلب عرض خدمات تسويق", spon_subj="رعاية عودة فريق مورجروث",
    sup_k="كيف تشارك", sup_h="كل مساهمة تذهب إلى بند محدد",
    tiers=[("300$", "شهر من البرامج والأدوات"), ("600$", "راتب شهر لزميل في غزة"), ("3,600$", "شهر كامل من رواتب الفريق")],
    any_amt="أو أي مبلغ تختاره",
    methods_h="تبرّع بأمان", methods_p="نستقبل التبرعات عبر منصة Ko-fi، والدفع من خلالها آمن وموثوق.", give_btn="تبرّع عبر Ko-fi", wa_note="لطرق تبرع أخرى، تواصل معنا عبر واتساب:", secure="تبرّع آمن وموثوق عبر منصة Ko-fi",
    mail_btn="راسلنا للدعم", mail_subj="دعم إعادة بناء مورجروث",
    biz_h="ادعمنا بالمشاريع وفرص العمل", biz_p="من أقوى أشكال الدعم أن توفّر لفريقنا مشروعًا أو فرصة عمل: حملة تسويقية، أو محتوى، أو إعلانات مدفوعة لشركتك أو لشركة تعرفها. ويمكنك أيضًا شراء خدمات مقدمًا أو رعاية الحملة.",
    trust_k="الشفافية", trust_h="نلتزم أمامك بما يلي",
    trust=["تقرير شهري على هذه الصفحة بما جُمع وما صُرف وما تحقق.", "إن جمعنا أكثر من الهدف نمدد فترة التشغيل، وإن جمعنا أقل نحمي الرواتب أولًا.", "رسالة شكر شخصية لكل داعم، وحائط شكر لمن يرغب بظهور اسمه أو شعار شركته.", "الشركة مسجلة في سلطنة عُمان، ويمكنك التحقق من شراكتنا مع Google من الرابط أدناه."],
    partner_link="ملفنا على Google Partners",
    faq_h="أسئلة شائعة",
    faq=[("هل الدعم معفى من الضريبة؟", "لا. نحن شركة ولسنا جمعية خيرية، لذلك لا يمكننا إصدار إيصال إعفاء ضريبي. يمكن للشركات الحصول على فاتورة إذا اشترت خدمات مقدمًا."),
         ("كيف أتبرع؟", "عبر صفحة حملتنا على منصة Ko-fi، والدفع من خلالها آمن وموثوق. تُصرف التبرعات على البنود المعلنة في هذه الصفحة."),
         ("كيف أعرف أين صُرفت مساهمتي؟", "ننشر تقريرًا شهريًا على هذه الصفحة، ونجيب على أي سؤال عبر info@moregrowth.co.")],
    sign="محمد، مؤسس مورجروث", sign_p="شكرًا لأنك قرأت قصتنا. مشاركتك لهذه الصفحة دعم أيضًا.",
),
"en": dict(
    tpl="en/privacy/index.html", out="en/rebuild/index.html", url="https://moregrowth.co/en/rebuild/",
    assets="../../assets", locale="en_US", cur="EN",
    title="Rebuild to Empower | Help our Gaza team support themselves again",
    desc="We are not asking you to support us. We are asking you to help us support ourselves again. 6 people in Gaza, 6 incomes, one fresh start.",
    mani="We are not asking you to support us. We are asking you to help us support ourselves again.", mani_sub="6 people. 6 incomes. One fresh start.",
    kicker="MOREGROWTH | Rebuild to Empower",
    h1="Our office was destroyed three times,<br><span class=\"grad\">but our team's dreams were not.</span>",
    sub="Help us bring 6 people in Gaza back to their jobs, restore their income and rebuild their future.",
    lead="MoreGrowth Digital Solutions is a digital marketing agency from Gaza and a Google Partner since 2020.",
    hstats=[("6", "jobs"), ("90", "days to restart"), ("$24,950", "campaign goal")], every="Every contribution, whatever its size, brings us closer to coming back.",
    cta="Help them get back to work", cta2="Read our story",
    raised="raised so far", of="of", supporters="supporters", soon="Campaign opens soon", count="Supporters so far:", goal="Goal",
    photo_cap="Our office building in Gaza after the strike",
    slides=[("After the strike", "Our office building in Gaza after the strike"), ("Before the war", "The entrance to our office in Gaza"), ("Before the war", "Inside our office in Gaza"), ("Before the war", "An ordinary working day in our office"), ("The team", "Part of our team in Gaza"), ("The team", "Our team's Ramadan iftar together"), ("Our impact", "Training students and graduates in freelancing with the UCAS Technology Incubator")],
    sl_prev="Previous photo", sl_next="Next photo", sl_label="Photos from MoreGrowth", sl_go="Go to photo",
    stats=[("15+", "people on our team before the war, supporting many families"), ("Dozens", "of clients in Saudi Arabia, Palestine, Kuwait and Bahrain"), ("3", "times our office was destroyed"), ("2020", "Google Partner since")],
    story_k="Our story", story_h="From a growing team to an office under rubble",
    ch=[
        ("What we built", "In Gaza we built MoreGrowth Digital Solutions: a team of more than 15 people whose salaries supported many families. Since 2020 we have been a Google Partner, serving dozens of clients in Saudi Arabia, Palestine, Kuwait and Bahrain with digital marketing, paid ads, content and marketing consulting."),
        ("What happened", "During the war our office was destroyed three times. Each time we gathered what was left and started again, until there was nothing left to gather. Contracts stopped, projects were lost, and the team was scattered."),
        ("Why we didn't stop", "The company still exists, but our work is on hold today. We have a team in Palestine and Oman that is ready to work, with the skills and the relationships, but no office and no funding for running costs. We have rebuilt our website and brand so we are ready to return. What we lack is the one thing determination alone can't build: three months of running costs so we can resume work and the business can carry itself again."),
    ],
    ph_team="Team photo at the office (coming soon)",
    ba_k="Before and after", ba_h="The office we worked from",
    before="Before the war", after="After the strike", ph_before="Office before the war (coming soon)",
    tl=[("First time", "Date coming soon"), ("Second time", "Date coming soon"), ("Third time", "Date coming soon")],
    team_k="The team", team_h="Meet the people you will help get back to work", team_p="Behind every salary in this budget is a person and a family. These are the colleagues returning to work with your support.", ph_member="Team member",
    impact_k="Social responsibility", impact_h="We were never only about profit",
    impact_p="Part of our work has always gone back to our community in Gaza. Bringing the team back brings that impact back too.",
    impact=[
        ("500+", "students and graduates in the last year", "Our training courses build a freelancing culture and help individuals and university graduates earn an income."),
        ("UCAS", "with the UCAS incubator", "Together with partners such as the UCAS incubator at the University College of Applied Sciences, we supported marketing and sales for many home-based businesses run by women."),
        ("Gaza", "with the Gaza tech community", "We contribute to charitable work through Gaza's tech community, as part of our responsibility as a company."),
    ],
    road_k="Roadmap", road_h="From your support to standing on our own", road_p="The goal of this campaign is to never need another one. Here is our plan for the 90 days:",
    road=[("Month 1 | Back to work", "Set up the workspace and equipment, restart the team, and reconnect with past clients."),
          ("Month 2 | Restarting the business", "Run client-acquisition campaigns, send proposals, and deliver new projects."),
          ("Month 3 | Building lasting income", "Sign recurring contracts and cover as much of our running costs as possible from company revenue.")],
    road_goal_h="The end goal", road_goal="A company that sustains itself from its own revenue, not from donations.",
    plan_k="What we will build", plan_h="Restarting our Gaza team comes first",
    plan=[
        ("Priority", "Restart the Gaza team", "Six of our colleagues return to work on regular salaries, from a dedicated room we rent in Gaza with power and internet, serving clients across the Arab region and beyond."),
        ("In parallel", "Grow across the Arab region", "From our registered company in Oman we build a client base for digital marketing and AI transformation, so this support turns into sustainable revenue after three months."),
    ],
    legal_h="And we put our legal house in order",
    legal=[("In Palestine", ["Renew our commercial registration", "Membership of PITA, the Palestinian IT Association", "Clear accumulated taxes"])],
    budget_k="Where the money goes", budget_h="$24,950 for three months",
    mk_h="Why $4,500 for winning clients?",
    mk_p="Donations cover three months. Client contracts are what keep salaries paid after that. This money is not for promoting our name: it goes to winning clients whose fees pay the team from real revenue, so we never need another campaign.",
    mk_how_h="How we win clients", mk_how=["Direct outreach to companies in the Gulf through LinkedIn and email, with a tailored proposal for each.", "Small, targeted ad campaigns aimed at business owners in Saudi Arabia, Oman and the Gulf, measuring the cost of every lead.", "Freelance platforms such as Upwork, plus case studies from results we delivered for past clients."],
    mk_goal_h="The result we are aiming for", mk_goal="By the end of the three months: at least $3,600 a month in client contracts, the cost of the six salaries, so the team carries on without new donations. We will publish the number of signed contracts in each monthly report.",
    budget_p="Salaries are the largest part of the total, followed by winning client contracts. These figures are our current plan, and we will publish actual spending every month.",
    total="Total", phases=[("Phase 1: $24,700", "Equipment, legal papers and the first three months of operations."), ("Phase 2: $24,700", "Months four to six, and regional growth.")],
    ways_k="Ways to help", ways_h="Four ways to be part of our comeback", ways_p="This is not a typical aid campaign: our team has skills you can put to work directly.",
    ways=[("heart", "Give", "Fund the restart costs and the team's salaries.", "Individuals", "Donate now", "give"),
          ("brief", "Give us a project", "Hire the team to run marketing for your company.", "Companies and business owners", "Request a proposal", "project"),
          ("hands", "Sponsor the comeback", "Cover a team member's salary or the workspace setup.", "Organisations and sponsors", "Talk to us about sponsoring", "sponsor"),
          ("share", "Share our story", "Help us reach supporters and potential clients.", "Everyone", "", "share")],
    ways_note="Given what we do, one ongoing marketing contract with a company can be worth more over time than many individual donations.",
    share_txt="MoreGrowth's office in Gaza was destroyed three times, and the team is going back to work. Support them or share their story:", copy="Copy link", copied="Copied",
    proj_subj="Marketing services proposal request", spon_subj="Sponsoring the MoreGrowth comeback",
    sup_k="How to help", sup_h="Every contribution goes to a specific line",
    tiers=[("$300", "A month of software and tools"), ("$600", "One month's salary for a colleague in Gaza"), ("$3,600", "A full month of team salaries")],
    any_amt="Or any amount you choose",
    methods_h="Give securely", methods_p="We take donations through Ko-fi, so your payment is safe and trusted.", give_btn="Donate on Ko-fi", wa_note="For other ways to give, reach us on WhatsApp:", secure="Safe, trusted giving through Ko-fi",
    mail_btn="Email us to give", mail_subj="Supporting the MoreGrowth rebuild",
    biz_h="Send us work", biz_p="One of the strongest ways to help is to bring our team a project or a job: a marketing campaign, content or paid ads for your company or one you know. You can also prepay for services or sponsor the campaign.",
    trust_k="Transparency", trust_h="Our commitments to you",
    trust=["A monthly report on this page: what came in, what was spent, and what it achieved.", "If we raise more, we extend the runway. If we raise less, salaries are protected first.", "A personal thank-you to every supporter, and a thank-you wall for those who want their name or logo shown.", "We are a registered company in Oman, and you can verify our Google Partner status below."],
    partner_link="Our Google Partners profile",
    faq_h="Questions",
    faq=[("Is my support tax-deductible?", "No. We are a company, not a charity, so we can't issue tax receipts. Businesses that prepay for services receive a normal invoice."),
         ("How do I give?", "Through our campaign page on Ko-fi, where payment is safe and trusted. Donations go to the budget lines shown on this page."),
         ("How will I know how it was spent?", "We publish a monthly report on this page and answer any question at info@moregrowth.co.")],
    sign="Mohammed, founder of MoreGrowth", sign_p="Thank you for reading our story. Sharing this page is support too.",
),
}


# ---- CRO additions (2026-12-17) ----
T["ar"].update(
    og_title="دُمّر مكتبنا ثلاث مرات، لكن أحلام فريقنا لم تُدمّر.",
    og_desc="ساعد فريق MoreGrowth في غزة على العودة إلى العمل واستعادة مصادر دخله وبناء مستقبل مهني مستدام.",
    p_raised="المبلغ المحصّل", p_left="المتبقي", p_goal="الهدف", p_sup="عدد الداعمين", p_pct="من الهدف",
    p_upd="آخر تحديث للأرقام:", p_manual="تُحدَّث الأرقام يدويًا من حساب الحملة على Ko-fi.",
    outbound="سيتم توجيهك إلى صفحة MoreGrowth على Ko-fi لإتمام مساهمتك.",
    road=[("الشهر الأول | إعادة التشغيل", ["إعادة الفريق إلى العمل.", "تجهيز الأجهزة والمعدات.", "تفعيل الأدوات والاشتراكات اللازمة.", "استعادة التواصل مع العملاء السابقين.", "تجهيز خطة استقطاب العملاء."]),
          ("الشهر الثاني | استعادة النشاط التجاري", ["بدء تنفيذ المشاريع الجديدة.", "تقديم العروض التجارية للعملاء المحتملين.", "تفعيل قنوات استقطاب العملاء.", "بناء قاعدة من العقود والإيرادات المتكررة."]),
          ("الشهر الثالث | نحو الاستدامة", ["العمل على الوصول إلى مستهدف الإيرادات الشهرية.", "تقليل الاعتماد على التمويل الخارجي.", "تغطية أكبر قدر ممكن من التكاليف من الإيرادات التجارية.", "نشر تقرير يوضح النتائج المالية والتشغيلية."])],
    road_note="هذه مستهدفات نعمل على تحقيقها، وليست نتائج مضمونة أو إنجازات تحققت بالفعل.",
    road_close="هدفنا ليس الاستمرار في جمع التبرعات، بل الوصول إلى مرحلة يستطيع فيها الفريق الاستمرار من خلال عمله وإيراداته.",
    sus_k="الاستدامة المالية", sus_h="ماذا بعد الأيام التسعين؟",
    sus_p="بعد فترة إعادة التشغيل، يجب أن تغطي إيرادات الشركة تكاليفها الشهرية. هذه المستويات محسوبة من ميزانية الحملة نفسها:",
    sus_levels=[("المستوى الأول: استدامة الرواتب", "تغطية رواتب أعضاء الفريق الستة.", ["salaries"]),
                ("المستوى الثاني: الاستدامة التشغيلية الأساسية", "تغطية الرواتب ومساحة العمل والأدوات الرقمية والخدمات المهنية، دون ميزانية استقطاب العملاء.", ["salaries", "workspace", "tools", "services"]),
                ("المستوى الثالث: الاستدامة والنمو", "تغطية التكاليف الشهرية كاملة، بما فيها ميزانية التسويق واستقطاب العملاء.", ["salaries", "workspace", "tools", "services", "marketing"])],
    sus_month="شهريًا", sus_costs_h="التكاليف الشهرية المقدّرة", sus_total="إجمالي التكاليف الشهرية",
    sus_target_h="المستهدف التجاري المقترح بعد إعادة التشغيل",
    sus_target_p="مستهدف مقترح وليس إيرادًا مضمونًا. يهدف إلى تغطية التكاليف التشغيلية المقدّرة، وترك هامش للتكاليف المتغيرة والاحتياجات الطارئة والنمو التدريجي.",
    sus_note="الوصول إلى نقطة التعادل الفعلية يعتمد أيضًا على تكاليف تنفيذ المشاريع وهوامش الربح والرسوم والضرائب.",
    mk_goal="أن تصل الإيرادات بعد الأشهر الثلاثة إلى مستهدف تجاري مقترح قدره 8,000 دولار شهريًا، يغطي التكاليف الشهرية المقدّرة (انظر «ماذا بعد الأيام التسعين؟»). وسننشر عدد العقود الموقعة في التقرير الشهري.",
    ms_k="أثر التمويل", ms_h="كل خطوة تقرّبنا من العودة",
    ms_p="لا نحتاج إلى بلوغ الهدف كاملًا لنبدأ. التمويل الجزئي يمكن أن يساعد في بدء بعض مراحل إعادة التشغيل، وفق الإمكانيات والأولويات الفعلية:",
    ms_note="الربط بين المحطات والبنود تقديري وفق أولويات الصرف الحالية، وقد يتغير بحسب الاحتياج الفعلي. الرواتب تبقى أولًا دائمًا.",
    ms_now="نحن هنا",
    sup_k="كيف تشارك", sup_h="كل مساهمة تصنع فرقًا",
    sup_p="لا يوجد مبلغ صغير عندما نتشارك هدفًا كبيرًا. اختر المساهمة التي تناسبك وكن جزءًا من عودة فريقنا إلى العمل.",
    g_ind="المساهمات الفردية", g_spon="الرعاية والدعم الكبير", custom="مبلغ آخر", custom_ph="اكتب المبلغ",
    impact_lbl="الأثر التقريبي:", impact_custom="كل مبلغ يضاف إلى التمويل الإجمالي لإعادة التشغيل.",
    give_cta="ساهم في إعادة البناء",
    kofi_hint="Ko-fi لا تتيح تمرير المبلغ تلقائيًا، لذلك أدخل <b><bdi data-amt-echo>25$</bdi></b> في صفحة الدفع.",
    tiers_note="الأثر الموضح تقديري بناءً على ميزانية الحملة، وتُجمع المساهمات ضمن التمويل الإجمالي وتُصرف بحسب أولويات إعادة التشغيل.",
    upd_k="تحديثات الحملة", upd_h="رحلة العودة، خطوة بخطوة", upd_p="نسجّل هنا ما يحدث فعلًا: كل محطة تمويل، وكل خطوة في إعادة التشغيل، وكل تقرير مالي.", upd_more="التفاصيل",
    trust_k="الشفافية", trust_h="ثقتكم مسؤوليتنا",
    trust_p="نؤمن بأن كل شخص يساهم في عودتنا يستحق أن يعرف كيف تُستخدم مساهمته، وما الأثر الذي تساعد في تحقيقه. لذلك نسعى إلى مشاركة تقدمنا المالي والتشغيلي بوضوح وشفافية طوال رحلة إعادة البناء.",
    trust_items=[("كيف تصل المساهمات", "عبر صفحة MoreGrowth على Ko-fi، وتصل إلى حساب PayPal الخاص بالشركة."),
                 ("من يدير الأموال", "إدارة مورجروث للحلول الرقمية، من خلال الشركة المسجلة في سلطنة عُمان."),
                 ("كيف تُخصَّص وتُصرف", "تُجمع المساهمات في تمويل واحد، وتُصرف على بنود الميزانية المعلنة في هذه الصفحة بحسب أولويات إعادة التشغيل، والرواتب أولًا."),
                 ("رسوم الدفع", "لا تقتطع Ko-fi عمولة من المساهمات المباشرة، لكن PayPal أو مزود البطاقة يقتطع رسوم معالجة الدفع المعتادة."),
                 ("توثيق المصروفات", "نحتفظ بفاتورة أو إيصال لكل مصروف، ونلخّص المصروفات بحسب البنود في التقرير الشهري."),
                 ("نشر التحديثات", "تقرير شهري على هذه الصفحة، وتحديثات على صفحاتنا في LinkedIn وبقية الشبكات."),
                 ("إن لم نبلغ الهدف كاملًا", "نبدأ بما يتوفر، ونحمي الرواتب أولًا، ونعيد ترتيب بقية البنود وفق الأولوية."),
                 ("إن تجاوزنا الهدف", "نمدد فترة التشغيل بالمبلغ الإضافي، ونعلن ذلك في التحديث الشهري.")],
    report_h="ما يتضمنه التحديث الشهري",
    report=["إجمالي المساهمات المستلمة.", "المصروفات موزعة بحسب البنود.", "تقدم إعادة التشغيل.", "عدد أعضاء الفريق الذين عادوا إلى العمل.", "التقدم في استقطاب العملاء والمشاريع.", "التحديات والخطوات القادمة."],
    faq_more=[
        ("هل يمكنني المساهمة بمبلغ صغير؟", "نعم. لا يوجد مبلغ صغير، ويمكنك إدخال أي مبلغ تختاره في صفحة Ko-fi ضمن الحد الأدنى الذي تسمح به المنصة."),
        ("هل يمكنني المساهمة دون إنشاء حساب على Ko-fi؟", "نعم، يمكنك الدفع عبر PayPal أو بطاقتك دون إنشاء حساب على Ko-fi."),
        ("من الجهة التي تستقبل الأموال؟", "مورجروث للحلول الرقمية، من خلال الشركة المسجلة في سلطنة عُمان. تصل المساهمات عبر Ko-fi إلى حساب PayPal الخاص بالشركة."),
        ("هل هذه حملة خيرية أم حملة دعم لإعادة تشغيل شركة؟", "هي حملة لدعم إعادة تشغيل شركة تجارية واستعادة فرص العمل لفريقها. نحن لسنا جمعية خيرية مسجلة."),
        ("هل توجد رسوم على المساهمات؟", "لا تقتطع Ko-fi عمولة من المساهمات المباشرة، لكن PayPal أو مزود البطاقة يقتطع رسوم معالجة الدفع المعتادة."),
        ("كيف سيتم استخدام مساهمتي؟", "تُجمع المساهمات في تمويل واحد يُصرف على بنود الميزانية المعلنة في هذه الصفحة، بحسب أولويات إعادة التشغيل والرواتب أولًا. الأثر المذكور بجانب كل مبلغ تقديري."),
        ("كيف يمكنني متابعة تقدم الحملة؟", "من عداد التقدم وقسم «رحلة العودة» في هذه الصفحة، ومن التقرير الشهري وصفحاتنا على LinkedIn وبقية الشبكات (@moregrowthco)."),
        ("ماذا سيحدث إذا لم تصل الحملة إلى هدفها المالي؟", "نبدأ بما يتوفر، ونحمي الرواتب أولًا، ونعيد ترتيب بقية البنود بحسب الأولوية، ونوضح ذلك في التحديث الشهري."),
        ("ماذا سيحدث إذا تجاوزت الحملة هدفها المالي؟", "نمدد فترة التشغيل بالمبلغ الإضافي، ونعلن ذلك في التحديث الشهري."),
        ("هل يمكنني دعم الفريق من خلال التعاقد على خدمات التسويق؟", "نعم، وهذا من أقوى أشكال الدعم. اطلب عرضًا من قسم «أربع طرق لتكون جزءًا من العودة»، أو راسلنا على info@moregrowth.co."),
        ("كيف ستستمر الشركة بعد انتهاء الأشهر الثلاثة؟", "من إيرادات العقود التجارية. نستهدف إيرادات شهرية قدرها 8,000 دولار تغطي التكاليف الشهرية المقدّرة، والتفاصيل في قسم «ماذا بعد الأيام التسعين؟». هذا مستهدف وليس نتيجة مضمونة."),
        ("هل يمكنني المساهمة بشكل شهري؟", "نعم، تتيح صفحة Ko-fi خيار جعل المساهمة شهرية عند الدفع."),
        ("هل سأحصل على تأكيد أو إيصال للمساهمة؟", "يصلك تأكيد بالدفع على بريدك من Ko-fi وPayPal. هذا تأكيد دفع وليس إيصال تبرع خيري. الشركات التي تشتري خدمات مقدمًا تحصل على فاتورة."),
    ],
    sticky="ساهم الآن",
    share_title="دُمّر مكتبنا ثلاث مرات، لكن أحلام فريقنا لم تُدمّر.",
    share_txt="دُمّر مكتبنا ثلاث مرات، لكن أحلام فريقنا لم تُدمّر. ساعد فريق MoreGrowth في غزة على العودة إلى العمل واستعادة مصادر دخله:",
)
T["en"].update(
    og_title="Our office was destroyed three times, but our team's dreams were not.",
    og_desc="Help the MoreGrowth team in Gaza get back to work, restore their income and build a lasting professional future.",
    p_raised="Raised", p_left="Remaining", p_goal="Goal", p_sup="Supporters", p_pct="of the goal",
    p_upd="Figures last updated:", p_manual="Figures are updated by hand from the campaign's Ko-fi account.",
    outbound="You will be taken to MoreGrowth's Ko-fi page to complete your contribution.",
    road=[("Month 1 | Restart", ["Bring the team back to work.", "Set up devices and equipment.", "Activate the tools and subscriptions we need.", "Reconnect with past clients.", "Prepare the client-acquisition plan."]),
          ("Month 2 | Restarting the business", ["Start delivering new projects.", "Send proposals to potential clients.", "Switch on client-acquisition channels.", "Build a base of contracts and recurring revenue."]),
          ("Month 3 | Towards sustainability", ["Work towards the monthly revenue target.", "Reduce reliance on outside funding.", "Cover as much of our costs as possible from client revenue.", "Publish a report on financial and operational results."])],
    road_note="These are targets we are working towards, not guaranteed results or things already achieved.",
    road_close="Our goal is not to keep raising donations, but to reach the point where the team carries on through its own work and revenue.",
    sus_k="Financial sustainability", sus_h="What happens after the 90 days?",
    sus_p="After the restart period, company revenue has to cover monthly costs. These levels are worked out from the campaign budget itself:",
    sus_levels=[("Level 1: Salary sustainability", "Covers the six team members' salaries.", ["salaries"]),
                ("Level 2: Core operating sustainability", "Covers salaries, workspace, digital tools and professional services, without a client-acquisition budget.", ["salaries", "workspace", "tools", "services"]),
                ("Level 3: Sustainability and growth", "Covers the full monthly costs, including marketing and client acquisition.", ["salaries", "workspace", "tools", "services", "marketing"])],
    sus_month="a month", sus_costs_h="Estimated monthly costs", sus_total="Total monthly costs",
    sus_target_h="Proposed revenue target after the restart",
    sus_target_p="A proposed target, not guaranteed revenue. It aims to cover the estimated operating costs, with room for variable costs, emergencies and gradual growth.",
    sus_note="Reaching true break-even also depends on project delivery costs, profit margins, fees and taxes.",
    mk_goal="After the three months, revenue reaching a proposed target of $8,000 a month, covering the estimated monthly costs (see \"What happens after the 90 days?\"). We will publish the number of signed contracts in each monthly report.",
    ms_k="Funding impact", ms_h="Every step brings us closer to coming back",
    ms_p="We don't need the full goal to start. Partial funding can help us begin some stages of the restart, depending on what is actually available and our priorities:",
    ms_note="The link between milestones and budget lines is an estimate based on current spending priorities, and may change with actual needs. Salaries always come first.",
    ms_now="We are here",
    sup_k="How to help", sup_h="Every contribution makes a difference",
    sup_p="No amount is small when we share a big goal. Choose the contribution that suits you and be part of bringing our team back to work.",
    g_ind="Individual contributions", g_spon="Sponsorship and larger support", custom="Other amount", custom_ph="Enter amount",
    impact_lbl="Approximate impact:", impact_custom="Every amount adds to the overall restart funding.",
    give_cta="Contribute to the rebuild",
    kofi_hint="Ko-fi can't receive the amount automatically, so please enter <b><bdi data-amt-echo>$25</bdi></b> on the payment page.",
    tiers_note="The impact shown is an estimate based on the campaign budget. Contributions are pooled into the overall funding and spent according to restart priorities.",
    upd_k="Campaign updates", upd_h="Our journey back, step by step", upd_p="Here we record what actually happens: each funding milestone, each restart step, and each financial report.", upd_more="Details",
    trust_k="Transparency", trust_h="Your trust is our responsibility",
    trust_p="We believe everyone who helps us come back deserves to know how their contribution is used and what it helps achieve. So we share our financial and operational progress clearly throughout the rebuild.",
    trust_items=[("How contributions arrive", "Through MoreGrowth's Ko-fi page, paid into the company's PayPal account."),
                 ("Who manages the funds", "The management of MoreGrowth Digital Solutions, through the company registered in Oman."),
                 ("How funds are allocated and spent", "Contributions are pooled and spent on the budget lines shown on this page according to restart priorities, salaries first."),
                 ("Payment fees", "Ko-fi takes no commission on direct contributions, but PayPal or the card provider charges its usual processing fees."),
                 ("Documenting spending", "We keep an invoice or receipt for every expense and summarise spending by budget line in the monthly report."),
                 ("Publishing updates", "A monthly report on this page, plus updates on our LinkedIn and other social pages."),
                 ("If we don't reach the full goal", "We start with what we have, protect salaries first, and reorder the other lines by priority."),
                 ("If we exceed the goal", "We use the extra to extend the operating period, and say so in the monthly update.")],
    report_h="What each monthly update includes",
    report=["Total contributions received.", "Spending broken down by budget line.", "Progress on the restart.", "How many team members are back at work.", "Progress on winning clients and projects.", "Challenges and next steps."],
    faq_more=[
        ("Can I give a small amount?", "Yes. No amount is too small, and you can enter any amount on the Ko-fi page within the minimum the platform allows."),
        ("Can I give without a Ko-fi account?", "Yes, you can pay with PayPal or a card without creating a Ko-fi account."),
        ("Who receives the money?", "MoreGrowth Digital Solutions, through the company registered in Oman. Contributions arrive via Ko-fi in the company's PayPal account."),
        ("Is this a charity appeal or support for restarting a company?", "It supports restarting a commercial company and bringing back jobs for its team. We are not a registered charity."),
        ("Are there fees on contributions?", "Ko-fi takes no commission on direct contributions, but PayPal or the card provider charges its usual processing fees."),
        ("How will my contribution be used?", "Contributions are pooled and spent on the budget lines shown on this page, according to restart priorities and salaries first. The impact shown next to each amount is an estimate."),
        ("How can I follow the campaign's progress?", "Through the progress counter and the \"Our journey back\" section on this page, the monthly report, and our LinkedIn and other social pages (@moregrowthco)."),
        ("What happens if the campaign doesn't reach its goal?", "We start with what we have, protect salaries first, reorder the other lines by priority, and explain it in the monthly update."),
        ("What happens if the campaign exceeds its goal?", "We use the extra to extend the operating period, and say so in the monthly update."),
        ("Can I support the team by hiring them for marketing?", "Yes, and it is one of the strongest ways to help. Request a proposal in the \"Four ways\" section, or email info@moregrowth.co."),
        ("How will the company carry on after the three months?", "From client revenue. We are aiming for $8,000 a month, enough to cover estimated monthly costs; see \"What happens after the 90 days?\". This is a target, not a guaranteed result."),
        ("Can I give monthly?", "Yes, the Ko-fi page lets you make your contribution monthly at checkout."),
        ("Will I get a confirmation or receipt?", "Ko-fi and PayPal email you a payment confirmation. It is a payment confirmation, not a charitable donation receipt. Companies that prepay for services receive an invoice."),
    ],
    sticky="Contribute now",
    share_title="Our office was destroyed three times, but our team's dreams were not.",
    share_txt="Our office was destroyed three times, but our team's dreams were not. Help the MoreGrowth team in Gaza get back to work and restore their income:",
)

WAYS_ICONS = {
    "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10Z"/>',
    "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
    "hands": '<path d="M7 11l3-3 3 2 4-4 4 4-7 7-3-2-2 2-5-5 3-1Z"/>',
    "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/>',
}

def ph(label, icon=ICON_IMG, cls=""):
    return f'<figure class="rb-ph {cls}"><div>{icon}<span>{label}</span></div></figure>'


SLIDE_MEDIA = [("img", "office-rubble.jpg"), ("img", "office-sign.jpg"), ("img", "office-inside.jpg"), ("video", "office.mp4"), ("img", "team-gaza.jpg"), ("img", "team-iftar.jpg"), ("img", "training.jpg")]
CHEV = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg>'

def hero_slider(t, a):
    bars, slides = [], []
    for i, ((kind, f), (tag, cap)) in enumerate(zip(SLIDE_MEDIA, t["slides"])):
        on = " on" if i == 0 else ""
        if kind == "video":
            media = f'<video src="{a}/rebuild/{f}" poster="{a}/rebuild/office-poster.jpg" muted playsinline preload="none" aria-label="{cap}"></video>'
        else:
            lazy = "" if i == 0 else ' loading="lazy"'
            media = f'<img src="{a}/rebuild/{f}" alt="{cap}" width="600" height="800"{lazy}>'
        slides.append(f'<div class="hs-slide{on}" role="group" aria-roledescription="slide" aria-label="{i+1} / {len(SLIDE_MEDIA)}"{"" if i == 0 else " aria-hidden=\"true\""}>{media}<figcaption class="hs-cap"><small>{tag}</small><span>{cap}</span></figcaption></div>')
        bars.append(f'<button type="button" class="hs-bar" aria-label="{t["sl_go"]} {i+1}"><b></b></button>')
    return (f'<figure class="hs" data-hs data-reveal="zoom" aria-roledescription="carousel" aria-label="{t["sl_label"]}">'
            f'<div class="hs-bars">{"".join(bars)}</div>{"".join(slides)}'
            f'<button type="button" class="hs-nav hs-prev" aria-label="{t["sl_prev"]}">{CHEV}</button>'
            f'<button type="button" class="hs-nav hs-next" aria-label="{t["sl_next"]}">{CHEV}</button></figure>')

def mo_h(h):
    a, _, b = h.partition("|")
    return f'<span class="rb-mo">{a.strip()}</span>{b.strip()}' if b else h

def money(n, lang):
    v = f"{n:,.2f}" if isinstance(n, float) and n % 1 else f"{int(n):,}"
    return f"${v}" if lang == "en" else f"{v}$"


def pct_txt(raised, goal):
    x = raised * 100 / goal
    return f"{x:.0f}%" if x >= 10 or x == 0 else (f"{x:.1f}%" if x >= 1 else f"{x:.2f}%")


def fmt_date(iso, lang):
    d = datetime.date.fromisoformat(iso)
    ar_m = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"]
    return f"{d.day} {ar_m[d.month-1]} {d.year}" if lang == "ar" else d.strftime("%-d %B %Y")


def body(lang, t):
    a = t["assets"]
    pct = round(RAISED * 100 / GOAL)
    mail = f'mailto:info@moregrowth.co?subject={html.escape(t["mail_subj"])}'
    give = DONATE_URL or mail
    ext = ' target="_blank" rel="noopener"' if DONATE_URL else ''
    give_btn = t["give_btn"] if DONATE_URL else t["mail_btn"]
    lock = '<p class="rb-secure"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>' + t["secure"] + '</p>'
    stats = "".join(f'<div data-reveal style="--d:{i*.08}s"><b>{n}</b><span>{s}</span></div>' for i, (n, s) in enumerate(t["stats"]))
    ch = "".join(f'<div class="rb-ch" data-reveal><span class="rb-num">0{i+1}</span><h3>{h}</h3><p>{p}</p></div>' for i, (h, p) in enumerate(t["ch"]))
    tl = "".join(f'<li><b>{h}</b><span>{d}</span></li>' for h, d in t["tl"])
    def card(m):
        nm = m["ar"] if lang == "ar" else m["en"]
        role = m["role_ar"] if lang == "ar" else m["role_en"]
        bio = m["bio_ar"] if lang == "ar" else m["bio_en"]
        words = [w[2:] if w.startswith("ال") else w for w in nm.replace("أبو ", "").replace("Abu ", "").split()[:2]]
        ini = (" " if lang == "ar" else "").join(w[0] for w in words)
        pic = (f'<img src="{a}/rebuild/team/{m["photo"]}" alt="{nm}" loading="lazy" width="320" height="320">' if m["photo"]
               else f'<span class="rb-ini" aria-hidden="true">{ini}</span>')
        return f'<article class="rb-person" data-reveal><div class="rb-pic">{pic}</div><h3>{nm}</h3><p class="rb-role">{role}</p>{f"<p class=rb-bio>{bio}</p>" if bio else ""}</article>'
    team = "".join(card(m) for m in TEAM)
    plan = "".join(f'<article class="rb-card{" rb-prio" if i == 0 else ""}" data-reveal style="--d:{i*.1}s"><span class="rb-tag">{tag}</span><h3>{h}</h3><p>{p}</p></article>' for i, (tag, h, p) in enumerate(t["plan"]))
    road = "".join(f'<li data-reveal style="--d:{k*.08}s"><span class="rb-road-n">{k+1}</span><div><h3>{h}</h3><p>{d}</p></div></li>' for k, (h, d) in enumerate(t["road"]))
    road += f'<li class="rb-road-goal" data-reveal><span class="rb-road-n"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 21V4m0 0h11l-2 4 2 4H5"/></svg></span><div><h3>{t["road_goal_h"]}</h3><p>{t["road_goal"]}</p></div></li>'
    legal = "".join(f'<div class="rb-legal-col"><h4>{h}</h4><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>' for h, items in t["legal"])
    mx = max(b[2] for b in BUDGET)
    i = 0 if lang == "ar" else 1
    rows = "".join(f'<li><span class="rb-b-l">{b[i]}</span><span class="rb-b-bar"><i style="--w:{b[2]*100/mx:.1f}%"></i></span><span class="rb-b-v">{money(b[2], lang)}</span></li>' for b in BUDGET)
    phases = "".join(f'<div><b>{h}</b><p>{p}</p></div>' for h, p in t["phases"])
    trust = "".join(f"<li>{x}</li>" for x in t["trust"])
    impact = "".join(f'<article class="rb-card rb-impact" data-reveal style="--d:{k*.08}s"><b>{n}</b><span class="rb-tag">{tag}</span><p>{p}</p></article>' for k, (n, tag, p) in enumerate(t["impact"]))
    hstats = "".join(f'<div><b>{n}</b><span>{l}</span></div>' for n, l in t["hstats"])
    import urllib.parse as up
    share_u = t["url"]
    su = up.quote(share_u)
    st = up.quote(t["share_txt"] + " " + share_u)
    sx = up.quote(t["share_txt"])
    sb = [("whatsapp", "WhatsApp", f"https://wa.me/?text={st}"), ("linkedin", "LinkedIn", f"https://www.linkedin.com/sharing/share-offsite/?url={su}"),
          ("x", "X", f"https://x.com/intent/post?text={sx}&url={su}"), ("facebook", "Facebook", f"https://www.facebook.com/sharer/sharer.php?u={su}"),
          ("telegram", "Telegram", f"https://t.me/share/url?url={su}&text={sx}")]
    share_btns = ('<div class="rb-share">' + "".join(f'<a class="btn btn-ghost" href="{h}" target="_blank" rel="noopener" data-share="{k}">{n}</a>' for k, n, h in sb)
                  + f'<button class="btn btn-ghost" type="button" data-copy="{share_u}" data-done="{t["copied"]}" data-share="copy_link">{t["copy"]}</button></div>')
    hrefs = {"give": (give, ext), "project": (f'mailto:info@moregrowth.co?subject={html.escape(t["proj_subj"])}', ""),
             "sponsor": (f'mailto:info@moregrowth.co?subject={html.escape(t["spon_subj"])}', "")}
    def way(k, w):
        ic, h, d, who, btn, kind = w
        dc = f' data-consult="{kind}"' if kind in ("project", "sponsor") else ""
        dc = dc.replace('"project"', '"proposal"')
        act = share_btns if kind == "share" else f'<a class="btn {"btn-primary" if kind == "give" else "btn-ghost"}" href="{"#support" if kind == "give" else hrefs[kind][0]}"{"" if kind == "give" else hrefs[kind][1]}{dc} data-loc="ways_{kind}">{btn} {ARROW}</a>'
        return f'<article class="rb-card rb-way" data-reveal style="--d:{k*.08}s"><svg class="rb-way-ic" viewBox="0 0 24 24" aria-hidden="true">{WAYS_ICONS[ic]}</svg><h3>{h}</h3><p>{d}</p><span class="rb-who">{who}</span>{act}</article>'
    ways = "".join(way(k, w) for k, w in enumerate(t["ways"]))
    L = "ar" if lang == "ar" else "en"
    left = max(GOAL - RAISED, 0)
    kofi = f'href="{give}"{ext}'
    progress = (f'<div class="rb-prog" data-prog data-lang="{lang}">'
                f'<div class="rb-prog-top"><div><span>{t["p_raised"]}</span><b data-p="raised">{money(RAISED, lang)}</b></div>'
                f'<div><span>{t["p_goal"]}</span><b>{money(GOAL, lang)}</b></div></div>'
                f'<div class="rb-meter-bar" role="progressbar" aria-valuemin="0" aria-valuemax="{GOAL}" aria-valuenow="{RAISED}" aria-label="{t["p_raised"]}"><i data-p="bar" style="--w:{min(RAISED*100/GOAL,100):.3f}%"></i></div>'
                f'<ul class="rb-prog-stats"><li><b data-p="pct">{pct_txt(RAISED, GOAL)}</b><span>{t["p_pct"]}</span></li>'
                f'<li><b data-p="left">{money(left, lang)}</b><span>{t["p_left"]}</span></li>'
                f'<li><b data-p="sup">{SUPPORTERS}</b><span>{t["p_sup"]}</span></li></ul>'
                f'<p class="rb-prog-upd">{t["p_upd"]} <time data-p="upd" datetime="{DATA["updated"]}">{fmt_date(DATA["updated"], lang)}</time>. {t["p_manual"]}</p></div>')
    road = "".join(f'<li data-reveal style="--d:{k*.08}s"><span class="rb-road-n">{k+1}</span><div><h3>{mo_h(h)}</h3><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div></li>' for k, (h, items) in enumerate(t["road"]))
    road += f'<li class="rb-road-goal" data-reveal><span class="rb-road-n"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 21V4m0 0h11l-2 4 2 4H5"/></svg></span><div><h3>{t["road_goal_h"]}</h3><p>{t["road_goal"]}</p></div></li>'
    costs = {c["key"]: c for c in DATA["monthly_costs"]}
    total_m = sum(c["amount"] for c in DATA["monthly_costs"])
    tgt = DATA["revenue_target"]
    lv = ""
    for k, (h, d, keys) in enumerate(t["sus_levels"]):
        amt = sum(costs[x]["amount"] for x in keys)
        lv += f'<article class="rb-card rb-lvl" data-reveal style="--d:{k*.08}s"><span class="rb-tag">{k+1}</span><h3>{h}</h3><b class="rb-lvl-v">{money(amt, lang)} <small>{t["sus_month"]}</small></b><div class="rb-lvl-bar"><i style="--w:{amt*100/tgt:.1f}%"></i></div><p>{d}</p></article>'
    cost_rows = "".join(f'<li><span>{c[L]}</span><b>{money(c["amount"], lang)}</b></li>' for c in DATA["monthly_costs"])
    sustain = (f'<div class="rb-lvls">{lv}</div>'
               f'<div class="rb-sus-grid"><div class="rb-card rb-costs" data-reveal><h3>{t["sus_costs_h"]}</h3><ul>{cost_rows}</ul><p class="rb-total"><span>{t["sus_total"]}</span><b>{money(total_m, lang)}</b></p></div>'
               f'<div class="rb-card rb-target" data-reveal><span class="rb-tag">{t["sus_target_h"]}</span><b class="rb-target-v">{money(tgt, lang)} <small>{t["sus_month"]}</small></b><div class="rb-lvl-bar"><i style="--w:100%"></i></div><p>{t["sus_target_p"]}</p></div></div>'
               f'<p class="rb-fine">{t["sus_note"]}</p>')
    ms = ""
    for k, m in enumerate(DATA["milestones"]):
        amt = GOAL * m["pct"] / 100
        amt = int(amt) if amt == int(amt) else round(amt, 2)
        ms += f'<li class="rb-ms" data-ms="{m["pct"]}" data-reveal style="--d:{k*.08}s"><span class="rb-ms-dot">{m["pct"]}%</span><b>{money(amt, lang)}</b><p>{m[L]}</p></li>'
    milestones = (f'<div class="rb-ms-track"><div class="rb-meter-bar"><i data-p="bar" style="--w:{min(RAISED*100/GOAL,100):.3f}%"></i></div></div>'
                  f'<ol class="rb-ms-list">{ms}</ol><p class="rb-fine">{t["ms_note"]}</p>')
    def tier(x):
        amt = x["amount"]; lab = money(amt, lang)
        chk = " checked" if amt == DATA["default_amount"] else ""
        return (f'<label class="rb-amt"><input type="radio" name="amt" value="{amt}" data-impact="{html.escape(x[L])}"{chk}>'
                f'<span><b>{lab}</b><small>{x[L]}</small></span></label>')
    ind = "".join(tier(x) for x in DATA["tiers"] if x["group"] == "individual")
    spn = "".join(tier(x) for x in DATA["tiers"] if x["group"] == "sponsor")
    d0 = next(x for x in DATA["tiers"] if x["amount"] == DATA["default_amount"])
    picker = (f'<form class="rb-pick" data-pick data-lang="{lang}" onsubmit="return false">'
              f'<fieldset><legend>{t["g_ind"]}</legend><div class="rb-amts">{ind}</div></fieldset>'
              f'<fieldset><legend>{t["g_spon"]}</legend><div class="rb-amts rb-amts-3">{spn}'
              f'<label class="rb-amt rb-amt-custom"><input type="radio" name="amt" value="custom" data-impact="{html.escape(t["impact_custom"])}"><span><b>{t["custom"]}</b>'
              f'<span class="rb-cur"><input type="number" inputmode="decimal" min="1" step="1" name="custom" placeholder="{t["custom_ph"]}" aria-label="{t["custom"]}"></span></span></label></div></fieldset>'
              f'<div class="rb-pick-out"><p class="rb-impact-line" aria-live="polite"><span>{t["impact_lbl"]}</span> <b data-impact-out>{d0[L]}</b></p>'
              f'<a class="btn btn-primary rb-pick-go" {kofi} data-loc="amount_picker" data-rb-cta>{t["give_cta"]} {ARROW}</a>'
              f'<p class="rb-out-note">{t["kofi_hint"]}<br>{t["outbound"]}</p></div>'
              f'<p class="rb-fine">{t["tiers_note"]}</p></form>')
    def upd(u):
        img = f'<img src="{a}/rebuild/updates/{u["image"]}" alt="" loading="lazy">' if u.get("image") else ""
        lk = f' <a href="{u["link"]}" target="_blank" rel="noopener">{t["upd_more"]} ↗</a>' if u.get("link") else ""
        return f'<li data-reveal><time datetime="{u["date"]}">{fmt_date(u["date"], lang)}</time><h3>{u[L + "_title"]}</h3><p>{u[L]}{lk}</p>{img}</li>'
    updates = "".join(upd(u) for u in sorted(DATA["updates"], key=lambda u: u["date"], reverse=True))
    trust_items = "".join(f'<li><h3>{h}</h3><p>{d}</p></li>' for h, d in t["trust_items"])
    report = "".join(f"<li>{x}</li>" for x in t["report"])
    faq = "".join(f"<details class=\"rb-faq\"><summary>{q}</summary><p>{ans}</p></details>" for q, ans in t["faq"] + t["faq_more"])
    return f'''<main id="main" class="rb">
<section class="rb-hero">
  <div class="wrap rb-hero-grid">
    <div>
      <p class="kicker">{t["kicker"]}</p>
      <h1>{t["h1"]}</h1>
      <p class="rb-hsub">{t["sub"]}</p>
      <p class="rb-lead">{t["lead"]}</p>
      <div class="rb-hstats">{hstats}</div>
      {progress}
      <div class="rb-ctas"><a class="btn btn-primary" href="#support" data-loc="hero" data-rb-cta>{t["cta"]} {ARROW}</a><a class="btn btn-ghost" href="#story">{t["cta2"]}</a></div>
      <p class="rb-every">{t["every"]}</p>
      {lock}
    </div>
    {hero_slider(t, a)}
  </div>
</section>

<section class="wrap rb-mani" data-reveal>
  <blockquote><p>{t["mani"]}</p></blockquote>
  <p class="rb-mani-sub">{t["mani_sub"]}</p>
  <p class="rb-mani-tag" dir="ltr">MoreGrowth | Rebuild to Empower</p>
</section>

<section class="wrap rb-sec" id="story">
  <p class="kicker">{t["story_k"]}</p><h2>{t["story_h"]}</h2>
  <div class="rb-story">{ch}</div>
</section>




<section class="wrap rb-sec">
  <p class="kicker">{t["impact_k"]}</p><h2>{t["impact_h"]}</h2><p class="rb-sub">{t["impact_p"]}</p>
  <div class="rb-impacts">{impact}</div>
</section>

<section class="wrap rb-sec">
  <p class="kicker">{t["plan_k"]}</p><h2>{t["plan_h"]}</h2>
  <div class="rb-plan">{plan}</div>
  <div class="rb-legal" data-reveal><h3>{t["legal_h"]}</h3><div class="rb-legal-grid">{legal}</div></div>
</section>

<section class="wrap rb-sec" id="roadmap">
  <p class="kicker">{t["road_k"]}</p><h2>{t["road_h"]}</h2><p class="rb-sub">{t["road_p"]}</p>
  <ol class="rb-road">{road}</ol>
  <p class="rb-fine">{t["road_note"]}</p>
  <blockquote class="rb-close" data-reveal><p>{t["road_close"]}</p></blockquote>
</section>

<section class="wrap rb-sec" id="sustain">
  <p class="kicker">{t["sus_k"]}</p><h2>{t["sus_h"]}</h2><p class="rb-sub">{t["sus_p"]}</p>
  {sustain}
</section>

<section class="wrap rb-sec" id="budget">
  <p class="kicker">{t["budget_k"]}</p><h2>{t["budget_h"]}</h2><p class="rb-sub">{t["budget_p"]}</p>
  <div class="rb-budget" data-reveal><ul>{rows}</ul><p class="rb-total"><span>{t["total"]}</span><b>{money(GOAL, lang)}</b></p></div>
  <article class="rb-card rb-mk" data-reveal><h3>{t["mk_h"]}</h3><p>{t["mk_p"]}</p><h4>{t["mk_how_h"]}</h4><ul>{"".join(f"<li>{x}</li>" for x in t["mk_how"])}</ul><h4>{t["mk_goal_h"]}</h4><p>{t["mk_goal"]}</p></article>
</section>

<section class="wrap rb-sec" id="milestones">
  <p class="kicker">{t["ms_k"]}</p><h2>{t["ms_h"]}</h2><p class="rb-sub">{t["ms_p"]}</p>
  {milestones}
</section>

<section class="wrap rb-sec" id="ways">
  <p class="kicker">{t["ways_k"]}</p><h2>{t["ways_h"]}</h2><p class="rb-sub">{t["ways_p"]}</p>
  <div class="rb-ways">{ways}</div>
  <p class="rb-ways-note">{t["ways_note"]}</p>
</section>

<section class="wrap rb-sec" id="support">
  <p class="kicker">{t["sup_k"]}</p><h2>{t["sup_h"]}</h2><p class="rb-sub">{t["sup_p"]}</p>
  {picker}
  <div class="rb-give">
    <div class="rb-card"><h3>{t["methods_h"]}</h3><p>{t["methods_p"]}</p><a class="btn btn-primary" href="{give}"{ext} data-loc="give_card" data-rb-cta>{give_btn} {ARROW}</a><p class="rb-out-note">{t["outbound"]}</p></div>
    <div class="rb-card"><h3>{t["biz_h"]}</h3><p>{t["biz_p"]}</p><div class="rb-contact"><a class="btn btn-ghost" href="{mail}">info@moregrowth.co</a><p>{t["wa_note"]}</p><a class="btn btn-ghost" href="https://wa.me/972597240805" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.4-.2Z"/></svg><span dir="ltr">+972 59-724-0805</span></a></div></div>
  </div>
</section>

<section class="wrap rb-sec" id="updates">
  <p class="kicker">{t["upd_k"]}</p><h2>{t["upd_h"]}</h2><p class="rb-sub">{t["upd_p"]}</p>
  <ol class="rb-updates">{updates}</ol>
</section>

<section class="wrap rb-sec" id="trust">
  <p class="kicker">{t["trust_k"]}</p><h2>{t["trust_h"]}</h2><p class="rb-sub">{t["trust_p"]}</p>
  <ul class="rb-trust-grid">{trust_items}</ul>
  <div class="rb-trust"><h3>{t["report_h"]}</h3><ul>{report}</ul><ul>{trust}</ul><a class="rb-partner" href="https://www.google.com/partners/agency?id=5882315022" target="_blank" rel="noopener">{t["partner_link"]} ↗</a></div>
  <h3 class="rb-faq-h">{t["faq_h"]}</h3>{faq}
  <div class="rb-sign"><p>{t["sign_p"]}</p><b>{t["sign"]}</b></div>
</section>
<div class="rb-sticky" data-sticky hidden><a class="btn btn-primary" href="#support" data-loc="sticky_mobile" data-rb-cta>{t["sticky"]} {ARROW}</a></div>
<script src="{a}/rebuild.js?v={VER_JS}" defer></script>
</main>'''


def build(lang):
    t = T[lang]
    src = (ROOT / t["tpl"]).read_text(encoding="utf-8")
    head_hdr, rest = src.split('<main id="main"', 1)
    footer = rest.split("</main>", 1)[1]
    s = head_hdr
    s = re.sub(r"<title>.*?</title>", f"<title>{t['title']}</title>", s)
    s = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m.group(1) + t["desc"], s)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + t["og_title"], s)
    s = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + t["og_desc"], s)
    s = s.replace('<meta name="twitter:card"', f'<meta name="twitter:title" content="{t["og_title"]}">\n<meta name="twitter:description" content="{t["og_desc"]}">\n<meta name="twitter:card"', 1)
    s = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="{t["url"]}">\n<meta name="robots" content="noindex">', s)
    s = re.sub(r'<link rel="alternate" hreflang="nl"[^>]*>\n', "", s)
    s = re.sub(r'(hreflang="(?:ar|x-default)" href=")[^"]*', lambda m: m.group(1) + "https://moregrowth.co/rebuild/", s)
    s = re.sub(r'(hreflang="en" href=")[^"]*', lambda m: m.group(1) + "https://moregrowth.co/en/rebuild/", s)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + t["url"], s)
    s = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + f"https://moregrowth.co/assets/rebuild/og-{lang}.jpg", s)
    s = s.replace('<script type="application/ld+json">', '<link rel="stylesheet" href="%s/rebuild.css?v=%s">\n<script type="application/ld+json">' % (t["assets"], VER_CSS), 1)
    # language menu: AR + EN only
    s = re.sub(r'href="/privacy/"', 'href="/rebuild/"', s)
    s = re.sub(r'href="/en/privacy/"', 'href="/en/rebuild/"', s)
    s = re.sub(r'<li><a href="/nl/privacy/"[^<]*<span>[^<]*</span><b>NL</b></a></li>', "", s)
    out = s + body(lang, t) + footer
    p = ROOT / t["out"]
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(out, encoding="utf-8")
    print("wrote", p.relative_to(ROOT))


if __name__ == "__main__":
    for l in T:
        build(l)
