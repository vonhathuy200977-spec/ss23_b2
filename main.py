from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
]

def main():
    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
    
    base_dir = "media_vault"
    safe_create_dir(base_dir)
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    print("-" * 75)
    
    success_count = 0
    total_files = len(raw_files)
    
    for file_info in raw_files:
        filename = file_info["filename"]
        size_bytes = file_info["size_bytes"]
        upload_at = file_info["upload_at"]
        
        print(f"[TỆP TIN: {filename}]")
        
        checked_date = parse_and_inspect_date(upload_at)
        
        if checked_date is None:
            print(f" + Trạng thái phân loại: 🔴 THẤT BẠI (Lỗi: Định dạng ngày upload '{upload_at}' không tồn tại)\n")
            continue
            
        blocks_used = calculate_disk_blocks(size_bytes)
        
        if filename.endswith(".mp3"):
            file_type = "audio"
        elif filename.endswith(".mp4"):
            file_type = "video"
        else:
            file_type = "others"
            
        target_dir = f"{base_dir}/{file_type}"
        safe_create_dir(target_dir)
        
        print(f" + Dung lượng thực tế: {size_bytes:,} Bytes")
        print(f" + Số khối phân vùng (4KB Block): {blocks_used} Blocks")
        print(f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{file_type}')\n")
        
        success_count += 1
        
    print("=" * 56)
    print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{total_files} tệp tin thành công. Hệ thống ổn định.")

if __name__ == "__main__":
    main()