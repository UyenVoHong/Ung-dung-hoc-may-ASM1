# Task 1: Mở file bên ngoài với exception handling
def open_class_file():
    # Yêu cầu người dùng nhập tên file (không cần .txt)
    while True:
        filename = input("Enter a class file to grade (i.e. class1 for class1.txt): ")
        full_name = "Data Files/" + filename + ".txt"
        # Mở file
        try:
            with open(full_name, "r") as file:
                # Nếu file tồn tại -> báo thành công và đọc nội dung file
                print(f"Successfully opened {filename}.txt")
                lines = file.readlines()
                return filename, lines
        except FileNotFoundError:
            # Nếu file không tồn tại → thông báo và lặp lại
            print("File cannot be found. Please try again.\n")
# Task 2: Đọc file và và cung cấp báo cáo tương ứng
# Kiểm tra định dạng & thống kê dữ liệu
def analyze_and_report(lines):
    print("**** ANALYZING ****")
    invalid_count = 0
    valid_students = []
    for raw in lines:
        line = raw.strip()
        # Tách bằng dấu phẩy
        parts = line.split(",")
        # Lỗi 1: không đúng 26 giá trị
        if len(parts) != 26:
            print("Invalid line of data: does not contain exactly 26 values:")
            print(line)
            invalid_count += 1
            continue
        student_id = parts[0].strip()
        # Lỗi 2: Student ID không hợp lệ (N + 8 số)
        if not (student_id.startswith("N") and len(student_id) == 9 and student_id[1:].isdigit()):
            print("Invalid line of data: N# is invalid")
            print(line)
            invalid_count += 1
            continue
        # Hợp lệ
        valid_students.append(parts)
# In báo cáo
    # Nếu không có lỗi nào
    if invalid_count == 0:
        print("No errors found!")
    print("**** REPORT ****")
    print(f"Total valid lines of data: {len(valid_students)}")
    print(f"Total invalid lines of data: {invalid_count}")
    return valid_students
# Task 3: Chấm điểm dựa theo đáp án
def grade_students(valid_students):
    # Answer key cho 25 câu hỏi
    answer_key = [
        'B','A','D','D','C','B','D','A','C','C','D'
        ,'B','A','B','A','C','B','D','A','C','A','A','B','D','D'
    ]
    scores = []                        # Danh sách điểm từng sinh viên
    skipped_count = [0] * 25           # Số lượt bỏ trống từng câu
    wrong_count = [0] * 25             # Số lượt sai từng câu
    # Chấm điểm cho từng sinh viên
    for student in valid_students:
        answers = student[1:]
        score = 0

        for i in range(25):
            student_ans = answers[i].strip()
            correct_ans = answer_key[i]
            # Câu bị bỏ trống
            if student_ans == "":
                skipped_count[i] += 1
                score += 0
            # Câu trả lời đúng
            elif student_ans == correct_ans:
                score += 4
            # Câu trả lời sai
            else:
                wrong_count[i] += 1
                score -= 1
        scores.append(score)
    return scores, skipped_count, wrong_count
# Thống kê kết quả lớp học
def print_statistics(scores, skipped_count, wrong_count, total_students):
    # Sắp xếp điểm để tính median
    scores_sorted = sorted(scores)
    # 3.1 Số học sinh đạt điểm cao (>80)
    high_scores_count = sum(1 for s in scores if s > 80)
    print(f"\nTotal student of high scores: {high_scores_count}")
    # 3.2: Điểm trung bình (Mean) – làm tròn 3 số thập phân
    mean_score = sum(scores) / len(scores)
    print(f"Mean (average) score: {mean_score:.3f}")
    # 3.3 Điểm cao nhất
    highest = max(scores)
    print(f"Highest score: {highest}")
    # 3.4 Điểm thấp nhất
    lowest = min(scores)
    print(f"Lowest score: {lowest}")
    # 3.5 Range
    score_range = highest - lowest
    print(f"Range of scores: {score_range}")
    # 3.6 Median
    n = len(scores_sorted)
    if n % 2 == 1:
        median = scores_sorted[n // 2]
    else:
        median = (scores_sorted[n//2 - 1] + scores_sorted[n//2]) / 2
    print(f"Median score: {int(median)}")
    # 3.7 – Các câu bỏ trống nhiều nhất
    max_skips = max(skipped_count)
    skip_output = []
    for i, count in enumerate(skipped_count):
        if count == max_skips:
            ratio = count / total_students
            skip_output.append(f"{i+1} - {count} - {ratio:.2f}")
    print(" ")
    print("Question that most people skip: " + ", ".join(skip_output))
    # 3.8 – Các câu trả lời sai nhiều nhất
    max_wrong = max(wrong_count)
    wrong_output = []
    for i, count in enumerate(wrong_count):
        if count == max_wrong:
            ratio = count / total_students
            wrong_output.append(f"{i+1} - {count} - {ratio:.2f}")
    print(" ")
    print("Question that most people answer incorrectly: " + ", ".join(wrong_output))

# Task 4: Ghi file kết quả điểm của từng sinh viên

def write_grade_file(filename, valid_students, scores):
    base_name = filename.replace(".txt", "")
    output_filename = f"{base_name}_grades.txt"

    with open(output_filename, "w") as out:
        for student, score in zip(valid_students, scores):
            student_id = student[0]
            out.write(f"{student_id},{score}\n")

    print(f"\nSuccessfully wrote results to {output_filename}")


# Chạy chương trình chính
if __name__ == "__main__": 
    filename, lines = open_class_file()
    valid_students = analyze_and_report(lines)

    if len(valid_students) > 0:
        print("")

        scores, skipped_count, wrong_count = grade_students(valid_students)

        print_statistics(
            scores,
            skipped_count,
            wrong_count,
            len(valid_students)
        )
        write_grade_file(filename + ".txt", valid_students, scores)