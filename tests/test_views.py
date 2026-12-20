"""S1 ve sonraki senaryolar için Django görünüm (web) testleri."""
from html.parser import HTMLParser


class _SimpleHTMLInspector(HTMLParser):
    """Yanıt HTML'indeki öğeleri ve metinlerini ek paket olmadan inceler."""

    _VOID_TAGS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source"}

    def __init__(self):
        super().__init__()
        self.forms = []
        self.elements_by_id = {}
        self._stack = []

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        node = {"tag": tag, "attrs": attr_dict, "text": []}
        if tag == "form":
            self.forms.append(node)
        element_id = attr_dict.get("id")
        if element_id is not None:
            self.elements_by_id[element_id] = node
        if tag not in self._VOID_TAGS:
            self._stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in self._VOID_TAGS and self._stack:
            self._stack.pop()

    def handle_endtag(self, tag):
        for index in range(len(self._stack) - 1, -1, -1):
            if self._stack[index]["tag"] == tag:
                del self._stack[index:]
                break

    def handle_data(self, data):
        for node in self._stack:
            node["text"].append(data)

    def text_of(self, element_id):
        node = self.elements_by_id.get(element_id)
        if node is None:
            return None
        return "".join(node["text"]).strip()


def _parse_html(response):
    inspector = _SimpleHTMLInspector()
    inspector.feed(response.content.decode("utf-8"))
    return inspector


def test_s1_page_heading(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Öğrenci Sorgulama" in response.content.decode("utf-8")


def test_s1_initial_page_shows_form_and_guidance_without_result_card(client):
    response = client.get("/")

    assert response.status_code == 200
    doc = _parse_html(response)

    assert any(
        (form["attrs"].get("method") or "get").lower() == "get"
        for form in doc.forms
    )

    student_input = doc.elements_by_id.get("student-no")
    assert student_input is not None
    assert student_input["tag"] == "input"
    assert student_input["attrs"].get("name") == "student_no"
    assert student_input["attrs"].get("type") == "text"
    assert "required" not in student_input["attrs"]

    assert "search-button" in doc.elements_by_id
    assert doc.text_of("search-message") == "Öğrenci numarası giriniz."
    assert "student-result" not in doc.elements_by_id


def test_s2_search_20260001_shows_ada_deniz_result_card(client):
    response = client.get("/", {"student_no": "20260001"})

    assert response.status_code == 200
    doc = _parse_html(response)

    assert doc.text_of("search-message") == "Öğrenci bulundu."
    assert "student-result" in doc.elements_by_id
    assert doc.text_of("result-student-no") == "20260001"
    assert doc.text_of("result-full-name") == "Ada Deniz"


def test_s3_search_20260002_shows_ege_kaya_not_first_student(client):
    response = client.get("/", {"student_no": "20260002"})

    assert response.status_code == 200
    doc = _parse_html(response)

    assert doc.text_of("search-message") == "Öğrenci bulundu."
    assert "student-result" in doc.elements_by_id
    assert doc.text_of("result-student-no") == "20260002"
    assert doc.text_of("result-full-name") == "Ege Kaya"
    assert "Ada Deniz" not in response.content.decode("utf-8")


def test_s4_search_99999999_shows_not_found_message_without_result_card(client):
    response = client.get("/", {"student_no": "99999999"})

    assert response.status_code == 200
    doc = _parse_html(response)

    assert doc.text_of("search-message") == "Öğrenci bulunamadı."
    assert "student-result" not in doc.elements_by_id


def test_s6_empty_search_shows_guidance_message_without_result_card(client):
    response = client.get("/", {"student_no": ""})

    assert response.status_code == 200
    doc = _parse_html(response)

    assert doc.text_of("search-message") == "Öğrenci numarası giriniz."
    assert "student-result" not in doc.elements_by_id


def test_e1_search_trims_surrounding_spaces(client):
    response = client.get("/", {"student_no": "  20260001  "})

    assert response.status_code == 200
    doc = _parse_html(response)
    assert doc.text_of("search-message") == "Öğrenci bulundu."
    assert "student-result" in doc.elements_by_id
    assert doc.text_of("result-student-no") == "20260001"
    assert doc.text_of("result-full-name") == "Ada Deniz"


def test_e1_search_only_spaces_shows_guidance_without_result_card(client):
    response = client.get("/", {"student_no": "   "})

    assert response.status_code == 200
    doc = _parse_html(response)
    assert doc.text_of("search-message") == "Öğrenci numarası giriniz."
    assert "student-result" not in doc.elements_by_id


def test_e1_search_internal_space_shows_not_found_without_result_card(client):
    response = client.get("/", {"student_no": "2026 0001"})

    assert response.status_code == 200
    doc = _parse_html(response)
    assert doc.text_of("search-message") == "Öğrenci bulunamadı."
    assert "student-result" not in doc.elements_by_id
