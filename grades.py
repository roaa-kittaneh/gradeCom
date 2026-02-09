from functools import reduce

def get_top_students(students_grades, top_n=3):
    
    # استخدام sorted مع lambda لفرز الطلاب بناءً على القيمة (الدرجة)
    sorted_students = sorted(students_grades.items(), key=lambda item: item[1], reverse=True)
    return sorted_students[:top_n]

def transform_to_pass_fail(students_grades, passing_score=60):
   
    # استخدام dict comprehension لتحويل الدرجات إلى "Pass" أو "Fail"
    return {student: "Pass" if grade >= passing_score else "Fail" 
            for student, grade in students_grades.items()}

def calculate_average(grades_list):
    """
    يحسب متوسط الدرجات باستخدام reduce.
    """
    if not grades_list:
        return 0
    total = reduce(lambda x, y: x + y, grades_list)
    return total / len(grades_list)

def filter_passed_students(students_grades, passing_score=60):
    """
    يرجع قائمة بأسماء الطلاب الناجحين فقط باستخدام filter و map.
    """
    passed = filter(lambda item: item[1] >= passing_score, students_grades.items())
    return list(map(lambda item: item[0], passed))

if __name__ == "__main__":
    # بيانات تجريبية
    data = {
        "Ahmed": 85,
        "Sara": 92,
        "Mona": 78,
        "Zaid": 95,
        "Laila": 88,
        "Omar": 55
    }
    
    print("--- Student Grades Report ---")
    print(f"Top 3 Students: {get_top_students(data)}")
    
    results = transform_to_pass_fail(data)
    print(f"Pass/Fail Results: {results}")
    
    avg = calculate_average(list(data.values()))
    print(f"Average Grade: {avg:.2f}")
    
    passed_names = filter_passed_students(data)
    print(f"Passed Students: {passed_names}")
    
    # مثال على zip و enumerate
    names = ["Ahmed", "Sara", "Mona"]
    scores = [85, 92, 78]
    print("\n--- Using zip & enumerate ---")
    for i, (name, score) in enumerate(zip(names, scores), 1):
        print(f"{i}. {name}: {score}")
