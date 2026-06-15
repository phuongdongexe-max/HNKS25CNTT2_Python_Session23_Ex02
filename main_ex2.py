from disk_ex2 import calculate_disk_blocks
from valid_ex2 import safe_create_dir
from date_ex2 import parse_and_inspect_date
def main():
    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
    safe_create_dir("media_vault")
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    print("-" * 75)
    raw_files = [
        {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
        {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},
        {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
    ]
    success_count = 0
    total_files = len(raw_files)
    for file_info in raw_files:
        filename = file_info["filename"]
        size_bytes = file_info["size_bytes"]
        upload_date_str = file_info["upload_at"]
        print(f"[TỆP TIN: {filename}]")
        is_valid_date, parsed_date = parse_and_inspect_date(upload_date_str)
        if not is_valid_date:
            print(f" + Trạng thái phân loại: THẤT BẠI (Lỗi: Định dạng ngày upload '{upload_date_str}' không tồn tại)\n")
            continue
        blocks_needed = calculate_disk_blocks(size_bytes)
        if filename.endswith(".mp3"):
            folder_category = "audio"
        elif filename.endswith(".mp4"):
            folder_category = "video"
        else:
            folder_category = "others"
        safe_create_dir(f"media_vault/{folder_category}")
        print(f" + Dung lượng thực tế: {size_bytes:,} Bytes")
        print(f" + Số khối phân vùng (4KB Block): {blocks_needed} Blocks")
        print(f" + Trạng thái phân loại: HỢP LỆ (Lưu trữ vào thư mục '{folder_category}')\n")
        success_count += 1
    print("========================================================")
    print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{total_files} tệp tin thành công. Hệ thống ổn định.")
if __name__ == "__main__":
    main()