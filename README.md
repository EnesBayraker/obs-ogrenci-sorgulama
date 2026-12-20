# Öğrenci Sorgulama Prototipi (TDD — Grup 10)

Bu proje, Test Sürüşlü Geliştirme (TDD) yaklaşımıyla geliştirilen veritabanısız bir Django öğrenci numarası sorgulama prototipidir. Sabit dört kurgusal öğrenci kaydı (`student_data.py`) üzerinden tam eşleşme ile sorgulama yapar ve ek senaryo (**E1**) olarak numara çevresindeki baş/son boşlukları temizler.

- **Public GitHub Deposu:** https://github.com/EnesBayraker/student-lookup-tdd
- **Grup Üyeleri (Grup 10):** Enes Bayraker (`EnesBayraker`), Ömer Mete Aydın (`omermeteaydin`), Tarık Kocaçiftçi (`tarikthedev`), Muhammed Kasım Oğuz (`kasimoguzz`)

## Gereksinimler ve Kurulum

Önerilen Python sürümü **3.12**'dir (doğrulanan ortam: Python 3.12.14, Django 5.2.19, pytest 8.4.2, pytest-django 4.14.0, selenium 4.52.0, Google Chrome 159).

Proje ana dizininde sanal ortam oluşturup bağımlılıkları kurunuz:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1        # Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py check
```

## Uygulamayı Çalıştırma

```powershell
python manage.py runserver 127.0.0.1:8000
```

Tarayıcıda `http://127.0.0.1:8000/` adresini açarak öğrenci numarasıyla (`20260001`, `20260002`, `20260003`, `02026004`) sorgulama yapılabilir.

## Testleri Çalıştırma

Yalnızca birim ve Django görünüm testleri (21 test):

```powershell
python -m pytest -m "not browser" -v
```

Tüm testler — birim, görünüm ve Selenium tarayıcı testleri (26 test):

1. **Terminal 1 (sunucu açık kalmalıdır):**
   ```powershell
   python manage.py runserver 127.0.0.1:8000
   ```
2. **Terminal 2 (testlerin çalıştırılması):**
   ```powershell
   python -m pytest -v
   ```

*(Tarayıcı penceresini görerek izlemek için `HEADLESS=0` ortam değişkeni ayarlanabilir.)*

## Proje Yapısı

- `student_data.py`: Sabit dört kurgusal öğrenci kaydı (`STUDENTS`).
- `student_search.py`: `find_student(students, student_no)` tam eşleşme ve baş/son boşluk temizleme işlevi.
- `students/views.py` ve `students/templates/students/search.html`: `/` GET görünümü ve arayüz şablonu.
- `tests/test_student_search.py`: Birim testleri (12 test).
- `tests/test_views.py`: Django görünüm testleri (9 test).
- `tests/test_functional.py`: Selenium tarayıcı testleri (5 test).
- `rapor.pdf`: Senaryo sonuçları, RED–GREEN kanıtları, üye katkıları ve ekran görüntülerini içeren ödev raporu.
