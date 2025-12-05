# ASM 1 – Tính toán và phân tích điểm thi (Test Grade Calculator)  
Môn: Ứng dụng khoa học máy trong phân tích dữ liệu – FUNiX  

## 1. Giới thiệu dự án  
Dự án "Test Grade Calculator" giúp tự động chấm điểm cho danh sách sinh viên dựa vào file dữ liệu đầu vào.
Chương trình sẽ:
- Đọc dữ liệu từ file lớp (class1.txt, class2.txt…)
- Quét từng dòng của câu trả lời bài thi để tìm dữ liệu hợp lệ, kiểm tra lỗi dữ liệu (ID sai định dạng, thiếu đáp án…) và cung cấp báo cáo tương ứng
- Chấm điểm từng bài thi dựa trên tiêu chí đánh giá (rubric) được cung cấp và báo cáo
- Xuất ra báo cáo kết quả và file output

Chương trình được viết bằng Python, sử dụng cấu trúc dữ liệu list, thao tác đọc file đầu vào và ghi file kết quả.

## 2. Cách tổ chức thư mục
├── 📁 Data Files
│   ├── 📁 Expected Output
│   │   ├── 📄 class1_grades.txt
│   │   ├── 📄 class2_grades.txt
│   │   ├── 📄 class3_grades.txt
│   │   ├── 📄 class4_grades.txt
│   │   ├── 📄 class5_grades.txt
│   │   ├── 📄 class6_grades.txt
│   │   ├── 📄 class7_grades.txt
│   │   ├── 📄 class8_grades.txt
│   │   ├── 📄 part2_expectedoutput.txt
│   │   └── 📄 part3_expectedoutput.txt
│   ├── 📄 class1.txt
│   ├── 📄 class2.txt
│   ├── 📄 class3.txt
│   ├── 📄 class4.txt
│   ├── 📄 class5.txt
│   ├── 📄 class6.txt
│   ├── 📄 class7.txt
│   └── 📄 class8.txt
├── 📝 README.md
├── 📄 class1_grades.txt
├── 📄 class2_grades.txt
├── 📄 class3_grades.txt
├── 📄 class4_grades.txt
├── 📄 class5_grades.txt
├── 📄 class6_grades.txt
├── 📄 class7_grades.txt
├── 📄 class8_grades.txt
├── 🐍 lastname_firstname_grade_the_exams.py
└── 🐍 tempCodeRunnerFile.py

## 3. Cách chạy chương trình  
### **Bước 1: Mở Terminal trong VS Code**
- Chuột phải vào thư mục ASM1 → chọn **Open in Terminal** đẻ mở vào đường dẫn của dự án
### **Bước 2: Chạy file Python**
lastname_firstname_grade_the_exams.py
### **Bước 3: Nhập tên file lớp
ví dụ : Enter a class file to grade (i.e. class1 for class1.txt): class1
## 4. Input & Output
Input
File .txt chứa:
    - Mã sinh viên
    - 25 câu đáp án A/B/C/D
    - Ví dụ một dòng dữ liệu:
    N00000001,A,A,D,D,C,D,D,A,,C,D,B,C,,B,C,B,D,A,C,,A,,C,D

Output
Chương trình hiển thị:
    - Số dòng dữ liệu đúng
    - Số dòng lỗi
    - Thông báo lỗi đối với số liệu bị lỗi
    - Đếm số lượng học sinh đạt điểm cao (>80).
    - Điểm trung bình.
    - Điểm cao nhất.
    - Điểm thấp nhất.
    - Miền giá trị của điểm (cao nhất trừ thấp nhất).
    - Giá trị trung vị 
    - Các câu hỏi học sinh bỏ qua nhiều nhất
    - Các câu hỏi học sinh sai nhiều nhất
    - File output chứa điểm từng sinh viên
## 5. Các lỗi dữ liệu được xử lý
Chương trình kiểm tra quá các dòng,những dòng lỗi sẽ được thông báo chi tiết và bỏ qua không chấm điểm:
    - Sai định dạng mã ID (phải chứa ký tự “N” theo sau là 8 ký tự số)
    - Không đủ đáp án (không đủ 26 mục)
    - Thừa dấu phẩy
    - Dòng rỗng
    - Có chữ cái không hợp lệ
## 6. Dự vào answer_key để chấm bài
answer_key = "B,A,D,D,C,B,D,A,C,C,D,B,A,B,A,C,B,D,A,C,A,A,B,D,D"
## 7. Công thức tính điểm
    +4 điểm cho mỗi câu đúng
    0 điểm cho câu để trống
    -1 điểm cho câu sai
    Điểm tối đa: 100
## 8. Công nghệ sử dụng
Python 3
Code tuân thủ theo yêu cầu cơ bản của Task 1–4 bài ASM1 (không dùng pandas hoặc numpy)
## 9. Tác giả
Họ tên: Võ Thị Hồng Uyên
MSSV : FX34331
Email liên hệ : uyenvthFX34331@funix.edu.vn

