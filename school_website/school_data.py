"""Bilingual static school content for templates."""

LOCALIZED = {
    "en": {
        "school": {
            "name": "School Hub",
            "tagline": "Nurturing minds, building character, inspiring excellence.",
            "logo_icon": "SH",
            "phone": "+20 2 2415 7890",
            "email": "info@schoolhub.edu.eg",
            "address_line1": "15 El-Tahrir Street, Nasr City",
            "address_line2": "Cairo 11765, Egypt",
        },
        "features": [
            {
                "title": "Qualified Faculty",
                "text": "Experienced teachers who support every learner with care and high expectations.",
                "icon": "bi-mortarboard",
            },
            {
                "title": "Modern Classrooms",
                "text": "Safe, well-equipped spaces designed for collaboration and creativity.",
                "icon": "bi-building",
            },
            {
                "title": "Holistic Education",
                "text": "Academics, arts, sports, and values education for well-rounded growth.",
                "icon": "bi-heart",
            },
            {
                "title": "Parent Partnership",
                "text": "Open communication and involvement in your child's learning journey.",
                "icon": "bi-people",
            },
        ],
        "about": {
            "intro": (
                "School Hub is a welcoming community where students from diverse "
                "backgrounds learn with confidence, curiosity, and respect."
            ),
            "history": (
                "Founded in 1998 in Cairo, our school began with a small group of families in Nasr City "
                "who wanted personalized education in a safe environment. Today we serve hundreds of "
                "students across Greater Cairo while keeping individual attention and academic rigor."
            ),
            "mission": (
                "To provide a balanced, high-quality education that develops critical thinking, "
                "integrity, and lifelong learning."
            ),
            "vision": (
                "To be a leading private school recognized for academic excellence, character "
                "development, and inclusive community spirit."
            ),
            "goals": [
                "Maintain strong performance across core subjects.",
                "Foster creativity through arts, STEM, and project-based learning.",
                "Promote physical health and teamwork through sports programs.",
                "Prepare students for higher education and responsible citizenship.",
            ],
            "core_values": [
                ("Respect", "We honor each person and celebrate differences."),
                ("Responsibility", "We take ownership of our actions and our learning."),
                ("Excellence", "We strive to do our best in academics and character."),
                ("Integrity", "We are honest, fair, and trustworthy."),
            ],
        },
    },
    "ar": {
        "school": {
            "name": "سكول هاب",
            "tagline": "نرعى العقول، نبني الشخصية، ونلهم التميز.",
            "logo_icon": "شه",
            "phone": "+20 10 1234 5678",
            "email": "info@schoolhub.edu.eg",
            "address_line1": "١٥ شارع التحرير، مدينة نصر",
            "address_line2": "القاهرة ١١٧٦٥، جمهورية مصر العربية",
        },
        "features": [
            {
                "title": "كادر مؤهل",
                "text": "معلمون ذوو خبرة يدعمون كل متعلم برعاية وتوقعات عالية.",
                "icon": "bi-mortarboard",
            },
            {
                "title": "فصول حديثة",
                "text": "مساحات آمنة ومجهزة للتعاون والإبداع.",
                "icon": "bi-building",
            },
            {
                "title": "تعليم شامل",
                "text": "أكاديميات وفنون ورياضة وقيم لنمو متوازن.",
                "icon": "bi-heart",
            },
            {
                "title": "شراكة مع الأهل",
                "text": "تواصل مفتوح وإشراك في رحلة تعلم الطفل.",
                "icon": "bi-people",
            },
        ],
        "about": {
            "intro": (
                "سكول هاب مجتمع ترحيبي يتعلم فيه طلاب من خلفيات متنوعة "
                "بثقة وفضول واحترام."
            ),
            "history": (
                "تأسست مدرستنا عام 1998 في القاهرة على يد عائلات في مدينة نصر رغبت في تعليم شخصي "
                "في بيئة آمنة. اليوم نخدم مئات الطلاب في القاهرة الكبرى مع الحفاظ على الاهتمام الفردي والجدية الأكاديمية."
            ),
            "mission": (
                "تقديم تعليم متوازن وعالي الجودة ينمي التفكير النقدي والنزاهة والتعلم مدى الحياة."
            ),
            "vision": (
                "أن نكون مدرسة خاصة رائدة معروفة بالتميز الأكاديمي وبناء الشخصية وروح المجتمع الشامل."
            ),
            "goals": [
                "الحفاظ على أداء قوي في المواد الأساسية.",
                "تعزيز الإبداع عبر الفنون والعلوم والتعلم بالمشاريع.",
                "تعزيز الصحة البدنية والعمل الجماعي عبر الرياضة.",
                "إعداد الطلاب للتعليم العالي والمواطنة المسؤولة.",
            ],
            "core_values": [
                ("الاحترام", "نكرّم كل إنسان ونحتفي بالاختلاف."),
                ("المسؤولية", "نتحمل مسؤولية أفعالنا وتعلمنا."),
                ("التميز", "نسعى لأفضل ما لدينا في العلم والأخلاق."),
                ("النزاهة", "نحن صادقون وعادلون وجديرون بالثقة."),
            ],
        },
    },
}


def get_localized_content(lang: str) -> dict:
    from translations import DEFAULT_LANGUAGE

    return LOCALIZED.get(lang, LOCALIZED[DEFAULT_LANGUAGE])