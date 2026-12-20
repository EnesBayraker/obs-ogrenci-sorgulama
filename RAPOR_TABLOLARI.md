# Rapor Tabloları

Grup numarası: 10  
Public GitHub deposu: https://github.com/EnesBayraker/student-lookup-tdd  
Ortam: Python 3.12.14, Django 5.2.19, pytest 8.4.2, pytest-django 4.14.0, selenium 4.52.0, Google Chrome 159.0.8154.108  
Son test komutu: `python -m pytest -v` (ayrı terminalde `python manage.py runserver 127.0.0.1:8000` çalışırken)

Teslim edilen kod ve testler, GitHub'daki `main` sürümüyle birebir aynıdır.

## 1. Senaryolar, testler ve son durum

| Senaryo | Beklenen sonuç | Test adı / araç | Sonuç |
|---|---|---|---|
| S1 | İlk açılışta `Öğrenci Sorgulama` başlığı, GET arama formu ve `Öğrenci numarası giriniz.` mesajı görünür; sonuç kartı DOM'da yoktur. | `test_s1_page_heading`, `test_s1_initial_page_shows_form_and_guidance_without_result_card` / pytest-django; `test_s1_initial_page_shows_form_and_guidance_without_result_card` / Selenium | PASSED (3/3 geçti) |
| S2 | `20260001` için Ada Deniz kaydı döner; `Öğrenci bulundu.` mesajı, numara ve ad sonuç kartında gösterilir. | `test_s2_find_student_returns_ada_deniz_for_20260001` / pytest; `test_s2_search_20260001_shows_ada_deniz_result_card` / pytest-django; `test_s2_user_searches_20260001_and_sees_ada_deniz` / Selenium | PASSED (3/3 geçti) |
| S3 | `20260002` için Ege Kaya döner ve gösterilir; sonuç ilk kayda sabitlenmez. | `test_s3_find_student_returns_ege_kaya_not_first_record_for_20260002` / pytest; `test_s3_search_20260002_shows_ege_kaya_not_first_student` / pytest-django | PASSED (2/2 geçti) |
| S4 | `99999999` için `None`; `Öğrenci bulunamadı.` mesajı görünür, sonuç kartı DOM'da yoktur. | `test_s4_find_student_returns_none_for_unknown_student_no` / pytest; `test_s4_search_99999999_shows_not_found_message_without_result_card` / pytest-django; `test_s4_user_searches_unknown_student_and_sees_not_found_message` / Selenium | PASSED (3/3 geçti) |
| S5 | `2026` tam numarayla eşleşmez (`None`); başındaki sıfır (`02026004`) korunur. | `test_s5_find_student_rejects_partial_match_2026`, `test_s5_find_student_preserves_leading_zero` / pytest | PASSED (2/2 geçti) |
| S6 | Boş sorgu için `None`; `Öğrenci numarası giriniz.` mesajı görünür, sonuç kartı DOM'da yoktur. | `test_s6_find_student_returns_none_for_empty_string` / pytest; `test_s6_empty_search_shows_guidance_message_without_result_card` / pytest-django | PASSED (2/2 geçti) |
| S7 | Aynı tarayıcı akışında `20260001 → 20260002 → 99999999`; sonuç kartı yenilenir, son adımda eski kart DOM'dan kaldırılır. | `test_s7_sequential_searches_replace_and_remove_result` / Selenium | PASSED (1/1 geçti) |
| S8 | Kaynak liste, kayıtlar ve sıra korunur; dönen sözlük değişse bile kaynak etkilenmez; tekrar sorgu aynı sonucu verir. | `test_s8_searches_preserve_source_records_and_order`, `test_s8_changing_result_does_not_change_source_record`, `test_s8_repeated_search_returns_equal_results` / pytest | PASSED (3/3 geçti) |
| E1 | Numara başındaki ve sonundaki boşluklar temizlenir (`"  20260001  "` → Ada Deniz); yalnız boşluk (`"   "`) boş sorgu sayılır; numara içi boşluk (`"2026 0001"`) eşleşmez. | `test_e1_find_student_trims_surrounding_spaces`, `test_e1_find_student_returns_none_for_only_spaces`, `test_e1_find_student_rejects_internal_space` / pytest; `test_e1_search_trims_surrounding_spaces`, `test_e1_search_only_spaces_shows_guidance_without_result_card`, `test_e1_search_internal_space_shows_not_found_without_result_card` / pytest-django; `test_e1_searches_with_surrounding_and_only_spaces` / Selenium | PASSED (7/7 geçti) |

## 2. İki RED–GREEN döngüsü

| Senaryo | RED commit bağlantısı ve başarısızlık nedeni | GREEN commit bağlantısı ve sonuç |
|---|---|---|
| S1 | https://github.com/EnesBayraker/student-lookup-tdd/commit/732db6612c1c788c2e4fe2a2431b812b34171ede — Sayfa hâlâ `Başlangıç sayfası` gösterdiği ve GET arama formu, `#student-no`, `#search-button`, `#search-message` öğeleri bulunmadığı için 3 S1 testi (2 web, 1 Selenium) `AssertionError` ile başarısız oldu. | https://github.com/EnesBayraker/student-lookup-tdd/commit/4573e837d92903e08cfed0edaba4f76d4e47b759 — `students/views.py` ve `search.html` dosyalarına başlık, GET formu ve yönlendirme mesajı eklendi (sonuç kartı DOM'da oluşturulmadı); 3/3 S1 testi geçti. |
| E1 | https://github.com/EnesBayraker/student-lookup-tdd/commit/a2ae9bbe98c4d511c05fde58095f33cc2b240995 — `find_student` ve `search` görünümü baş/son boşlukları temizlemediği için `"  20260001  "` sorgusu `None`/`Öğrenci bulunamadı.` döndü, `"   "` sorgusu boş sorgu yerine `Öğrenci bulunamadı.` gösterdi (3 non-browser + 1 Selenium E1 testi RED verdi). | https://github.com/EnesBayraker/student-lookup-tdd/commit/31555ea577092900bad3209b4b76026b4e8a018e — `student_search.py` ve `students/views.py` içinde `.strip()` normalizasyonu uygulandı; tüm 26/26 birim, web ve Selenium testi geçti. |

## 3. Üyeler, GitHub hesapları ve katkılar

| Ad soyad | Öğrenci numarası | GitHub kullanıcı adı | Somut katkı | Commit bağlantısı |
|---|---|---|---|---|
| Enes Bayraker | 250229100 | `EnesBayraker` | Ortak GitHub deposu kurulumu (`Initial project`), S1 web ve Selenium testleri (RED) ile başlangıç ekranı görünüm/şablon geliştirmesi (GREEN), PR #4 kod incelemesi ve `main` birleştirmesi, son test doğrulaması, rapor ve teslim paketi. | https://github.com/EnesBayraker/student-lookup-tdd/commit/732db6612c1c788c2e4fe2a2431b812b34171ede , https://github.com/EnesBayraker/student-lookup-tdd/commit/4573e837d92903e08cfed0edaba4f76d4e47b759 |
| Ömer Mete Aydın | 230229063 | `omermeteaydin` | PR #1 (S1) kod incelemesi ve merge işlemi; S2 (birim, web, tarayıcı) ve S3 (birim, web) RED–GREEN TDD adımları; `find_student` arama işlevi, sonuç kartı arayüzü ve ilk açılıştan başarılı sorguya Selenium akışı. | https://github.com/EnesBayraker/student-lookup-tdd/commit/9f7f045b7546d942aa740081c9cd296f5d26aee8 , https://github.com/EnesBayraker/student-lookup-tdd/commit/c969b86c399ede1703ea6323650142bf630acdae |
| Tarık Kocaçiftçi | 230229043 | `tarikthedev` | PR #2 (S2–S3) kod incelemesi ve merge işlemi; S4 (bulunamadı — birim, web, tarayıcı RED–GREEN), S5 (kısmi eşleşme reddi ve baştaki sıfır korunumu birim testleri) ve S6 (boş sorgu — birim, web RED–GREEN) geliştirme ve testleri. | https://github.com/EnesBayraker/student-lookup-tdd/commit/f44fa184073ab76db33a4d574f14ba2693064c6b , https://github.com/EnesBayraker/student-lookup-tdd/commit/83d03e0295d2b3b2ba29e8b631d123513dc3a33b |
| Muhammed Kasım Oğuz | 250229102 | `kasimoguzz` | PR #3 (S4–S6) kod incelemesi ve merge işlemi; S7 (aynı tarayıcı akışında ardışık sorgular Selenium testi), S8 (kaynak veri/sıra değişmezliği ve tekrarlanabilirlik birim testleri) ile E1 ek senaryosu (baş/son boşluk temizleme — birim, web, tarayıcı RED–GREEN). | https://github.com/EnesBayraker/student-lookup-tdd/commit/a2ae9bbe98c4d511c05fde58095f33cc2b240995 , https://github.com/EnesBayraker/student-lookup-tdd/commit/31555ea577092900bad3209b4b76026b4e8a018e |
