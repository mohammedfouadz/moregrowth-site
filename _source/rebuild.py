"""Rebuild / support campaign page (AR + EN), unlisted and noindex.

Run from the repo root:  python3 _source/rebuild.py
Writes /rebuild/index.html and /en/rebuild/index.html, reusing the head,
header and footer of the privacy pages so the chrome stays identical.
Edit the TEXT dicts and BUDGET below, then re-run.
"""
import re, pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
GOAL = 24950
RAISED = 10         # update as money comes in (Ko-fi)
SUPPORTERS = 1
SHOW_BAR = False    # turn on once the campaign reaches ~20%
DONATE_URL = "https://ko-fi.com/moregrowth"   # Ko-fi page; empty = buttons fall back to email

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
    stats=[("15+", "موظفًا قبل الحرب، يعيلون عائلات كثيرة"), ("15", "عميلًا في السعودية وفلسطين والكويت والبحرين"), ("3", "مرات دُمّر فيها مكتبنا"), ("2020", "شريك معتمد من Google منذ")],
    story_k="قصتنا", story_h="من فريق يكبر إلى مكتب تحت الركام",
    ch=[
        ("ما بنيناه", "في غزة بنينا مورجروث للحلول الرقمية: فريق من أكثر من 15 موظفًا وموظفة، يعيل عملهم عائلات كثيرة. منذ 2020 ونحن شريك معتمد من Google، وخدمنا 15 عميلًا في السعودية وفلسطين والكويت والبحرين في التسويق الرقمي والإعلانات المدفوعة وكتابة المحتوى والاستشارات التسويقية."),
        ("ما حدث", "في الحرب دُمّر مكتبنا ثلاث مرات. في كل مرة كنا نجمع ما تبقى ونبدأ من جديد، حتى لم يبقَ ما نجمعه. توقفت العقود، وضاعت المشاريع، وتفرّق الفريق."),
        ("لماذا لم نتوقف", "الشركة ما زالت قائمة، ولدينا فريق يعمل اليوم في عُمان وفلسطين، لكن بلا مكتب. أعدنا بناء موقعنا وهويتنا، وعدنا للتواصل مع العملاء. ما ينقصنا هو الشيء الوحيد الذي لا يُبنى بالإصرار وحده: ثلاثة أشهر من التكاليف الجارية حتى تقف الشركة على قدميها من جديد."),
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
    stats=[("15+", "people on our team before the war, supporting many families"), ("15", "clients in Saudi Arabia, Palestine, Kuwait and Bahrain"), ("3", "times our office was destroyed"), ("2020", "Google Partner since")],
    story_k="Our story", story_h="From a growing team to an office under rubble",
    ch=[
        ("What we built", "In Gaza we built MoreGrowth Digital Solutions: a team of more than 15 people whose salaries supported many families. Since 2020 we have been a Google Partner, serving 15 clients in Saudi Arabia, Palestine, Kuwait and Bahrain with digital marketing, paid ads, content and marketing consulting."),
        ("What happened", "During the war our office was destroyed three times. Each time we gathered what was left and started again, until there was nothing left to gather. Contracts stopped, projects were lost, and the team was scattered."),
        ("Why we didn't stop", "The company is still standing, with team members working today in Oman and Palestine, but without an office. We have rebuilt our website and brand and are back in touch with clients. What we lack is the one thing determination alone can't build: three months of running costs until the business can carry itself again."),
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


WAYS_ICONS = {
    "heart": '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10Z"/>',
    "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
    "hands": '<path d="M7 11l3-3 3 2 4-4 4 4-7 7-3-2-2 2-5-5 3-1Z"/>',
    "share": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/>',
}

def ph(label, icon=ICON_IMG, cls=""):
    return f'<figure class="rb-ph {cls}"><div>{icon}<span>{label}</span></div></figure>'


def money(n, lang):
    return f"${n:,}" if lang == "en" else f"{n:,}$"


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
    tiers = "".join(f'<a class="rb-tier" href="{give}"{ext} data-reveal style="--d:{k*.08}s"><b>{v}</b><span>{d}</span></a>' for k, (v, d) in enumerate(t["tiers"]))
    trust = "".join(f"<li>{x}</li>" for x in t["trust"])
    impact = "".join(f'<article class="rb-card rb-impact" data-reveal style="--d:{k*.08}s"><b>{n}</b><span class="rb-tag">{tag}</span><p>{p}</p></article>' for k, (n, tag, p) in enumerate(t["impact"]))
    faq = "".join(f"<details class=\"rb-faq\"><summary>{q}</summary><p>{ans}</p></details>" for q, ans in t["faq"])
    if SHOW_BAR and RAISED:
        meter_txt = f'<b>{money(RAISED, lang)}</b> {t["raised"]} · {t["of"]} {money(GOAL, lang)}'
    elif SUPPORTERS:
        meter_txt = f'{t["count"]} <b>{SUPPORTERS}</b>'
    else:
        meter_txt = f'<b>{money(GOAL, lang)}</b> · {t["soon"]}'
    hstats = "".join(f'<div><b>{n}</b><span>{l}</span></div>' for n, l in t["hstats"])
    import urllib.parse as up
    share_u = t["url"]
    st = up.quote(t["share_txt"] + " " + share_u)
    share_btns = (f'<div class="rb-share"><a class="btn btn-ghost" href="https://www.linkedin.com/sharing/share-offsite/?url={up.quote(share_u)}" target="_blank" rel="noopener">LinkedIn</a>'
                  f'<a class="btn btn-ghost" href="https://wa.me/?text={st}" target="_blank" rel="noopener">WhatsApp</a>'
                  f'<a class="btn btn-ghost" href="https://x.com/intent/post?text={st}" target="_blank" rel="noopener">X</a>'
                  f'<button class="btn btn-ghost" type="button" data-copy="{share_u}" data-done="{t["copied"]}">{t["copy"]}</button></div>')
    hrefs = {"give": (give, ext), "project": (f'mailto:info@moregrowth.co?subject={html.escape(t["proj_subj"])}', ""),
             "sponsor": (f'mailto:info@moregrowth.co?subject={html.escape(t["spon_subj"])}', "")}
    def way(k, w):
        ic, h, d, who, btn, kind = w
        dc = f' data-consult="{kind}"' if kind in ("project", "sponsor") else ""
        dc = dc.replace('"project"', '"proposal"')
        act = share_btns if kind == "share" else f'<a class="btn {"btn-primary" if kind == "give" else "btn-ghost"}" href="{hrefs[kind][0]}"{hrefs[kind][1]}{dc}>{btn} {ARROW}</a>'
        return f'<article class="rb-card rb-way" data-reveal style="--d:{k*.08}s"><svg class="rb-way-ic" viewBox="0 0 24 24" aria-hidden="true">{WAYS_ICONS[ic]}</svg><h3>{h}</h3><p>{d}</p><span class="rb-who">{who}</span>{act}</article>'
    ways = "".join(way(k, w) for k, w in enumerate(t["ways"]))
    bar = f'<div class="rb-meter-bar" role="img" aria-label="{RAISED} / {GOAL}"><i style="--w:{max(pct,1)}%"></i></div>' if SHOW_BAR else ''
    return f'''<main id="main" class="rb">
<section class="rb-hero">
  <div class="wrap rb-hero-grid">
    <div>
      <p class="kicker">{t["kicker"]}</p>
      <h1>{t["h1"]}</h1>
      <p class="rb-hsub">{t["sub"]}</p>
      <p class="rb-lead">{t["lead"]}</p>
      <div class="rb-hstats">{hstats}</div>
      <div class="rb-meter">{bar}<p>{meter_txt}</p></div>
      <div class="rb-ctas"><a class="btn btn-primary" href="{give if DONATE_URL else '#support'}"{ext} data-rb-cta>{t["cta"]} {ARROW}</a><a class="btn btn-ghost" href="#story">{t["cta2"]}</a></div>
      <p class="rb-every">{t["every"]}</p>
      {lock}
    </div>
    <figure class="rb-hero-photo" data-reveal="zoom"><img src="{a}/rebuild/office-destroyed.jpg" alt="{t["photo_cap"]}" width="1170" height="1560"><figcaption>{t["photo_cap"]}</figcaption></figure>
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

<section class="wrap rb-sec" id="team">
  <p class="kicker">{t["team_k"]}</p><h2>{t["team_h"]}</h2><p class="rb-sub">{t["team_p"]}</p>
  <div class="rb-people">{team}</div>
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
</section>

<section class="wrap rb-sec" id="budget">
  <p class="kicker">{t["budget_k"]}</p><h2>{t["budget_h"]}</h2><p class="rb-sub">{t["budget_p"]}</p>
  <div class="rb-budget" data-reveal><ul>{rows}</ul><p class="rb-total"><span>{t["total"]}</span><b>{money(GOAL, lang)}</b></p></div>
  <article class="rb-card rb-mk" data-reveal><h3>{t["mk_h"]}</h3><p>{t["mk_p"]}</p><h4>{t["mk_how_h"]}</h4><ul>{"".join(f"<li>{x}</li>" for x in t["mk_how"])}</ul><h4>{t["mk_goal_h"]}</h4><p>{t["mk_goal"]}</p></article>
</section>

<section class="wrap rb-sec" id="ways">
  <p class="kicker">{t["ways_k"]}</p><h2>{t["ways_h"]}</h2><p class="rb-sub">{t["ways_p"]}</p>
  <div class="rb-ways">{ways}</div>
  <p class="rb-ways-note">{t["ways_note"]}</p>
</section>

<section class="wrap rb-sec" id="support">
  <p class="kicker">{t["sup_k"]}</p><h2>{t["sup_h"]}</h2>
  <div class="rb-tiers">{tiers}</div>
  <p class="rb-any">{t["any_amt"]}</p>
  <div class="rb-give">
    <div class="rb-card"><h3>{t["methods_h"]}</h3><p>{t["methods_p"]}</p><a class="btn btn-primary" href="{give}"{ext} data-rb-cta>{give_btn} {ARROW}</a></div>
    <div class="rb-card"><h3>{t["biz_h"]}</h3><p>{t["biz_p"]}</p><div class="rb-contact"><a class="btn btn-ghost" href="{mail}">info@moregrowth.co</a><p>{t["wa_note"]}</p><a class="btn btn-ghost" href="https://wa.me/970592200373" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.4-.2Z"/></svg><span dir="ltr">+970 59 220 0373</span></a></div></div>
  </div>
</section>

<section class="wrap rb-sec">
  <p class="kicker">{t["trust_k"]}</p><h2>{t["trust_h"]}</h2>
  <div class="rb-trust"><ul>{trust}</ul><a class="rb-partner" href="https://www.google.com/partners/agency?id=5882315022" target="_blank" rel="noopener">{t["partner_link"]} ↗</a></div>
  <h3 class="rb-faq-h">{t["faq_h"]}</h3>{faq}
  <div class="rb-sign"><p>{t["sign_p"]}</p><b>{t["sign"]}</b></div>
</section>
<script>document.querySelectorAll('[data-copy]').forEach(function(b){{b.addEventListener('click',function(){{var l=b.textContent;try{{navigator.clipboard.writeText(b.dataset.copy).then(function(){{b.textContent=b.dataset.done;setTimeout(function(){{b.textContent=l}},1800)}})}}catch(e){{}}}})}})</script>
</main>'''


def build(lang):
    t = T[lang]
    src = (ROOT / t["tpl"]).read_text(encoding="utf-8")
    head_hdr, rest = src.split('<main id="main"', 1)
    footer = rest.split("</main>", 1)[1]
    s = head_hdr
    s = re.sub(r"<title>.*?</title>", f"<title>{t['title']}</title>", s)
    s = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m.group(1) + t["desc"], s)
    s = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + t["title"], s)
    s = re.sub(r'<link rel="canonical"[^>]*>', f'<link rel="canonical" href="{t["url"]}">\n<meta name="robots" content="noindex">', s)
    s = re.sub(r'<link rel="alternate" hreflang="nl"[^>]*>\n', "", s)
    s = re.sub(r'(hreflang="(?:ar|x-default)" href=")[^"]*', lambda m: m.group(1) + "https://moregrowth.co/rebuild/", s)
    s = re.sub(r'(hreflang="en" href=")[^"]*', lambda m: m.group(1) + "https://moregrowth.co/en/rebuild/", s)
    s = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + t["url"], s)
    s = re.sub(r'(<meta property="og:image" content=")[^"]*', lambda m: m.group(1) + f"https://moregrowth.co/assets/rebuild/og-{lang}.jpg", s)
    s = s.replace('<script type="application/ld+json">', '<link rel="stylesheet" href="%s/rebuild.css">\n<script type="application/ld+json">' % t["assets"], 1)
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
