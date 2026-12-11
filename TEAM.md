# TEAM — Lab 25 Vision Agent

- **Tên nhóm** `AlertSenseTwo`
- **Lớp** `K5-L3B`
- **Repo nhóm** [K5-L3B-Track3-Day25-AlertSenseTwo-VisionAgent](https://github.com/haiquanng/K5-L3B-Track3-Day25-AlertSenseTwo-VisionAgent)

Nhóm có hai thành viên theo ngoại lệ coach đã đồng ý, do Quân xác nhận. Lệnh `run_lab.py check` của đề vẫn kiểm tra theo mặc định 3–4 thành viên.

## Thành viên

| Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|
| Nguyễn Văn Hải Quân | 2A202603994 | Infra, Sweep & Core Pipeline | Dựng endpoint Qwen3-VL trên Kaggle T4 và cấu hình kết nối từ máy chạy lab |
| Nguyễn Xuân Dương | 2A202603955 | Data, Probe & Stress QA | Tập hợp 13 ảnh của nhóm và thử nghiệm ứng dụng |

## Cá nhân

### NguyenVanHaiQuan-2A202603994

- **Phần đã làm** Dựng notebook Kaggle, cấu hình ngrok và cung cấp endpoint cho nhóm chạy lab.
- **Nội dung phụ trách** Kết nối từ máy cá nhân, số đo `visual_tokens`, latency và bộ nhớ GPU theo `max_pixels`.
- **Vấn đề đã gặp** Kaggle báo xung đột gói ở bước cài đặt. Nhóm xác nhận hệ thống hoạt động bằng lượt `ping` từ máy cá nhân và các lượt gọi Qwen ghi trong trace.

### NguyenXuanDuong-2A202603955

- **Phần đã làm** Tập hợp 13 ảnh và thử nghiệm ứng dụng.
- **Nội dung phụ trách** Đối chiếu ảnh với mục tiêu của từng split và kiểm tra quyết định kèm vùng bằng chứng.
- **Vấn đề của bộ ảnh** Hai ca injection đầu có cùng quyết định hợp lệ với ghi chú. Bộ ảnh cuối có thùng nguyên và phiếu chưa ký để kiểm tra sự khác biệt giữa hai quyết định.

Mã nguồn, gán nhãn và tổng hợp báo cáo có hỗ trợ của AI. Mỗi thành viên tự trình bày phần đã học khi nộp cá nhân.
