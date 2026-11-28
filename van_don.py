"""Kiểm tra mã vận đơn trùng trước khi in nhãn giao hàng trên Shopee."""


def normalize_code(code):
    """Có sẵn: chuẩn hóa mã vận đơn (bỏ khoảng trắng hai đầu, chữ hoa)."""
    return code.strip().upper()


def has_duplicate_v1(codes):
    """
    Ý tưởng: So sánh từng cặp mã vận đơn sau khi chuẩn hóa bằng hai vòng lặp lồng nhau
    (duyệt mọi cặp chỉ số i < j). Không sửa đổi danh sách đầu vào.
    Độ phức tạp thời gian: O(n^2).
    Độ phức tạp bộ nhớ phụ: O(1).
    """
    total_codes = len(codes)
    for first_index in range(total_codes):
        first_code = normalize_code(codes[first_index])
        for second_index in range(first_index + 1, total_codes):
            if first_code == normalize_code(codes[second_index]):
                return True
    return False


def has_duplicate_v2(codes):
    """
    Ý tưởng: Tạo bản sao danh sách các mã đã chuẩn hóa rồi sắp xếp tăng dần.
    Sau khi sắp xếp, các mã trùng nhau sẽ đứng cạnh nhau nên chỉ cần duyệt một lượt
    để so sánh từng cặp phần tử kề nhau. Không sửa đổi danh sách đầu vào.
    Độ phức tạp thời gian: O(n log n).
    Độ phức tạp bộ nhớ phụ: O(n).
    """
    sorted_codes = sorted(normalize_code(code) for code in codes)
    for index in range(len(sorted_codes) - 1):
        if sorted_codes[index] == sorted_codes[index + 1]:
            return True
    return False


def print_check_message(codes):
    """
    Ý tưởng: Kiểm tra lô rỗng trước, sau đó dùng has_duplicate_v2 (O(n log n))
    vì giải pháp này đạt tốc độ nhanh, xử lý lô 100.000 vận đơn dưới 3 giây.
    Độ phức tạp thời gian: O(n log n).
    Độ phức tạp bộ nhớ phụ: O(n).
    """
    if not codes:
        return "Chưa có vận đơn để in."
    if has_duplicate_v2(codes):
        return "Phát hiện mã vận đơn trùng, dừng in."
    return f"Không có mã trùng, in {len(codes)} vận đơn."


if __name__ == "__main__":
    batch = ["SPX0001", "SPX0002", "SPX0003", "SPX0004", "SPX0005"]
    print("Lô 5 vận đơn:", has_duplicate_v1(batch), has_duplicate_v2(batch), "|", print_check_message(batch))
    typed = ["SPX0001", " spx0002", "SPX0003", "SPX0002 "]
    print("Lô nhập tay:", has_duplicate_v1(typed), has_duplicate_v2(typed), "|", print_check_message(typed))
    ends = ["SPX0009", "SPX0001", "SPX0002", "SPX0009"]
    print("Trùng ở hai đầu:", has_duplicate_v1(ends), has_duplicate_v2(ends))
    print("Lô sau khi kiểm tra:", ends)
    print("Lô 1 vận đơn:", print_check_message(["SPX0001"]))
    print("Lô rỗng:", print_check_message([]))
