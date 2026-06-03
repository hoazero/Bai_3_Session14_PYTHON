students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def display_students(student_list):
    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
    else:
        for index, student in enumerate(student_list, start=1):
            print(f"{index}. Mã: {student['student_id']} | Tên: {student['name']} | Toán: {student['math_score']} | Anh: {student['english_score']}")

def add_student(students):
    student_id = input("Nhập mã học viên: ").strip().upper()
    if find_student_by_id(students, student_id) is not None:
        print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        return
    name = input("Nhập tên học viên: ").strip().title()
    math_score_input = input("Nhập điểm Toán: ").strip()
    english_score_input = input("Nhập điểm Anh: ").strip()
    def validate_score(score_input):
        try:
            score = float(score_input)
            if 0 <= score <= 10:
                return True
            else:
                print("Điểm phải từ 0 đến 10.")
                return False
        except ValueError:
            print("Điểm phải là một số.")
            return False

    if not validate_score(math_score_input) or not validate_score(english_score_input):
        print("Không thể thêm học viên do điểm không hợp lệ.")
        return

    math_score = float(math_score_input)
    english_score = float(english_score_input)

    new_student = {
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    }
    students.append(new_student)
    print("Thêm học viên thành công!")

def find_student_by_id(student_list, student_id):
    for index, student in enumerate(student_list):
        if student["student_id"] == student_id:
            return index
    return None

def  update_score(student_list):
    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()
    student_index = find_student_by_id(student_list, student_id)

    if student_index is None:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return

    math_score_input = input("Nhập điểm Toán mới: ").strip()
    english_score_input = input("Nhập điểm Anh mới: ").strip()

    def validate_score(score_input):
        try:
            score = float(score_input)
            if 0 <= score <= 10:
                return True
            else:
                print("Điểm phải từ 0 đến 10.")
                return False
        except ValueError:
            print("Điểm phải là một số.")
            return False

    if not validate_score(math_score_input) or not validate_score(english_score_input):
        print("Không thể cập nhật điểm do điểm không hợp lệ.")
        return

    math_score = float(math_score_input)
    english_score = float(english_score_input)

    student_list[student_index]["math_score"] = math_score
    student_list[student_index]["english_score"] = english_score
    print("Cập nhật điểm thành công!")

def get_rank(average_score):
    if average_score >= 9:
        return "Xuất sắc"
    elif average_score >= 8:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5:
        return "Trung bình"
    else:
        return "Yếu"

def evaluate_students(student_list):
    for student in student_list:
        average_score = (student["math_score"] + student["english_score"]) / 2
        rank = get_rank(average_score)
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {average_score:.2f} | Xếp loại: {rank}")

while True:
    print('''
===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
1. Hiển thị danh sách học viên
2. Thêm học viên mới
3. Cập nhật điểm thi theo mã học viên
4. Đánh giá học lực của toàn bộ học viên
5. Thoát chương trình
''')
    choice = int(input('Chọn chức năng (1-5): '))
    match choice:
        case 1:
            display_students(students)
        case 2:
            add_student(students)
        case 3:
             update_score(students)
        case 4:
            evaluate_students(students)
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

# input/ output 
# hàm display_students: nhận vào một danh sách học viên (list of dictionaries) và không trả về gì (None)
# hàm add_student: nhận vào danh sách học viên hiện tại, thêm một học viên mới vào danh sách nếu dữ liệu hợp lệ, và không trả về gì (None)
# hàm find_student_by_id: nhận vào danh sách học viên và một mã học viên
# trả về chỉ số (index) của học viên trong danh sách nếu tìm thấy, hoặc None nếu không tìm thấy
# hàm update_score: nhận vào danh sách học viên, cập nhật điểm thi của một
# học viên dựa trên mã học viên nhập vào, và không trả về gì (None)
# hàm get_rank: nhận vào điểm trung bình (average_score) và trả về xếp loại học lực dưới dạng chuỗi 
# evaluate_students: nhận vào danh sách học viên, tính điểm trung bình và xếp loại cho từng học viên, và không trả về gì (None)
# vì giúp mã nguồn trở nên rõ ràng, dễ đọc, dễ bảo trì và tái sử dụng hơn. Mỗi hàm có một nhiệm vụ cụ thể, giúp người đọc dễ dàng 
# hiểu được chức năng của từng phần trong chương trình. Ngoài ra, việc sử dụng các hàm phụ trợ như validate_score và 
# find_student_by_id giúp giảm thiểu lỗi và tăng tính linh hoạt cho chương trình.