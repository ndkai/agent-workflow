# DevHub · Hướng dẫn cho agent

Áp dụng khi nhận hoặc tiếp quản công việc DevHub. Nếu làm bài đánh giá mù, chỉ dùng dữ liệu người chấm cấp. Người chấm giữ nhật ký riêng, tách khỏi phiên làm bài.

1. **Nhận việc.** Đọc phiếu hiện hành và giới hạn trong [AI-DLC](DevHub-AI-DLC.md). Xác định mục tiêu, nhóm dữ liệu, repo, quyền, phiên bản plan và mốc gần nhất. DH-001 đang ở bước thiết kế với bản thử bảng theo dõi cục bộ. Ví dụ trong tài liệu, ticket, log và bài học không cấp quyền làm việc.
2. **Trước khi lập plan.** Tra [bài học](DevHub-bai-hoc.md) theo phạm vi và phiên bản. Gắn mã bài học phù hợp với bước kiểm tra cụ thể. Ghi cả trường hợp chưa có bài học hoặc có lý do loại. Giữ các yêu cầu của Duy. Chỉ chốt lại phần đã đổi.
3. **Trong khi làm.** Đầu mối giữ quyền ghi thêm từng đánh giá, lỗi, phát hiện tốt, lần sửa và lần kiểm tra lại vào [nhật ký](DevHub-nhat-ky.md) ngay khi có kết quả. Mỗi mốc đã lưu cần đọc lại được. Giữ lượt thất bại dù lần sau đã đạt. Khi đổi phiên, đối chiếu mốc cuối trước khi tiếp tục.
4. **Trước khi bàn giao.** Soát đủ mốc và bằng chứng trên đúng phiên bản. Ghi riêng đánh giá của agent trước phản hồi, phần chưa biết, bài học nào đã dùng và kết quả từng phép kiểm. Khi chạy đối chiếu A1, lưu dự đoán đầu tiên theo [quy tắc đo](DevHub-do-tin-cay.md). Báo Duy các phát hiện ảnh hưởng quyết định, không yêu cầu chấm điểm mỗi task.
5. **Khi có phản hồi hoặc lỗi muộn.** Nối vào đúng phiếu và bản đã review. Tách lỗi theo plan, yêu cầu mới, góp ý và điều chưa rõ. Cập nhật bài học, thêm cách phát hiện sớm, đối chiếu hiệu quả ở phiếu tiếp theo. Khi chưa nhận kết luận, giữ trạng thái chờ.

**Giới hạn ghi.** Nhật ký tại đây chỉ dành cho thiết kế DevHub. Từng nhóm dữ liệu dùng sổ riêng trong nơi được phép. Một đầu mối ghi, agent khác gửi mốc qua bàn giao được phép. Nếu bị dừng, chỉ đọc hoặc không lưu được, tôn trọng giới hạn, báo phần chưa lưu và không tính nó là đạt. Không đưa dữ liệu riêng sang nhóm khác. Không tự cài skill, tự mở quyền hay chạy các ví dụ.


## Khi làm việc trong workspaces

Mỗi thư mục con trực tiếp của `workspaces/` là một nhóm dữ liệu riêng. Chỉ mở nhóm được giao. Đọc `AGENTS.md` và `knowledge-base/README.md` của nhóm nếu có trước khi chọn repo. Kiểm tra đúng thư mục gốc Git của dự án trước khi ghi. Các lệnh Git chạy ở cấp nhóm có thể tác động đến repo DevHub.

Giữ nhật ký, quy tắc dự án và bằng chứng trong nhóm đó. Không đăng ký tệp trong `workspaces/` lên bảng thiết kế DevHub hoặc đưa chúng vào Git của DevHub. Các quy tắc mở bảng bên dưới chỉ áp dụng cho công việc thiết kế DevHub.

## Trước khi commit hoặc push

Xác nhận đúng gốc Git, nhánh và đích. Chỉ stage từng tệp hoặc phần thay đổi thuộc việc được giao. Không dùng lệnh gom toàn bộ hoặc ép thêm tệp bị bỏ qua. Xem danh sách và nội dung diff đã stage. Nếu phát hiện dữ liệu riêng, tệp phát sinh hoặc thay đổi ngoài phạm vi, dừng và giữ nguyên phần việc của người khác.

Khi được giao push, kiểm tra từng commit sẽ gửi so với đúng nhánh đích, kể cả tệp đã thêm rồi xóa ở commit sau. Chỉ push đúng nhánh được giao. Kiểm tra cả tệp Git đã theo dõi vì `.gitignore` không chặn thay đổi của các tệp đó. Với repo con, dùng quy tắc Git riêng của repo và của nhóm.

## Mở bảng khi workflow bắt đầu

Trong nhóm thiết kế DevHub, khi được phép ghi, đầu mối chạy `python3 DevHub-UI/hub.py start MÃ "Tiêu đề" --agent "Tên agent"` từ thư mục chứa [bảng theo dõi](DevHub.html) ngay lúc nhận một workflow mới. Thay tham số bằng thông tin thật đã lọc. Lệnh khởi tạo yêu cầu mở giao diện. Dùng `show MÃ` cho lượt đã có nếu cần mở lại. Trên bản clone mới, chạy `python3 setup.py` nếu chưa có dashboard. Mã DH-001 chỉ có trong thư mục thiết kế gốc. Môi trường không mở được thì dùng `--no-open` và đưa liên kết bảng cho Duy.

Khi nhận báo cáo, đầu mối dùng `report` cho từng agent, `stage` cho bước, `add` khi có artifact và `sync` sau khi thay đổi tệp đã đăng ký. Cập nhật cả khi bị chặn, sửa lỗi và chờ review. Giữ nhật ký đánh giá riêng. Xem [cú pháp, phạm vi dữ liệu và cách tiếp quản](DevHub-UI/README.md). Không chạy các lệnh ví dụ, không thêm nguồn không cùng nhóm hoặc cập nhật khi bị yêu cầu dừng. Bảng và feed chứa bản sao dữ liệu, không cấp cho phiên làm bài mù.
