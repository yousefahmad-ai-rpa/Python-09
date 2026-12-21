#!/usr/bin/env python3
# السطر الأول بيختار Python 3 عند تشغيل الملف مباشرةً على لينكس.


# الدالة بتستقبل قاموس مفاتيحه الأسماء الأولى وقيمه أسماء العائلات.
def array_of_names(persons):
    # جهّز قائمة فاضية للأسماء الكاملة.
    full_names = []

    # items() بتعطيك كل اسم أول واسم العائلة المرتبط فيه.
    for first_name, last_name in persons.items():
        # capitalize() بتكبّر أول حرف بكل اسم، وبين الاسمين مسافة.
        full_name = f"{first_name.capitalize()} {last_name.capitalize()}"

        # ضيف الاسم الكامل بآخر القائمة.
        full_names.append(full_name)

    # رجّع القائمة عشان اللي استدعى الدالة يقدر يستخدمها.
    return full_names


# شغّل المثال لما يتم تشغيل الملف مباشرةً.
if __name__ == "__main__":
    # كل سطر بربط الاسم الأول باسم العائلة.
    persons = {
        "jean": "valjean",
        "grace": "hopper",
        "xavier": "niel",
        "fifi": "brindacier",
    }

    # مرّر القاموس للدالة واطبع القائمة اللي رجّعتها.
    print(array_of_names(persons))
