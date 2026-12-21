#!/usr/bin/env python3
# السطر الأول بيختار Python 3 عند تشغيل الملف مباشرةً على لينكس.


# الدالة بتستقبل قاموس، وكل قيمة فيه سجل فيه الاسم وسنة الميلاد.
def famous_births(persons):
    # values() بتعطي سجلات الأشخاص. حوّل السنة لعدد صحيح للترتيب الرقمي.
    sorted_people = sorted(persons.values(), key=lambda person: int(person["date_of_birth"]))

    # مرّ على الأشخاص من أقدم سنة ميلاد لأحدث سنة.
    for person in sorted_people:
        # اقرأ الاسم من سجل الشخص الحالي.
        name = person["name"]

        # اقرأ سنة الميلاد من نفس السجل.
        birth_year = person["date_of_birth"]

        # اطبع الاسم والسنة بالجملة المطلوبة.
        print(f"{name} is a great scientist born in {birth_year}.")


# شغّل المثال لما يتم تشغيل الملف مباشرةً.
if __name__ == "__main__":
    # كل مفتاح بيربط الشخص بسجل فيه الاسم وسنة الميلاد.
    women_scientists = {
        "ada": {"name": "Ada Lovelace", "date_of_birth": "1815"},
        "cecilia": {"name": "Cecila Payne", "date_of_birth": "1900"},
        "lise": {"name": "Lise Meitner", "date_of_birth": "1878"},
        "grace": {"name": "Grace Hopper", "date_of_birth": "1906"},
    }

    # استدعِ الدالة عشان ترتّب السجلات وتطبعها.
    famous_births(women_scientists)
