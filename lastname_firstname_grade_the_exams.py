#Task 1: Mở file bên ngoài với exception handling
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

if __name__ == "__main__": 
    lines = open_class_file()
    