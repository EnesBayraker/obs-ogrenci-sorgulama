"""find_student için birim testleri (senaryo sırasıyla)."""
import copy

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


def test_s8_searches_preserve_source_records_and_order():
    original = copy.deepcopy(STUDENTS)

    for student_no in ("20260001", "20260002", "02026004", "99999999", ""):
        find_student(STUDENTS, student_no)

    assert STUDENTS == original


def test_s8_changing_result_does_not_change_source_record():
    original = copy.deepcopy(STUDENTS)
    result = find_student(STUDENTS, "20260001")

    result["full_name"] = "Değişti"

    assert STUDENTS == original


def test_s8_repeated_search_returns_equal_results():
    first = find_student(STUDENTS, "20260001")

    for _ in range(3):
        assert find_student(STUDENTS, "20260001") == first


def test_e1_find_student_trims_surrounding_spaces():
    assert find_student(STUDENTS, "  20260001  ") == {
        "student_no": "20260001",
        "full_name": "Ada Deniz",
    }


def test_e1_find_student_returns_none_for_only_spaces():
    assert find_student(STUDENTS, "   ") is None


def test_e1_find_student_rejects_internal_space():
    assert find_student(STUDENTS, "2026 0001") is None
