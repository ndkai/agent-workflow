# DevHub · Bài học cho lần làm tiếp theo

**Bản 0.10 · 13/12/2026** · [Cách nhận việc](AGENTS.md) · [Nhật ký nguồn](DevHub-nhat-ky.md) · [Đo hiệu quả](DevHub-do-tin-cay.md)

## Chọn đúng bài học

Bắt đầu từ yêu cầu mới nhất. Xác định nhóm dữ liệu được phép, dự án, loại việc, bước đang làm và phiên bản liên quan. Chỉ tra mục đúng phạm vi. Ghi mã, phiên bản và phép kiểm vào plan. Ghi lý do nếu một mục có vẻ phù hợp nhưng không dùng. Khi không có mục nào phù hợp, ghi “chưa có bài học liên quan”. Ưu tiên lỗi nghiêm trọng hoặc từng lọt tới người dùng. Không cần đưa toàn bộ lịch sử vào prompt.

Các dòng dưới đây là bản rút gọn được dùng trong thiết kế DevHub. **Yêu cầu** do Duy nêu có hiệu lực trong đúng phạm vi. **Đề xuất** là cách kiểm tra rút từ quan sát, cần đo thêm trước khi kết luận có hiệu quả. Dòng không ghi phiên bản đang ở v1. Khi cập nhật, tăng phiên bản và ghi lý do vào sổ.

| Mã và nguồn | Khi nào dùng | Việc agent làm và bằng chứng cần giữ | Giới hạn |
|---|---|---|---|
| BH-01 · Yêu cầu · NK-001, NK-005 | Ý tưởng, Jira, tiếp quản hoặc đổi phạm vi | Ghi mức công việc từng phần. Nếu chỉ nghiên cứu, dừng ở tài liệu. Nếu đã chốt plan, tiếp tục trong phạm vi, đưa Duy review cuối. | Không tự chạy repo chỉ vì nó xuất hiện trong ví dụ. Không hỏi lại quyết định cũ còn hiệu lực. |
| BH-02 · Đề xuất · NK-002, NK-003 | Soạn hoặc sửa bài đánh giá | Đối chiếu từng dữ kiện cần để kết luận với phần người làm được thấy. Thử lại bằng phiên chỉ có đầu vào. | Giữ ca cố ý mơ hồ. Cách ly bộ chấm, lời giải, lịch sử và sổ chứa gợi ý khỏi phiên thi. |
| BH-03 · Yêu cầu · NK-004 | Chọn skill bên ngoài | Xác minh nguồn, sao kèm ngày và đánh giá độc lập đúng skill. Soát quyền và phiên bản theo AI-DLC mục 4.3. | Chưa đủ bằng chứng thì giữ trạng thái chưa duyệt, kể cả khi repo rất phổ biến. |
| BH-04 v2 · Yêu cầu · NK-006, NK-013, NK-014 | Đánh giá kết quả hoặc cân nhắc tự động hóa | Lưu bản đầu, bằng chứng còn thiếu, đánh giá sau đó và lỗi muộn. Đối chiếu quy trình với mẫu bàn giao. A0 ghi đánh giá, A1 thêm dự đoán trước review. | Dữ liệu giả, thiếu review hoặc đổi phiên bản không chứng minh đủ tin cậy để nâng quyền. |
| BH-05 · Yêu cầu · NK-007 | Thay đổi ảnh hưởng luồng mobile | Chốt integration test cho từng nền tảng bị ảnh hưởng. Khi cần API, đối chiếu app với backend thử đúng bản. | Mock chỉ chứng minh phần mô phỏng. Không áp test app cho việc chỉ sửa tài liệu. |
| BH-06 · Yêu cầu · NK-008 | Thay đổi ảnh hưởng hành trình người dùng, kể cả chỉ sửa BE | Ghi kết quả nghiệp vụ mong muốn trước khi chạy. Kiểm tra E2E từ thao tác tới trạng thái cuối trên từng nền tảng. | Báo riêng với integration test. Thiếu một nền tảng bắt buộc thì chưa đủ bằng chứng. |
| BH-07 · Yêu cầu · NK-009, NK-010 | Mọi phiếu và mọi lần bàn giao | Ghi từng mốc cùng nguồn, liên kết lần sửa với lỗi, kiểm tra lại và xem bài học có hữu ích ở lần sau. | Chỉ ghi trong phạm vi được phép. Lỗ hổng lịch sử phải được báo rõ. |
| BH-08 v2 · Đề xuất · NK-022, NK-023, NK-028, NK-029 | Sửa giao diện dashboard | Tách tên lớp icon khỏi tên lớp bố cục. So khớp số mục với dữ liệu. Khi thử chuỗi HTML giả, kiểm tra đúng vùng văn bản nhận dữ liệu. Đối chiếu ảnh hợp lệ với danh mục hình đã nhúng. | Kiểm tra DOM chưa xác nhận bố cục trình duyệt hoặc tương tác trên thiết bị. |

## Từ một phát hiện đến một phép kiểm

1. **Xác định sự kiện.** Ghi điều mong đợi theo plan, thực tế, tác động, nơi phát hiện và đường dẫn bằng chứng đã lọc. Ghi nguyên nhân là “chưa rõ”, “giả thuyết” hoặc “đã xác nhận” kèm cách xác nhận. Phân biệt lỗi sản phẩm, quy trình, dữ liệu kiểm thử, hạ tầng và kết quả bất ổn.
2. **Xử lý trong phạm vi.** Liên kết bản sửa với sự kiện gốc. Chạy lại kiểm tra liên quan khi được phép. Khi có thể, thêm ca hồi quy bắt được lỗi trước sửa và đạt sau sửa. Thử thêm một trường hợp gần giống nhưng đúng để phát hiện báo động nhầm. Phát hiện tích cực cũng cần chỉ rõ cách kiểm đã giúp ích.
3. **Đưa vào lần sau.** Nếu có hành động phòng ngừa cụ thể, tạo hoặc cập nhật một dòng cùng nguyên nhân trong đúng dự án. Bài học mới ở trạng thái đề xuất. Thử trong phạm vi cho phép ngay ở phiếu phù hợp kế tiếp. Không biến giả thuyết thành yêu cầu bắt buộc. Gắn phiên bản áp dụng, ngoại lệ và điều kiện phải xem lại.
4. **Xác minh hiệu quả.** Đánh dấu phép kiểm đã bắt lỗi, đã chạy và không thấy lỗi, báo nhầm, bỏ sót, bỏ qua có lý do hoặc chưa biết. Tách trường hợp lỗi tái diễn nhưng được phát hiện sớm khỏi lỗi lọt đến review. Chỉ ghi “đã kiểm chứng” nếu đạt tiêu chí so sánh định trước trong [mục 4 về độ tin cậy](DevHub-do-tin-cay.md). Chưa đủ mẫu thì giữ đề xuất.
5. **Rút lại khi cần.** Khi thay đổi hợp đồng, công cụ hoặc có phản ví dụ, tạm ngừng đề xuất bị ảnh hưởng, ghi lý do, giữ lịch sử, quay lại cách kiểm còn hiệu lực và thử lại. Chỉ thay đổi yêu cầu của Duy theo quyết định mới của Duy. Một kết quả tốt không tự cấp quyền hay sửa hướng dẫn chung.

## Mẫu ghi tại từng mốc

Dùng sổ của đúng nhóm. Mỗi phiếu có mã, mục tiêu, phiên bản plan, repo hoặc tài liệu, mức rủi ro và phiên bản quy trình. Mỗi lần thêm một dòng theo [nhật ký](DevHub-nhat-ky.md).

| Mốc | Bản và nguồn | Phân loại | Quan sát và tác động | Xử lý, bằng chứng hoặc việc còn mở |
|---|---|---|---|---|
| Mã duy nhất, giờ kèm múi giờ | Phiếu, bản, lần làm, agent hoặc người đánh giá | Nhận việc, kiểm tra, lỗi, sửa, kiểm tra lại, review, thay đổi yêu cầu, dừng hoặc đính chính | Tiêu chí, kỳ vọng, kết quả, ảnh hưởng và mức xác nhận nguyên nhân | Mã mốc gốc, cách sửa, bằng chứng, mã bài học và phiên bản, kết quả áp dụng, bước tiếp |

Một lượt chạy cả bộ test có thể ghi một mốc tổng hợp kèm báo cáo và từng lỗi riêng. Khóa chống trùng gồm nhóm, phiếu, phiên bản, lần chạy và mã sự kiện nguồn. Không có mã nguồn thì cấp mã lúc nhận, dùng lại khi gửi lại. Các lần thử lại có mã lần chạy mới nhưng vẫn thuộc cùng phiếu. Ghi nhận đính chính bằng mốc mới trỏ về mốc gốc. Khi đổi agent, so mốc cuối đã lưu với bằng chứng hiện có, bổ sung phần có thể xác minh và đánh dấu phần thiếu.

Chỉ lưu tóm tắt cần thiết và tham chiếu được phép. Không chép token, dữ liệu khách hàng, toàn bộ hội thoại hay log thô. Không tự chuyển bài học riêng của công ty sang dự án cá nhân. Nếu cần dùng chung, chỉ dùng bản khái quát đã được phép chia sẻ.
