from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

raw_files = [
    {
        "filename": "pod_ep1.mp3",
        "size_bytes": 4500,
        "duration_sec": 180,
        "upload_at": "2026-06-10"
    },
    {
        "filename": "movie_trailer.mp4",
        "size_bytes": 105000,
        "duration_sec": 145,
        "upload_at": "2026-06-31"
    },
    {
        "filename": "clip_short.mp4",
        "size_bytes": 8200,
        "duration_sec": 15,
        "upload_at": "2026-05-15"
    }
]

def classify_media(filename):
    """
    Phân loại file theo đuôi mở rộng.
    """
    if filename.endswith(".mp3"):
        return "audio"

    if filename.endswith(".mp4"):
        return "video"
    return "others"

def process_files(files):
    """
    Xử lý danh sách file.
    """
    success_count = 0

    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")
    safe_create_dir("media_vault")
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    print("-" * 75)
    for media_file in files:
        print(f"\n[TỆP TIN: {media_file['filename']}]")
        upload_date = parse_and_inspect_date(
            media_file["upload_at"]
        )
        if upload_date is None:
            print(
                f" + Trạng thái phân loại: 🔴 THẤT BẠI "
                f"(Lỗi: Định dạng ngày upload "
                f"'{media_file['upload_at']}' không tồn tại)"
            )
            continue
        category = classify_media(
            media_file["filename"]
        )
        safe_create_dir(
            f"media_vault/{category}"
        )
        blocks = calculate_disk_blocks(
            media_file["size_bytes"]
        )
        print(
            f" + Dung lượng thực tế: "
            f"{media_file['size_bytes']:,} Bytes"
        )
        print(
            f" + Số khối phân vùng (4KB Block): "
            f"{blocks} Blocks"
        )
        print(
            f" + Trạng thái phân loại: "
            f"🟢 HỢP LỆ "
            f"(Lưu trữ vào thư mục '{category}')"
        )
        success_count += 1
    print("=" * 56)
    print(
        f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý "
        f"{success_count}/{len(files)} tệp tin thành công. "
        f"Hệ thống ổn định."
    )
if __name__ == "__main__":
    process_files(raw_files)

""" 
1. Tác hại của "from datetime import *"

- Import toàn bộ thành phần của module datetime vào namespace hiện tại.
- Dễ gây xung đột tên (Name Collision).
- Khó biết hàm hoặc class đến từ thư viện nào.
- Làm code khó đọc và bảo trì.

2. Hàm thay thế os.mkdir()
os.makedirs(path, exist_ok=True)
Ưu điểm:
- Tạo được nhiều thư mục lồng nhau.
- Không báo lỗi nếu thư mục đã tồn tại.
 """