raw_logs = []
processed_logs = []
def clean_logs(log_string):
    translator = str.maketrans('', '', '!@#$')
    cleaned_text = log_string.translate(translator)

    logs = [log.strip() for log in cleaned_text.split(';') if log.strip()]
    return logs


def load_logs():
    global raw_logs

    print("\n--- NẠP DỮ LIỆU LOG ---")
    log_string = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")

    raw_logs = clean_logs(log_string)

    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")


def filter_logs():
    global processed_logs

    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    processed_logs = [
        log for log in raw_logs
        if "ERROR" in log.upper() or "CRITICAL" in log.upper()
    ]

    print("\n--- LỌC CẢNH BÁO ---")

    if processed_logs:
        print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:\n")

        for log in processed_logs:
            print("-", log)
    else:
        print("Không tìm thấy cảnh báo nguy hiểm.")


def mask_ip_logs():
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
        return

    if not processed_logs:
        print("Chưa có log cảnh báo để mã hóa.")
        return

    masked_logs = []

    for log in processed_logs:
        words = log.split()

        for i in range(len(words)):
            if '.' in words[i]:
                parts = words[i].split('.')

                if len(parts) == 4:
                    words[i] = '.'.join(parts[:2] + ['*', '*'])

        masked_logs.append(' '.join(words))

    print("\n--- MÃ HÓA IP ---")
    print("Báo cáo log an toàn:\n")

    for i, log in enumerate(masked_logs, start=1):
        print(f"{i}. {log}")

    return masked_logs


def display_menu():
    print("\n============= SECURITY LOG ANALYZER =============")
    print("1. Nhập và làm sạch dữ liệu Log thô")
    print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
    print("3. Mã hóa địa chỉ IP (Masking)")
    print("4. Đóng hệ thống")
    print("=================================================")


while True:
    display_menu()

    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        load_logs()

    elif choice == "2":
        filter_logs()

    elif choice == "3":
        mask_ip_logs()

    elif choice == "4":
        print("Đóng hệ thống thành công!")
        break

    else:
        print("Lựa chọn không hợp lệ.")