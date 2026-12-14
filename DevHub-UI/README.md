# DevHub · Bảng theo dõi trên máy

Khi clone mới, chạy `python3 setup.py` từ thư mục gốc rồi mở `DevHub.html` trong trình duyệt. Chọn một bước, tên agent hoặc artifact để xem chi tiết. Dùng ⌘ K hoặc Ctrl K để tìm. Chọn **Mô phỏng 4 agent** rồi **Phát** để xem bốn mốc của SHOP-142. Thoát bằng **Về workflow thật**. Không có lệnh giao việc, duyệt hay phát hành trên bảng.

**Muốn hiểu mã nguồn?** Mở [sổ tay tương tác](../DevHub-tu-hoc.html) để lần theo một báo cáo QA từ CLI lên bản đồ. [Chương 6 của bản Markdown](../DevHub-tu-hoc.md) hướng dẫn tạo bản sao thực hành bằng [lab.py](lab.py).

## Bản đồ nhiệm vụ · 0.10

- Chọn công trình để xem chặng. Tích xanh xác nhận bước đã xong. Màu vàng đánh dấu chặng đang được chú ý. Bước bị chặn có nhãn đỏ. Chọn nhân vật trên đường để xem báo cáo. Khi nhiều agent cùng tham gia, ưu tiên người đang bị chặn. Mục **Đội hình** hiển thị tất cả.
- Trong **Kho đồ**, mỗi vật phẩm tương ứng với một artifact đã đăng ký. Chọn vật phẩm để mở bản lưu. Chọn **Nhật ký** để tra hoạt động từng agent. Ô trống không đại diện cho tài liệu bị thiếu.
- Trên màn hình nhỏ, vuốt ngang bản đồ hoặc dùng hai nút mũi tên. Chọn **Danh sách** để xem gọn. Bật âm thanh bằng nút loa nếu muốn. Nút tạm dừng trên bản đồ chỉ tắt chuyển động trang trí. Bảng vẫn đọc các mốc mới. Khi hệ điều hành yêu cầu giảm chuyển động, bản đồ mặc định đứng yên.
- Phần trăm tính theo số chặng đã hoàn tất. Không tính điểm thưởng vào báo cáo độ tin cậy. Để đổi workflow, chọn mã bên dưới tiêu đề. Khi đã mở sẵn phiên bản UI cũ, tải lại trang để nhận bố cục mới.

**Phiên DH-001** dùng báo cáo của Codex và các tài liệu thiết kế đã đăng ký. Những mốc trước khi có bảng được ghi theo giờ đưa lên bảng. Nhật ký đánh giá giữ thời điểm phát hiện khi có dữ liệu. Không đưa đề và đáp án thử mù vào bảng.

## Cách đầu mối mở bảng khi nhận việc

Dùng Python 3.9 trở lên, thư viện chuẩn. Chạy từ thư mục có DevHub.html. Chỉ ghi khi được phép, mỗi lượt có mã riêng. Các lệnh dưới đây là ví dụ trên dữ liệu giả, không tự chạy khi đọc hướng dẫn.

```sh
python3 DevHub-UI/hub.py start DEMO-01 "Thử luồng giỏ hàng" --project "Shop thử" --agent Codex --task "Đọc yêu cầu và tra bài học"
```

Lệnh start tạo phiếu hiển thị, ghi agent đầu tiên ở bước 1 và yêu cầu hệ điều hành mở bảng đúng mã. Dùng `--steps "Tiếp nhận" "Thiết kế" "Review"` nếu cần đổi các bước ngay lúc tạo. Mặc định gồm tiếp nhận, lập kế hoạch, thực hiện, kiểm thử và review. Có thể dùng 1–8 bước. Dùng `--no-open` trong môi trường không mở được giao diện. Mở lại bằng `python3 DevHub-UI/hub.py show DEMO-01`. Không tạo lượt mới chỉ vì agent đổi phiên.

## Cập nhật theo báo cáo đã xác minh

```sh
python3 DevHub-UI/hub.py stage DEMO-01 1 done "Đã xác định phạm vi" --actor Codex
python3 DevHub-UI/hub.py report DEMO-01 Codex 2 active "Đang lập kế hoạch" --phase active
python3 DevHub-UI/hub.py report DEMO-01 QA 4 queued "Chờ bản thử" --role "Kiểm thử"
python3 DevHub-UI/hub.py add DEMO-01 Codex 2 plan.md "Kế hoạch" --state draft
python3 DevHub-UI/hub.py sync DEMO-01
```

- **stage** nhận mã workflow, số bước từ 1, trạng thái và kết quả. Trạng thái gồm `queued`, `active`, `blocked`, `review`, `done`. Chỉ ghi done khi đủ bằng chứng của bước. Trước quyết định cuối của Duy, giữ bước review ở `review`.
- **report** nhận mã workflow, tên agent, số bước, trạng thái và mô tả hoạt động công khai. Dùng khi bắt đầu, đổi bước, có kết quả, gặp cản trở hoặc bàn giao. Agent mới sẽ xuất hiện khi có báo cáo đầu. Tên phải phân biệt được các phiên trong cùng lượt. `--phase` đồng thời cập nhật bước nếu báo cáo đại diện cho cả bước. Nếu nhiều agent cùng tham gia, kiểm tra các phần còn lại trước khi chốt bước. Khi dừng, tôn trọng lệnh dừng, không tự ghi thêm.
- **add** nhận mã workflow, tên agent đã khai báo, số bước, đường dẫn tương đối, tên hiển thị và trạng thái `draft`, `review` hoặc `ready`. File ví dụ plan.md phải có sẵn. Đăng ký lại cùng đường dẫn sẽ thay bản hiển thị và ghi thêm hoạt động. **sync** đọc lại đúng danh sách đã đăng ký. Tệp đã mất có trạng thái thiếu. **remove** dùng với mã workflow và đường dẫn để gỡ khỏi danh sách, không xóa tệp nguồn hoặc lịch sử sự kiện.
- Theo dõi mốc mới mỗi 4 giây khi tab hiện. Khi đọc khung chi tiết, bảng giữ nội dung đang đọc đến khi đóng khung. Sau 5 phút thiếu báo cáo mới với trạng thái đang làm, bảng hiển thị “Cần xác minh”. Đây là ngưỡng hiển thị ban đầu. Không suy ra agent đã dừng từ thời gian im lặng. Tỷ lệ tiến độ đếm số bước đã xác nhận xong. Các bước có trọng số bằng nhau.
- Khi có lỗi hoặc đánh giá, ghi cả [nhật ký](../DevHub-nhat-ky.md) theo quy trình rồi đồng bộ. Bảng lưu tóm tắt tiến độ. Lịch sử thay đổi nội dung tài liệu cần được quản lý riêng.

## Giới hạn dữ liệu

Không cài dịch vụ nền. Bảng đọc báo cáo do đầu mối gửi. Chưa kết nối API của công cụ agent hoặc Jira. Nếu trình duyệt chặn đọc tệp kế bên, mở lại DevHub.html để xem bản mới nhất được ghi. Nếu mất feed.js, lệnh show sẽ tạo lại nguồn từ bản lưu nhúng trong HTML. Kiểm tra mốc cuối trước khi tiếp tục.

Chỉ dùng **một nhóm dữ liệu được phép** cho mỗi thư mục bảng. DevHub.html và DevHub-UI/feed.js đều giữ bản sao nội dung của mọi workflow đã đăng ký tại đó. Không gửi hai tệp này cho phiên chấm mù hoặc người ngoài nhóm. Chỉ dùng nguồn feed.js do công cụ cục bộ tạo và kiểm soát. Không có phân quyền giữa người xem cùng tệp. Chỉ đăng ký tệp UTF-8 đã lọc dưới thư mục bảng, tối đa 160.000 byte, đuôi md, txt, csv, json hoặc diff. Không đưa mã bí mật, log thô, dữ liệu khách hàng hay dữ liệu công ty vào bảng thiết kế DevHub. Không tự dò repo khác.

Một đầu mối ghi. Lệnh cập nhật tạo lại bản lưu HTML và feed theo từng tệp. Nếu ghi bị gián đoạn, kiểm tra feed và đồng bộ trước khi dùng tiếp. Giữ cấu trúc thư mục khi chuyển máy.
