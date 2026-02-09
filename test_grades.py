import pytest
from grades import get_top_students, transform_to_pass_fail, calculate_average, filter_passed_students

@pytest.fixture
def sample_data():
    return {
        "Ahmed": 85,
        "Sara": 92,
        "Mona": 78,
        "Zaid": 95,
        "Laila": 88,
        "Omar": 55
    }

def test_get_top_students(sample_data):
    top_3 = get_top_students(sample_data, top_n=3)
    assert len(top_3) == 3
    # التأكد من أن Zaid هو الأول (95)
    assert top_3[0][0] == "Zaid"
    assert top_3[0][1] == 95
    # التأكد من أن Sara هي الثانية (92)
    assert top_3[1][0] == "Sara"
    # التأكد من الترتيب التنازلي
    assert top_3[0][1] >= top_3[1][1] >= top_3[2][1]

def test_transform_to_pass_fail(sample_data):
    results = transform_to_pass_fail(sample_data, passing_score=60)
    assert results["Ahmed"] == "Pass"
    assert results["Omar"] == "Fail"
    assert len(results) == len(sample_data)

def test_calculate_average():
    grades = [10, 20, 30]
    assert calculate_average(grades) == 20
    assert calculate_average([]) == 0

def test_filter_passed_students(sample_data):
    passed = filter_passed_students(sample_data, passing_score=60)
    assert "Ahmed" in passed
    assert "Sara" in passed
    assert "Omar" not in passed
    assert len(passed) == 5
