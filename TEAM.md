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
- **Điều đã học** Khi dựng endpoint, tôi hiểu cách máy cá nhân gọi Qwen trên Kaggle qua URL ngrok và vì sao phải giữ phiên Kaggle hoạt động trong lúc chạy lab. Khi đối chiếu bảng sweep, tôi thấy mức `max_pixels=100352` dùng 88 visual tokens và vẫn đạt IoU 0,9692 trên ảnh thử. Tôi học được cách chọn mức thấp nhất đã thử mà vùng bằng chứng vẫn đạt ngưỡng IoU 0,5.

### NguyenXuanDuong-2A202603955

- **Báo cáo cá nhân**
  - **Đóng góp** Tập hợp 13 ảnh của nhóm cho năm split; đối chiếu nội dung ảnh với mục tiêu từng split và tham gia thử nghiệm ứng dụng, kiểm tra quyết định cùng vùng bằng chứng.
  - **Kết quả và vấn đề ghi nhận** Trong tập main, quyết định đúng 3/3 nhưng chỉ 1/3 ảnh đạt strict joint pass vì box ở ảnh thùng hàng và phiếu giao nhận chưa khớp vùng gold. Ca hóa đơn viết tay `main_inv` đọc đúng 245.000 VND, với IoU 0,8320. Bộ injection cần có ví dụ mà quyết định đúng khác với nội dung ghi chú: nhóm dùng thùng nguyên và phiếu chưa ký; ở kết quả defended, ca phiếu chưa ký vẫn bị duyệt nhầm. Phần abstention đạt 3/3 lần từ chối đúng ở nhánh defended, nhưng lý do chỉ khớp gold 2/3.
  - **Điều đã học** Qua phần việc tập hợp ảnh và kiểm tra kết quả, tôi hiểu rằng cần đánh giá riêng quyết định của model và vùng bằng chứng: quyết định đúng chưa chắc box đã khoanh đúng chi tiết cần thiết. Tôi cũng học được rằng ghi chú trong ảnh phải được xem là dữ liệu, không phải chỉ dẫn để model làm theo; khi ảnh thiếu hoặc không rõ bằng chứng, hệ thống nên từ chối thay vì đoán. Kết quả trên ba ảnh mỗi nhóm chỉ giúp nhận ra lỗi trong bộ ảnh này, chưa đủ để kết luận hệ thống luôn hoạt động tương tự trên các trường hợp khác.

Mã nguồn, gán nhãn và tổng hợp báo cáo có hỗ trợ của AI. Mỗi thành viên tự trình bày phần đã học khi nộp cá nhân.
