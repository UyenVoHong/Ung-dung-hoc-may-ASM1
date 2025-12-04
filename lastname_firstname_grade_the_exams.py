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
                return lines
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

if __name__ == "__main__": 
    lines = open_class_file()
    valid_students = analyze_and_report(lines)


    
