from django.shortcuts import render

from student_data import STUDENTS
from student_search import find_student


def search(request):
    """Arama formunu gösterir; numara verildiyse bulunan öğrenciyi kartta sunar."""
    context = {
        "message": "Öğrenci numarası giriniz.",
        "student": None,
    }

    if "student_no" in request.GET:
        student_no = request.GET["student_no"].strip()
        if student_no == "":
            context["message"] = "Öğrenci numarası giriniz."
            context["student"] = None
        else:
            student = find_student(STUDENTS, student_no)
            if student is not None:
                context["message"] = "Öğrenci bulundu."
                context["student"] = student
            else:
                context["message"] = "Öğrenci bulunamadı."
                context["student"] = None

    return render(request, "students/search.html", context)
