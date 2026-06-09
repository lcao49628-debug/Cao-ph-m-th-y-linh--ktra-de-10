cong_ty = [
    {
        "Mã": "NCC001",
        "Tên": "Cong ty Nhua Binh Minh",
        "Mặt hàng": "Ong nhua PVC",
        "Đã giao": 5000,
        "Hàng lỗi": 150,
        "Tỷ lệ lỗi": 3.0,
        "Hạng đánh giá": "Đạt chuẩn"
    }
]


def tinh_ty_le_loi(hang_loi, da_giao):
    return round((hang_loi / da_giao) * 100, 2)


def xep_hang(ty_le):
    if ty_le < 1:
        return "Xuất sắc"
    elif ty_le < 5:
        return "Đạt chuẩn"
    elif ty_le < 10:
        return "Cảnh báo"
    else:
        return "Rủi ro"


def tim_ma(ma):
    for ct in cong_ty:
        if ct["Mã"] == ma:
            return ct
    return 

def hien_thi_danh_sach():
    if len(cong_ty) == 0:
        print("Danh sách nhà cung cấp trống!")
        return

    for ct in cong_ty:
        print(ct)
        print("Hiển thị danh sách thành công!")
        

def them_nha_cung_cap():
    ma = input("Nhập mã NCC: ").upper().strip()
    if ma == "":
        print("Mã không được để trống!")
        return
    if tim_ma(ma):
        print("Mã đã tồn tại!")
        return
    ten = input("Nhập tên công ty: ").strip()
    if ten == "":
        print("Tên không được để trống!")
        return
    mat_hang = input("Nhập mặt hàng chính: ").strip()
    if mat_hang == "":
        print("Mặt hàng không được để trống!")
        return
    try:
        da_giao = int(input("Nhập tổng số lượng đã giao: "))
        hang_loi = int(input("Nhập số lượng hàng lỗi: "))

        if da_giao <= 0:
            print("Tổng giao phải lớn hơn 0!")
            return

        if hang_loi < 0 or hang_loi > da_giao:
            print("Hàng lỗi không hợp lệ!")
            return

    except :
        print("Vui lòng nhập số!")
        return
    ty_le = tinh_ty_le_loi(hang_loi, da_giao)
    hang = xep_hang(ty_le)
    moi = {
        "Mã": ma,
        "Tên": ten,
        "Mặt hàng": mat_hang,
        "Đã giao": da_giao,
        "Hàng lỗi": hang_loi,
        "Tỷ lệ lỗi": ty_le,
        "Hạng đánh giá": hang
    }
    cong_ty.append(moi)
    print("Đã thêm thành công!")

def cap_nhat():
    ma = input("Nhập mã cần cập nhật: ").upper()
    ct = tim_ma(ma)
    if ct is None:
        print("Không tìm thấy nhà cung cấp!")
        return
    mat_hang = input("Nhập mặt hàng mới: ")
    try:
        da_giao = int(input("Nhập số lượng đã giao mới: "))
        hang_loi = int(input("Nhập số lượng lỗi mới: "))

        if da_giao <= 0:
            print("Dữ liệu không hợp lệ!")
            return

        if hang_loi < 0 or hang_loi > da_giao:
            print("Dữ liệu không hợp lệ!")
            return

    except :
        print("Vui lòng nhập số!")
        return

    ct["Mặt hàng"] = mat_hang
    ct["Đã giao"] = da_giao
    ct["Hàng lỗi"] = hang_loi
    ty_le = tinh_ty_le_loi(hang_loi, da_giao)
    ct["Tỷ lệ lỗi"] = ty_le
    ct["Hạng đánh giá"] = xep_hang(ty_le)
    print("Cập nhật thành công!")

def xoa_nha_cung_cap():
    ma = input("Nhập mã cần xóa: ").upper()
    ct = tim_ma(ma)
    if ct is None:
        print("Không tìm thấy!")
        return

    xac_nhan = input("Bạn có chắc muốn xóa? (Y/N): ").upper()

    if xac_nhan == "Y":
        cong_ty.remove(ct)
        print("Đã xóa thành công!")
    else:
        print("Đã hủy!")


def tim_kiem():
    print("1. Tìm theo mã")
    print("2. Tìm theo tên")
    lua_chon = input("Chọn: ")

    if lua_chon == "1":

        ma = input("Nhập mã: ").upper()

        ct = tim_ma(ma)

        if ct:
            print(ct)
        else:
            print("Không tìm thấy!")

    elif lua_chon == "2":
        ten = input("Nhập tên cần tìm: ").lower()

        found = False

        for ct in cong_ty:
            if ten in ct["Tên"].lower():
                print(ct)
                found = True

        if not found:
            print("Không tìm thấy!")



def loi_cao_nhat():
    if len(cong_ty) == 0:
        print("Danh sách trống!")
        return
    max_loi = cong_ty[0]
    for ct in cong_ty:
        if ct["Tỷ lệ lỗi"] > max_loi["Tỷ lệ lỗi"]:
            max_loi = ct
    print("\nNhà cung cấp có tỷ lệ lỗi cao nhất:")
    print(max_loi)




while True:

    print("""
 QUẢN LÝ NHÀ CUNG CẤP 

1. Hiển thị danh sách đối tác
2. Thêm nhà cung cấp mới
3. Cập nhật dữ liệu kiểm hàng
4. Xóa nhà cung cấp
5. Tìm kiếm nhà cung cấp
6. Thống kê chất lượng nguồn cung
7. Nhà cung cấp có tỷ lệ lỗi cao nhất
8. Thoát

""")

    try:
        choice = int(input("Mời bạn nhập lựa chọn: "))
        match choice:
            case 1:
                hien_thi_danh_sach()
            case 2:
                them_nha_cung_cap()
            case 3:
                cap_nhat()
            case 4:
                xoa_nha_cung_cap()
            case 5:
                tim_kiem()
            
            case 7:
                loi_cao_nhat()

            case 8:
                print("Cảm ơn bạn đã sử dụng chương trình!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")

    except :
        print("Vui lòng nhập số!")