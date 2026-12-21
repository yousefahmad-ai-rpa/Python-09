#!/usr/bin/env python3
# السطر الأول بيختار Python 3 عند تشغيل الملف مباشرةً على لينكس.


# الدالة بتستقبل قاموس بيربط اسم كل طالب بعلامته.
def average(scores):
    # القاموس الفاضي يعني عدد الطلاب صفر.
    if not scores:
        # ارفع خطأ واضح لأن المعدّل ما إله قيمة لما عدد الطلاب صفر.
        raise ValueError("Cannot calculate an average without scores.")

    # values() بتعطي العلامات، وsum() بتجمعها.
    # values() provides the scores, and sum() adds them up.
    total = sum(scores.values())

    # اقسم مجموع العلامات على عدد الطلاب ورجّع المعدّل.
    return total / len(scores)


# شغّل المثال لما يتم تشغيل الملف مباشرةً.
if __name__ == "__main__":
    # هاي أسماء وعلامات طلاب الصف 3B.
    class_3b = {
        "marine": 18,
        "jean": 15,
        "coline": 8,
        "luc": 9,
    }

    # هاي أسماء وعلامات طلاب الصف 3C.
    class_3c = {
        "quentin": 17,
        "julie": 15,
        "marc": 8,
        "stephanie": 13,
    }

    # احسب معدّل الصف 3B واطبعه بالتنسيق المطلوب.
    print(f"Average for class 3B: {average(class_3b)}.")

    # احسب معدّل الصف 3C واطبعه بالتنسيق المطلوب.
    print(f"Average for class 3C: {average(class_3c)}.")
