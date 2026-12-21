#!/usr/bin/env python3
# السطر الأول بيختار Python 3 عند تشغيل الملف مباشرةً على لينكس.


# الدالة بتستقبل قاموس بيربط كل اسم بلون الشعر.
def find_the_redheads(family):
    # lambda بتفحص لون الشعر لكل اسم، وfilter بتختار اللي لونهم red.
    # The lambda checks the hair color for each name, and filter selects those whose hair color is red.
    redheads = filter(lambda name: family[name] == "red", family.keys())

    # حوّل نتيجة الفلترة لقائمة قبل ما ترجعها.
    return list(redheads)


# شغّل المثال لما يتم تشغيل الملف مباشرةً.
if __name__ == "__main__":
    # كل سطر بربط اسم أحد أفراد العائلة بلون شعره.
    dupont_family = {
        "florian": "red",
        "marie": "blond",
        "virginie": "brunette",
        "david": "red",
        "franck": "red",
    }

    # مرّر قاموس العائلة واطبع الأسماء اللي رجعتها الدالة.
    print(find_the_redheads(dupont_family))
