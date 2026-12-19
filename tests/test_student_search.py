"""find_student için birim testleri (senaryo sırasıyla)."""
from student_data import STUDENTS
from student_search import find_student


def test_s2_find_student_returns_ada_deniz_for_20260001():
    result = find_student(STUDENTS, "20260001")

    assert result == {"student_no": "20260001", "full_name": "Ada Deniz"}


def test_s3_find_student_returns_ege_kaya_not_first_record_for_20260002():
    result = find_student(STUDENTS, "20260002")

    assert result == {"student_no": "20260002", "full_name": "Ege Kaya"}


def test_s4_find_student_returns_none_for_unknown_student_no():
    assert find_student(STUDENTS, "99999999") is None


def test_s5_find_student_rejects_partial_match_2026():
    assert find_student(STUDENTS, "2026") is None


def test_s5_find_student_preserves_leading_zero():
    assert find_student(STUDENTS, "02026004") == {
        "student_no": "02026004",
        "full_name": "Oğuz Eren",
    }
    assert find_student(STUDENTS, "2026004") is None


def test_s6_find_student_returns_none_for_empty_string():
    assert find_student(STUDENTS, "") is None
