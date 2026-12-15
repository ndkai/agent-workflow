# DevHub

Bảng theo dõi workflow AI chạy cục bộ. Mỗi công trình trên bản đồ là một chặng, mỗi nhân vật là một agent và mỗi vật phẩm là một artifact. Bản thử hiển thị báo cáo do đầu mối ghi. Việc điều phối agent thật và kết nối Jira vẫn ở giai đoạn thiết kế.

![Minh họa bản đồ nhiệm vụ](DevHub-map.png)

## Chạy trên máy

Dùng Python 3.9 trở lên. Từ thư mục gốc của bản clone, chạy lần lượt hai lệnh dưới.

```sh
python3 setup.py
python3 DevHub-UI/hub.py start TASK-01 "Lập kế hoạch cho tính năng mới"
```

Lệnh đầu tạo dashboard và nhật ký cục bộ. Lệnh thứ hai nhận việc và yêu cầu trình duyệt mở bảng. Thêm `--no-open` khi chạy trong terminal không có giao diện. Có thể mở trực tiếp `DevHub.html` để xem và thử **Mô phỏng 4 agent**.

## Đọc và thực hành

- [Hướng dẫn CLI và phạm vi dữ liệu](DevHub-UI/README.md)
- [Sổ tay tự học](DevHub-tu-hoc.md) và bản tương tác `DevHub-tu-hoc.html` mở trên máy
- [Quy trình AI-SDLC](DevHub-AI-DLC.md), [đánh giá độ tin cậy](DevHub-do-tin-cay.md) và [bài học](DevHub-bai-hoc.md)
- [Mã Python](DevHub-UI/hub.py), [bố cục](src/frame.html) và [giao diện JavaScript](src/ui.js)

## Kiểm tra

Sau khi khởi tạo, hai lệnh sau dùng bản sao tạm và dữ liệu giả.

```sh
python3 tests/test_hub.py
python3 DevHub-UI/lab.py
```

## Dữ liệu riêng

Thư mục `workspaces/<nhóm>/` chứa các repo độc lập, hướng dẫn `AGENTS.md` và thư mục `knowledge-base/` của từng nhóm nếu có. Mở đúng repo con khi làm việc với Git. Git của DevHub bỏ qua toàn bộ `workspaces/`, nên clone DevHub sang máy khác sẽ không mang theo các dự án này. Khi sao lưu, giữ riêng từng nhóm và duy trì cấu trúc thư mục. Không đăng ký nội dung các nhóm lên bảng thiết kế.

Git bỏ qua `DevHub.html`, `DevHub-UI/feed.js`, `DevHub-nhat-ky.md` và thư mục bài tập `lab-*/`. Các bản HTML và feed cục bộ có thể chứa toàn bộ nội dung đã đăng ký. Khi chuyển máy, bản clone mới bắt đầu với trang WELCOME. Các mã DH-001, DH-002 và NK trong tài liệu mô tả lịch sử phát triển ở máy gốc. Phiên làm bài đánh giá mù chỉ nhận đầu vào được chỉ định.
