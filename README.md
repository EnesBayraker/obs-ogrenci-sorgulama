# Öğrenci Bilgi Sistemi - Öğrenci Sorgulama

Django, pytest ve Selenium kullanarak Test Sürüşlü Geliştirme (TDD) yaklaşımıyla hazırladığımız öğrenci numarası sorgulama uygulaması. Veritabanı kullanmadan `student_data.py` içindeki dört kurgusal öğrenci kaydı üzerinden numara ile tam eşleşme yaparak sonuç gösterir.

Grup 10: Enes Bayraker (`EnesBayraker`), Ömer Mete Aydın (`omermeteaydin`), Tarık Kocaçiftçi (`tarikthedev`), Muhammed Kasım Oğuz (`kasimoguzz`)

## Ekran Görüntüleri

| Başlangıç Ekranı | Başarılı Sorgu (`20260001`) | Bulunamayan Kayıt (`99999999`) |
|---|---|---|
| ![Başlangıç Ekranı](docs/baslangic.png) | ![Arama Sonucu](docs/arama-sonucu.png) | ![Bulunamadı](docs/bulunamadi.png) |

## Özellikler

- Öğrenci numarası ile tam eşleşme (`02026004` gibi başındaki sıfırları korur, kısmi eşleşme yapmaz).
- İlk açılış, boş sorgu ve bulunamayan numara durumlarında sonuç kartı DOM'da oluşturulmaz.
- Kaynak öğrenci listesi ve kayıt sırası sorgular sırasında değiştirilmez.
- **Ek senaryo (E1):** Numaranın başındaki ve sonundaki boşluklar temizlenir (`" 20260001 "` için Ada Deniz bulunur), yalnız boşluk girilmesi boş sorgu sayılır, numara içindeki boşluklar eşleşme sayılmaz.

## Kurulum

Önerilen Python sürümü 3.12'dir (Python 3.12.14, Django 5.2.19, pytest 8.4.2, pytest-django 4.14.0, selenium 4.52.0 ile doğrulandı).

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1        # Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py check
```

## Çalıştırma

```powershell
python manage.py runserver 127.0.0.1:8000
```

Sunucu açıldıktan sonra `http://127.0.0.1:8000/` adresinden `20260001`, `20260002`, `20260003` veya `02026004` numaralarıyla sorgulama yapılabilir.

## Testleri Çalıştırma

Tarayıcı açmadan birim ve Django görünüm testlerini çalıştırmak için (21 test):

```powershell
python -m pytest -m "not browser" -v
```

Selenium tarayıcı testleriyle birlikte tüm testleri çalıştırmak için (26 test):

1. İlk terminalde sunucuyu başlatın:
   ```powershell
   python manage.py runserver 127.0.0.1:8000
   ```
2. İkinci terminalde testleri çalıştırın:
   ```powershell
   python -m pytest -v
   ```

Tarayıcı penceresini izleyerek çalıştırmak için `HEADLESS=0` ayarlanabilir.

## Proje Dosyaları

- `student_data.py`: Sabit dört öğrenci kaydı (`STUDENTS`).
- `student_search.py`: `find_student(students, student_no)` arama fonksiyonu.
- `students/views.py` ve `students/templates/students/search.html`: Sorgulama görünümü ve HTML şablonu.
- `tests/test_student_search.py`: Birim testleri (12 test).
- `tests/test_views.py`: Django görünüm testleri (9 test).
- `tests/test_functional.py`: Selenium tarayıcı testleri (5 test).
- `rapor.pdf`: Ödev raporu.
