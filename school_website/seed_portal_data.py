"""Sample class schedules, exams, and evaluations for all stages."""

from datetime import date

# Rows shared pattern — expanded per stage in build_samples()


def build_portal_samples():
    schedules = []
    exams = []
    evaluations = []

    base_schedule = [
        ("Sunday", "الأحد", 1, "Mathematics", "الرياضيات", "08:00–08:45", "Room 101"),
        ("Sunday", "الأحد", 2, "Arabic", "اللغة العربية", "08:50–09:35", "Room 101"),
        ("Monday", "الإثنين", 1, "Science", "العلوم", "08:00–08:45", "Lab 1"),
        ("Monday", "الإثنين", 2, "English", "اللغة الإنجليزية", "08:50–09:35", "Room 102"),
        ("Tuesday", "الثلاثاء", 1, "Social Studies", "الدراسات الاجتماعية", "08:00–08:45", "Room 103"),
        ("Wednesday", "الأربعاء", 1, "Physical Education", "التربية البدنية", "09:00–09:45", "Sports Hall"),
    ]

    for stage in ("primary", "preparatory", "secondary"):
        for day_en, day_ar, period, sub_en, sub_ar, slot, room in base_schedule:
            schedules.append(
                {
                    "stage": stage,
                    "day_en": day_en,
                    "day_ar": day_ar,
                    "period_number": period,
                    "subject_en": sub_en,
                    "subject_ar": sub_ar,
                    "time_slot": slot,
                    "room": room,
                }
            )

        exams.extend(
            [
                {
                    "stage": stage,
                    "subject_en": "Mathematics",
                    "subject_ar": "الرياضيات",
                    "exam_date": date(2026, 3, 15),
                    "exam_time": "09:00",
                    "location_en": "Main Building — Hall A",
                    "location_ar": "المبنى الرئيسي — قاعة أ",
                },
                {
                    "stage": stage,
                    "subject_en": "Arabic",
                    "subject_ar": "اللغة العربية",
                    "exam_date": date(2026, 3, 17),
                    "exam_time": "09:00",
                    "location_en": "Main Building — Hall B",
                    "location_ar": "المبنى الرئيسي — قاعة ب",
                },
                {
                    "stage": stage,
                    "subject_en": "Science",
                    "subject_ar": "العلوم",
                    "exam_date": date(2026, 3, 20),
                    "exam_time": "10:30",
                    "location_en": "Science Labs",
                    "location_ar": "معامل العلوم",
                },
            ]
        )

        evaluations.extend(
            [
                {
                    "stage": stage,
                    "title_en": "First Term Quiz",
                    "title_ar": "اختبار قصير — الفصل الأول",
                    "eval_date": date(2026, 2, 10),
                    "weight": "15%",
                    "description_en": "Covers units 1–3 in core subjects.",
                    "description_ar": "يشمل الوحدات 1–3 في المواد الأساسية.",
                },
                {
                    "stage": stage,
                    "title_en": "Mid-Year Project",
                    "title_ar": "مشروع منتصف العام",
                    "eval_date": date(2026, 4, 5),
                    "weight": "25%",
                    "description_en": "Research project with class presentation.",
                    "description_ar": "مشروع بحثي مع عرض أمام الفصل.",
                },
                {
                    "stage": stage,
                    "title_en": "Continuous Assessment",
                    "title_ar": "تقييم مستمر",
                    "eval_date": date(2026, 5, 1),
                    "weight": "20%",
                    "description_en": "Participation, homework, and short assessments.",
                    "description_ar": "مشاركة، واجبات منزلية، وتقييمات قصيرة.",
                },
            ]
        )

    return schedules, exams, evaluations