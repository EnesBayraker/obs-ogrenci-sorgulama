from django.shortcuts import render


def search(request):
    """Başlangıç ekranını arama formu ve yönlendirme mesajıyla gösterir."""
    context = {
        "message": "Öğrenci numarası giriniz.",
    }
    return render(request, "students/search.html", context)
