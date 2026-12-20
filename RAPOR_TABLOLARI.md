# Rapor Tabloları

Grup numarası: 10  
Public GitHub deposu: https://github.com/EnesBayraker/obs-ogrenci-sorgulama  
Ortam: Python 3.12.14, Django 5.2.19, pytest 8.4.2, pytest-django 4.14.0, selenium 4.52.0, Google Chrome 159.0.8154.108  
Son test komutu: `python -m pytest -v` (ayrı terminalde `python manage.py runserver 127.0.0.1:8000` çalışırken)

Teslim edilen kod ve testler GitHub'daki `main` dalıyla aynıdır.

## 1. Senaryolar, testler ve son durum

| Senaryo | Beklenen sonuç | Test adı / araç | Sonuç |
|---|---|---|---|
| S1 | İlk açılışta Öğrenci Sorgulama başlığı, GET formu ve `Öğrenci numarası giriniz.` mesajı görünür; sonuç kartı yoktur. | `test_s1_page_heading`, `test_s1_initial_page_shows_form_and_guidance_without_result_card` / pytest-django; `test_s1_initial_page_shows_form_and_guidance_without_result_card` / Selenium | Geçti (3/3) |
| S2 | `20260001` için Ada Deniz ve numarası sonuç kartında gösterilir. | `test_s2_find_student_returns_ada_deniz_for_20260001` / pytest; `test_s2_search_20260001_shows_ada_deniz_result_card` / pytest-django; `test_s2_user_searches_20260001_and_sees_ada_deniz` / Selenium | Geçti (3/3) |
| S3 | `20260002` için Ege Kaya döner ve gösterilir; sonuç ilk kayda sabitlenmez. | `test_s3_find_student_returns_ege_kaya_not_first_record_for_20260002` / pytest; `test_s3_search_20260002_shows_ege_kaya_not_first_student` / pytest-django | Geçti (2/2) |
| S4 | `99999999` için `None`; `Öğrenci bulunamadı.` görünür, sonuç kartı yoktur. | `test_s4_find_student_returns_none_for_unknown_student_no` / pytest; `test_s4_search_99999999_shows_not_found_message_without_result_card` / pytest-django; `test_s4_user_searches_unknown_student_and_sees_not_found_message` / Selenium | Geçti (3/3) |
| S5 | `2026` tam numarayla eşleşmez (`None`); `02026004` başındaki sıfırı korur. | `test_s5_find_student_rejects_partial_match_2026`, `test_s5_find_student_preserves_leading_zero` / pytest | Geçti (2/2) |
| S6 | Boş sorgu için `None`; `Öğrenci numarası giriniz.` görünür, sonuç kartı yoktur. | `test_s6_find_student_returns_none_for_empty_string` / pytest; `test_s6_empty_search_shows_guidance_message_without_result_card` / pytest-django | Geçti (2/2) |
| S7 | Aynı tarayıcıda `20260001 -> 20260002 -> 99999999`; sonuç yenilenir, son adımda eski kart kalkar. | `test_s7_sequential_searches_replace_and_remove_result` / Selenium | Geçti (1/1) |
| S8 | Kaynak liste, kayıtlar ve sıra değişmez; tekrar sorgu aynı sonucu verir. | `test_s8_searches_preserve_source_records_and_order`, `test_s8_changing_result_does_not_change_source_record`, `test_s8_repeated_search_returns_equal_results` / pytest | Geçti (3/3) |
| E1 | Baş/son boşluklar temizlenir (`"  20260001  "` -> Ada Deniz); yalnız boşluk boş sorgu sayılır; iç boşluk eşleşmez. | `test_e1_find_student_trims_surrounding_spaces`, `test_e1_find_student_returns_none_for_only_spaces`, `test_e1_find_student_rejects_internal_space` / pytest; `test_e1_search_trims_surrounding_spaces`, `test_e1_search_only_spaces_shows_guidance_without_result_card`, `test_e1_search_internal_space_shows_not_found_without_result_card` / pytest-django; `test_e1_searches_with_surrounding_and_only_spaces` / Selenium | Geçti (7/7) |

## 2. İki RED-GREEN döngüsü

| Senaryo | RED commit bağlantısı ve başarısızlık nedeni | GREEN commit bağlantısı ve sonuç |
|---|---|---|
| S1 | https://github.com/EnesBayraker/obs-ogrenci-sorgulama/commit/732db6612c1c788c2e4fe2a2431b812b34171ede - Sayfada hala Başlangıç sayfası yazdığı, arama formu ve yönlendirme mesajı olmadığı için 3 S1 testi başarısız oldu. | https://github.com/EnesBayraker/obs-ogrenci-sorgulama/commit/4573e837d92903e08cfed0edaba4f76d4e47b759 - `views.py` ve `search.html` güncellenip başlık, form ve yönlendirme mesajı eklendi; 3/3 test geçti. |
| E1 | https://github.com/EnesBayraker/obs-ogrenci-sorgulama/commit/a2ae9bbe98c4d511c05fde58095f33cc2b240995 - Arama fonksiyonu ve görünüm baş/son boşlukları temizlemediği için `"  20260001  "` bulunamadı, `"   "` ise boş sorgu yerine bulunamadı mesajı verdi. | https://github.com/EnesBayraker/obs-ogrenci-sorgulama/commit/31555ea577092900bad3209b4b76026b4e8a018e - `student_search.py` ve `views.py` içinde `.strip()` eklendi; 26/26 testin tamamı geçti. |

## 3. Üyeler, GitHub hesapları ve katkılar

| Ad soyad | Öğrenci numarası | GitHub kullanıcı adı | Somut katkı | Commit bağlantısı |
|---|---|---|---|---|
| Enes Bayraker | 250229100 | `EnesBayraker` | Repo kurulumu, S1 web ve Selenium testleri (RED) ile ilk ekran geliştirmesi (GREEN), PR #4 incelemesi ve merge, son test kontrolü ve rapor hazırlığı. | https://github.com/EnesBayraker/obs-ogrenci-sorgulama/commit/732db6612c1c788c2e4fe2a2431b812b34171ede , https://github.com/EnesBayraker/obs-ogrenci-sorgulama/commit/4573e837d92903e08cfed0edaba4f76d4e47b759 |
| Ömer Mete Aydın | 230229063 | `omermeteaydin` | PR #1 (S1) inceleme ve merge, S2 (birim, web, tarayıcı) ve S3 (birim, web) testleri ve arama fonksiyonu ile sonuç kartı geliştirmesi. | https://github.com/EnesBayraker/obs-ogrenci-sorgulama/commit/9f7f045b7546d942aa740081c9cd296f5d26aee8 , https://github.com/EnesBayraker/obs-ogrenci-sorgulama/commit/c969b86c399ede1703ea6323650142bf630acdae |
| Tarık Kocaçiftçi | 230229043 | `tarikthedev` | PR #2 (S2-S3) inceleme ve merge, S4 (bulunamadı), S5 (kısmi eşleşme ve baştaki sıfır) ve S6 (boş sorgu) testleri ve view geliştirmesi. | https://github.com/EnesBayraker/obs-ogrenci-sorgulama/commit/f44fa184073ab76db33a4d574f14ba2693064c6b , https://github.com/EnesBayraker/obs-ogrenci-sorgulama/commit/83d03e0295d2b3b2ba29e8b631d123513dc3a33b |
| Muhammed Kasım Oğuz | 250229102 | `kasimoguzz` | PR #3 (S4-S6) inceleme ve merge, S7 (ardışık tarayıcı akışı), S8 (kaynak veri değişmezliği) ve E1 (baş/son boşluk temizleme) testleri ve geliştirmesi. | https://github.com/EnesBayraker/obs-ogrenci-sorgulama/commit/a2ae9bbe98c4d511c05fde58095f33cc2b240995 , https://github.com/EnesBayraker/obs-ogrenci-sorgulama/commit/31555ea577092900bad3209b4b76026b4e8a018e |
