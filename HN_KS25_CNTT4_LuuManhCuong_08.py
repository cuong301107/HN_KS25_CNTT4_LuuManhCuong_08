car_list = [
    {"id":"XE001", "bien_so_xe/ten_tai_xe": "29C-12345 (Nguyễn Văn A)" , "dinh_muc": 12, "so_km_di_chuyen": 500, "nhien_lieu_tieu_thu(lit)": 65, "chenh_lech_tieu_hao": 5.0, "trang_thai": "Tiêu hao cao"}, 
]
# def not_null(input_string):
#     if input_string == "":
#         print(" [Lỗi] không nhập dữ liệu trống")
#     return(input_string)

# def valid_number(input_number):
#     # if input_number == "":
#     #     print(" [Lỗi] không nhập dữ liệu trống")
#     # if not input_number.isdigit():
#     #     print(" [lỗi] vui lòng nhập số ")
#      if input_number < 0:
#          print(" [lỗi] vui lòng nhập số lớn hơn hoặc bằng 0")


def render(car_list):
    if car_list == []:
        print("danh sách xe trống !")
    else:
        print("="*150)
        print("                                   Danh Sách Đội Xe")
        print("="*150)
        print(f" {"Mã":<5} | {"Biển số xe / tên tài xế":<30} | {"Định mức (Lít/100km)":<20} | {"Số km đã di chuyển":<20} | {"Tiêu thụ(lít)":<20} | {"Chênh lệch tiêu hao":<20} | Trạng thái")
        print("="*150)
        for car in car_list:
                    print(f" {car["id"]:<5} | {car["bien_so_xe/ten_tai_xe"]:<30} | {car["dinh_muc"]:<20} | {car["so_km_di_chuyen"]:<20} | {car["nhien_lieu_tieu_thu(lit)"]:<20} | {car["chenh_lech_tieu_hao"]:<20} | {car["trang_thai"]}")

def add(car_list):
    them_ma = input("nhập mã xe mới: ").strip().upper()
    if them_ma == "":
        print(" [Lỗi] không nhập dữ liệu rỗng")
        return
    for car in car_list:
        if them_ma == car["id"]:
            print(" mã đã tồn tại, vui lòng nhập mã khác")
            return

    them_bso_Txe = input("Nhập biển số xe(Tài xế):")
    # not_null(them_bso_Txe)
    if them_bso_Txe == "":
        print(" [Lỗi] không nhập dữ liệu rỗng")
        return

    
    them_dinh_muc = int(input("nhập định mức lý thuyết (Lít/100km):"))
    if them_dinh_muc <0:
        print(" [Lỗi] Vui lòng nhập số lớn hơn hoặc bằng 0")
        return
    them_km_da_di_chuyen = int(input("nhập tổng số km đã di chuyển (km):"))
    if them_km_da_di_chuyen <0:
        print(" [Lỗi] Vui lòng nhập số lớn hơn hoặc bằng 0")
        return
    
    them_tieu_thu = int(input("nhập tổng số nhiên liệu tiêu thụ thực tế (Lít):"))
    if them_tieu_thu <0:
        print(" [Lỗi] Vui lòng nhập số lớn hơn hoặc bằng 0")
        return
    
    tieu_thu_ly_thuyet = ( them_km_da_di_chuyen * them_dinh_muc)/100 
    them_chenh_lech_tieu_hao = them_tieu_thu - tieu_thu_ly_thuyet #int(input("Nhập Chỉ số chênh lệch tiêu hao: "))

    if them_chenh_lech_tieu_hao <0:
        them_trang_thai ="Tiết kiệm"
    elif 0 <= them_chenh_lech_tieu_hao <2:
        them_trang_thai ="Tiêu chuẩn"
    elif 2 <= them_chenh_lech_tieu_hao <8:
        them_trang_thai ="Tiêu hao cao"
    else:
        them_trang_thai ="Quá tải"

    car_list.append({
            "id":them_ma, 
            "bien_so_xe/ten_tai_xe": them_bso_Txe , 
            "dinh_muc": them_dinh_muc, 
            "so_km_di_chuyen": them_km_da_di_chuyen, 
            "nhien_lieu_tieu_thu(lit)": them_tieu_thu, 
            "chenh_lech_tieu_hao": them_chenh_lech_tieu_hao, 
            "trang_thai": them_trang_thai
    })
    print("thêm thành công!")
               
def update(car_list):
    find_id = input("nhập id xe cần sửa:")
    for car in car_list:
        if find_id == car["id"]:
                them_dinh_muc = int(input("nhập định mức lý thuyết (Lít/100km):"))
                if them_dinh_muc <0:
                    print(" [Lỗi] Vui lòng nhập số lớn hơn hoặc bằng 0")
                    return
                them_km_da_di_chuyen = int(input("nhập tổng số km đã di chuyển (km):"))
                if them_km_da_di_chuyen <0:
                    print(" [Lỗi] Vui lòng nhập số lớn hơn hoặc bằng 0")
                    return
                
                them_tieu_thu = int(input("nhập tổng số nhiên liệu tiêu thụ thực tế (Lít):"))
                if them_tieu_thu <0:
                    print(" [Lỗi] Vui lòng nhập số lớn hơn hoặc bằng 0")
                    return
                
                tieu_thu_ly_thuyet = ( them_km_da_di_chuyen * them_dinh_muc)/100 
                them_chenh_lech_tieu_hao = them_tieu_thu - tieu_thu_ly_thuyet 

                if them_chenh_lech_tieu_hao <0:
                    them_trang_thai ="Tiết kiệm"
                elif 0 <= them_chenh_lech_tieu_hao <2:
                    them_trang_thai ="Tiêu chuẩn"
                elif 2 <= them_chenh_lech_tieu_hao <8:
                    them_trang_thai ="Tiêu hao cao"
                else:
                    them_trang_thai ="Quá tải"
                    

                car["dinh_muc"]= them_dinh_muc
                car["so_km_di_chuyen"]= them_km_da_di_chuyen
                car["nhien_lieu_tieu_thu(lit)"]= them_tieu_thu
                car["chenh_lech_tieu_hao"]= them_chenh_lech_tieu_hao
                car["trang_thai"]= them_trang_thai
                
                print("Cập nhật thành công!")
                return
        else:
            print("không tìm thấy id này")
            return
def find(car_list):
    find_id = input("nhập xe cần tìm:")
    for car in car_list:
        if find_id == car["id"]:
            print(f" {car["id"]:<5} | {car["bien_so_xe/ten_tai_xe"]:<30} | {car["dinh_muc"]:<20} | {car["so_km_di_chuyen"]:<20} | {car["nhien_lieu_tieu_thu(lit)"]:<20} | {car["chenh_lech_tieu_hao"]:<20} | {car["trang_thai"]}")

        else:
            print("không tìm thấy id này")    
    
        
        

def main():
    while True:
        choice = int(input("""
        ======================================
                    Quản Lý Đội Xe
        ======================================
            1. Hiển thị danh sách đội xe
            2. Bổ sung xe mới vào đội
            3. Cập nhật nhật ký hành trình
            4. Xóa xe khỏi đội quản lý
            5. Tìm kiếm phương tiện
            6. Thống kê hiệu suất hạm đội
            7. Phân loại hiệu suất tự động
        =======================================
        Nhập lựa chọn của bạn: """))
        match choice:
            case 1:
                render(car_list)
            case 2:
                add(car_list)
            case 3:
                update(car_list)
            case 4:
                find(car_list)
            case 5:
                print()
            case 6:
                print()
            case 7:
                print()
            case 8:
                print("Đang đóng chương trình, tạm biệt....")
                break
            case _:
                print("[lỗi] lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 8")
main()
    
    