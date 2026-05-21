# Input:
# Lựa chọn menu
# Số chi nhánh
# Số lớp học
# Số học viên

# Output:
# Tổng học viên từng chi nhánh
# Chi nhánh đông học viên nhất
# Lớp dưới 10 học viên

# Solution:
# Dùng menu match - case
# Dùng for để duyệt chi nhanh và lớp
# Kiểm tra học viên không âm
# Tính tổng và tìm chi nhánh nhiều học viên nhất

while True:
    print("\n===== MENU =====")
    print("1. Nhập dữ liệu và thống kê")
    print("2. Hướng dẫn")
    print("3. Thoát")

    choice = input('Nhập lựa chọn của bạn: ')

    match choice:
        case '1':
            num_branches = int(input('Nhập số lượng chi nhánh: '))

            max_students = -1
            max_branch = 0

            for branch in range (1, num_branches + 1):
                print(f'\n---- Chi nhánh {branch} ----')

                num_classes = int(input('Nhập số lớp học: '))

                total_students = 0
                has_low_class = False

                for class_index in range (1, num_classes + 1):
                    while True:
                        students = int(input(f'Nhập số học viên của lớp {class_index}: '))

                        if students < 0:
                            print('Lỗi: Số học viên không được âm, yêu cầu nhập lại')
                        else: break

                    total_students += students

                    if students < 10:
                        print(f'Lớp {class_index} có sĩ số thấp')
                        has_low_class = True

                print(f'Tổng số học viên của chi nhánh {branch} là: {total_students}')

                if not has_low_class:
                    print('Không có lớp dưới 10 học viên')

                if total_students > max_students:
                    max_students = total_students
                    max_branch = branch

            print("\n===== BAO CAO TONG KET =====")
            print('Chi nhánh có tổng số học viên cao nhất là chi nhánh:',max_branch)
            print('Số học viên:',max_students)

        case '2':
            print('\nHướng dẫn sử dụng hệ thống')
            print('1. Chọn chức năng 1')
            print('2. Nhập số chi nhánh')
            print('3. Nhập số lớp trong các chi nhánh')
            print('4. Nhập số học viên từng lớp')
            print('5. Hệ thống sẽ tự thống kê và tính toán')

        case '3':
            print('Tạm biệt')
            break
        case _:
            print('Chọn sai yêu cầu chọn lại')
            




            

                        


