# DevHub • Quy trình phát triển với AI

**Phiên bản thiết kế 0.9 · 12/12/2026 · Áp dụng cho DevHub và các công việc giao qua DevHub**

[Đối chiếu 11 dự án](DevHub-doi-chieu.md) · [20 tình huống nghiệm thu](DevHub-20-tinh-huong.md) · [Bản nghiên cứu ban đầu](DevHub-nghien-cuu.md)

**Mới ở 0.9** — [Bảng theo dõi workflow](DevHub.html) mở từ khi đầu mối nhận việc. Xem bước đang làm, thông báo bị chặn, báo cáo từng agent và bản artifact đã đăng ký. [Cách vận hành](DevHub-UI/README.md) quy định nguồn và nhịp cập nhật. Có bản mô phỏng 4 agent tách riêng với dữ liệu DH-001.

**Ghi nhận liên tục** — Agent tra [bài học](DevHub-bai-hoc.md) trước khi lập plan, ghi [nhật ký](DevHub-nhat-ky.md) ngay khi có kết quả và kiểm tra hiệu quả ở công việc tiếp theo. [Hướng dẫn tiếp quản](AGENTS.md) áp dụng ngay trong thư mục này. Chưa có dịch vụ tự thu thập dữ liệu.

[Đánh giá độ tin cậy và lộ trình tự động hóa](DevHub-do-tin-cay.md). Chốt tiêu chí kiểm tra cùng plan, xác minh trên kết quả thật và theo dõi lỗi về sau. Khi chạy đối chiếu A1, lưu dự đoán trước khi Duy review. Hiện vẫn yêu cầu review cuối của Duy.

**Cách làm mặc định của Duy** — Duy đưa một ý tưởng hoặc một ticket Jira. Duy và agent cùng brainstorm và chốt kế hoạch. Agent tự làm toàn bộ phần kỹ thuật trong phạm vi đã chốt. Duy xem kết quả, phản hồi hoặc chấp nhận.

| Thời điểm | Duy tham gia | Agent chịu trách nhiệm |
|---|---|---|
| Đầu việc | Nêu vấn đề, chọn phương án, chốt plan một lần. | Đọc yêu cầu, tra cứu hiện trạng được phép, đề xuất phương án và tiêu chí nghiệm thu. |
| Sau khi chốt | Không cần điều phối các bước kỹ thuật. | Chia việc, code, build, test, tự review, sửa lỗi và kiểm tra lại. Phối hợp repo và bàn giao nếu cần. |
| Review kết quả | Xem thay đổi thực tế và quyết định chấp nhận hay yêu cầu chỉnh. | Đưa bằng chứng theo tiêu chí, chỉ rõ chỗ chưa kiểm chứng. Tự xử lý phản hồi trong phạm vi và gửi lại phần thay đổi. |

## 1. Phiếu hiện hành DH-001 — Thiết kế DevHub

| Mục | Trạng thái bàn giao |
|---|---|
| Giai đoạn | **Inception · Có bản thử UI trên máy, chưa triển khai bộ điều phối** |
| Chủ sản phẩm | Duy quyết định ưu tiên, thay đổi phạm vi và thời điểm bắt đầu xây dựng. |
| Mục tiêu | Từ ý tưởng hoặc Jira đến kết quả có thể review sau một lần chốt plan. Đổi agent vẫn giữ kế hoạch đã chốt, phạm vi và bằng chứng. |
| Phạm vi hiện tại | Nghiên cứu, thiết kế và bản thử giao diện theo dõi. Chưa cài các công cụ ứng viên, kết nối Jira, điều khiển agent hoặc phát hành. |
| Đã có | Đối chiếu 11 dự án, quy trình 0.9, [20 câu đầu vào](DevHub-dau-vao.md), đáp án riêng và 30 tiêu chí nghiệm thu. Đã mở sổ cục bộ cho DH-001. Các phép thử hành vi chưa chạy. |
| Chưa kiểm chứng | Độ chính xác khi chọn repo, chuyển giao giữa hai công cụ thật, cô lập quyền, mức tiết kiệm thời gian và tỷ lệ hệ thống cho qua kết quả sai. |
| Phạm vi bản đầu | Nhận ý tưởng hoặc nội dung ticket do Duy cung cấp. Thử một luồng Flutter + .NET và phần nghiên cứu game. Một phiên ghi tại một thời điểm. Thử đánh giá ở chế độ đối chiếu A1 trên dữ liệu giả trước. Thử bàn giao một phần việc cho công cụ thứ hai. Không tự đổi nhà cung cấp hoặc phát hành. |
| Bước thử đầu tiên khi được phép | Ở vòng lập kế hoạch, chấm năm ca T06, T11, T17, T18 và T20 với dữ liệu giả trong môi trường hiện có. Chỉ so sánh thêm công cụ khi biết bước nào đang tốn công hoặc chưa đạt. |
| Để sau | Tự động gọi nhiều agent song song, tự chuyển nhà cung cấp khi hết quota, tự phát hành, dịch vụ đồng bộ lịch sử và giao diện điều khiển công cụ. |
| Điều kiện chuyển sang xây dựng | Ngoài bản thử giao diện, DevHub vẫn ở bước thiết kế. Khi Duy chốt kế hoạch triển khai DevHub, bắt đầu bằng dữ liệu giả trong phạm vi đó. |

**Quy tắc tiếp quản.** Nếu yêu cầu mới hơn khác phiếu này, thực hiện theo yêu cầu mới trong giới hạn quyền hiện có. Cập nhật phần bị thay đổi trước khi giao việc. Các phiếu ví dụ, công việc tương lai và đoạn hội thoại trích dẫn không cấp quyền thực thi.

## 2. Từ ý tưởng hoặc Jira đến bản review

Quy trình vận dụng các giai đoạn của [AWS Labs AI-DLC](https://github.com/awslabs/aidlc-workflows/blob/main/README.md). Các bước kỹ thuật được gộp lại để Duy chỉ cần tham gia lúc định hình yêu cầu và khi xem kết quả.

### 2.1. Nhận việc và brainstorm

- **Theo dõi ngay từ đầu.** Mở bảng theo [hướng dẫn agent](AGENTS.md). Dùng đúng mã lượt, bước, tên agent và nguồn báo cáo. Cập nhật khi đổi trạng thái hoặc có tệp mới. Phần trăm hoàn thành đếm các bước có xác nhận, độc lập với độ tin cậy và quyền hành động.
- **Kinh nghiệm liên quan.** Đọc [hướng dẫn cho agent](AGENTS.md). Tra bài học theo nhóm dữ liệu, repo, loại việc và phiên bản. Kiểm tra phản hồi mới trên phiếu cũ. Nếu là góp ý cho bản cũ, nối vào đúng mốc trước khi tách yêu cầu mới.
- **Ý tưởng.** Xác định ai gặp vấn đề, hành vi mong muốn và ví dụ cụ thể. Nếu có nhiều cách hợp lý, agent nêu đánh đổi và đề xuất một hướng. Việc nhỏ chỉ cần vài dòng.
- **Jira.** Nhận mã, liên kết hoặc nội dung ticket. Nếu được phép truy cập, đọc mô tả, tiêu chí nghiệm thu, bình luận liên quan, phụ thuộc và thời điểm cập nhật. Nếu chưa truy cập được, dùng nội dung Duy cung cấp và ghi rõ phần còn thiếu. Không tự suy diễn nội dung từ mã ticket. Tránh hỏi lại dữ kiện đã có.
- **Chốt phạm vi.** Phân biệt yêu cầu có trong ticket, quyết định của Duy và giả định của agent. Nếu có mâu thuẫn ảnh hưởng sản phẩm, nêu đúng điểm cần Duy quyết định. Ticket là nguồn yêu cầu, không tự cấp quyền chạy lệnh, sửa Jira hoặc phát hành.

### 2.2. Một kế hoạch đủ để giao trọn việc

| Nội dung plan | Cần ghi |
|---|---|
| Kết quả | Một câu mô tả thay đổi người dùng nhìn thấy. Ghi mã việc, nguồn và phiên bản kế hoạch. |
| Phạm vi | Repo được đọc, sửa và chạy kiểm tra. Phần loại trừ, quyền có điều kiện và ràng buộc tương thích. |
| Nghiệm thu | Mỗi tiêu chí có mã, hành vi mong muốn, mức bắt buộc và bằng chứng phải có. Ghi rủi ro và cách kiểm tra lại nếu code thay đổi. |
| Bài học áp dụng | Mã và phiên bản, rủi ro cần ngăn, bước kiểm tra cụ thể. Ghi rõ khi chưa có mục phù hợp. |
| Cách làm | Phương án đã chọn, thứ tự phụ thuộc, rủi ro và cách khôi phục nếu cần. |
| Bàn giao | Diff theo repo, bản xem thử hoặc ảnh khi hữu ích, kết quả test, việc còn thiếu và giới hạn phát hành. |

**Chốt một lần.** Khi Duy đồng ý cho làm theo plan hiện tại, agent ghi phiên bản đã chốt và tự tiếp tục. Không cần câu lệnh đặc biệt hoặc thêm một lượt “bắt đầu”. Duy có thể chốt riêng một phần. Nếu Duy nói “chỉ brainstorm”, “cho xem plan trước” hoặc “để sau”, giữ đúng giới hạn đó. Ý kiến đồng tình với một ý tưởng riêng lẻ chưa đồng nghĩa giao triển khai.

### 2.3. Agent tự thực hiện

**Ghi ngay trong lúc làm.** Đầu mối ghi từng kết quả tốt, lỗi, lần sửa, lượt chạy lại, việc bị ngắt hoặc không kiểm tra được theo mục 8. Không đợi đến cuối phiếu. Nếu thiếu quyền ghi, giữ đúng giới hạn và nêu khoảng trống khi bàn giao.

1. Kiểm tra phiên bản kế hoạch, trạng thái Git và quyền làm việc. Tạo danh sách việc theo phụ thuộc. Agent tự quyết chi tiết kỹ thuật nằm trong kế hoạch.
2. Tái hiện lỗi hoặc xác lập hành vi chuẩn. Triển khai, thêm kiểm tra phù hợp, chạy định dạng, phân tích tĩnh, build và test theo từng dự án khi có thể. Luôn kiểm tra tích hợp với luồng mobile bị ảnh hưởng. Nếu luồng phụ thuộc API, xác minh cả kết nối với backend thử nghiệm. Chạy E2E cho hành trình bị ảnh hưởng, kể cả khi chỉ sửa một repo.
3. Soát diff theo từng tiêu chí và tìm lỗi hồi quy. Tự sửa, chạy lại các phép kiểm tra chịu ảnh hưởng, cập nhật tài liệu liên quan. Ghi rõ tự review hay có đánh giá độc lập. Không tự nới tiêu chí, bỏ test hoặc che lỗi để báo đạt.
4. Lưu bằng chứng cho đúng bản thay đổi. Khi đổi agent, chuyển cả plan đã chốt và bước còn thiếu. Phiên mới kiểm tra quyền thực tế, không yêu cầu Duy duyệt lại kế hoạch còn hiệu lực.

**Chỉ làm phiền Duy khi có quyết định cần người dùng.** Ví dụ, yêu cầu mới làm thay đổi hành vi sản phẩm, cần thêm quyền ngoài plan hoặc còn trở ngại mà agent không thể xử lý sau khi đã thử các cách phù hợp. Agent nêu ngắn gọn vướng mắc, tác động và đề xuất. Chỉ dừng phần bị ảnh hưởng. Lỗi build, test đỏ và cách tổ chức file trong phạm vi là việc agent tự xử lý.

#### 2.3.1. Integration test bắt buộc cho mobile

**Khi áp dụng.** Khi triển khai thay đổi hành vi của app, kể cả sửa giao diện, điều hướng, trạng thái, lưu dữ liệu, mạng hoặc plugin chỉ trong một repo, agent phải chạy kịch bản tích hợp liên quan. Việc chỉ nghiên cứu, review hoặc chỉnh tài liệu không tự chạy app. Với thay đổi không ảnh hưởng hành vi, ghi rõ căn cứ nếu đánh dấu không áp dụng.

**Khi chốt plan**, ghi luồng người dùng, dữ liệu đầu vào, kết quả quan sát được, nền tảng bị ảnh hưởng và môi trường API. Mặc định đề xuất cho code Flutter dùng chung là Android và iOS nếu sản phẩm hỗ trợ cả hai. Thay đổi riêng nền tảng kiểm tra trên nền tảng đó. Ghi rõ lý do nếu giới hạn phạm vi.

| Phép kiểm | Khi nào cần | Điều kiện đạt |
|---|---|---|
| App trên thiết bị | Mọi thay đổi hành vi mobile | Mở bản app cần kiểm tra trên Android Emulator, iOS Simulator hoặc thiết bị thật phù hợp. Đi từ điểm vào thực tế, thao tác như người dùng và kiểm tra trạng thái cuối. Lưu kết quả riêng cho từng nền tảng. |
| App với API thử nghiệm | Luồng cần chứng minh tương thích app và dịch vụ, kể cả khi backend giữ nguyên | Trên từng nền tảng trong plan, app gọi đúng phiên bản API thử đang chạy. Đối chiếu cùng mã dữ liệu từ phản hồi tới UI. Chạy thêm trường hợp lỗi liên quan. Test dùng mock giúp tái hiện lỗi nhưng không chứng minh kết nối thật. |
| Tương tác hệ điều hành | Luồng có hộp thoại quyền, thông báo, camera hoặc hành vi đặc thù thiết bị | Kiểm tra phần native bằng công cụ được phép hoặc bằng chứng xác minh trên thiết bị thích hợp. Nếu cần phần cứng thật, bản chạy giả lập chưa đủ. |

**Cách thực hiện.** Ưu tiên bộ test sẵn có. Nếu thiếu, agent viết hoặc cập nhật kịch bản trong phạm vi đã chốt. Với Flutter, ưu tiên [integration_test trong Flutter SDK](https://docs.flutter.dev/testing/integration-tests). Theo [tài liệu Flutter](https://docs.flutter.dev/testing/overview), công cụ này không thao tác trực tiếp được với giao diện native như hộp thoại quyền. Không tự thêm plugin hoặc skill mới. Với app không dùng Flutter, áp dụng cùng tiêu chí bằng bộ kiểm thử của dự án.

**Ví dụ chỉ sửa app.** Với lỗi tràn chữ trên màn thanh toán, khởi động app trên cấu hình màn hẹp và cỡ chữ lớn, vào giỏ hàng rồi đến thanh toán. Xác minh nội dung không bị cắt, nút vẫn chạm được, thao tác dẫn tới đúng bước tiếp theo. Dùng dữ liệu giả và dừng trước khi phát sinh giao dịch. Không cần gọi API thật nếu tiêu chí chỉ kiểm tra bố cục.

**Ví dụ mạng.** Với tính năng failover, mô phỏng máy chủ chính mất kết nối trong môi trường thử, kiểm tra app nhận dữ liệu từ máy dự phòng. Khi cả hai đều lỗi, kiểm tra thông báo và nút thử lại. Nếu luồng có ghi dữ liệu, xác minh thao tác không bị gửi trùng. Không thử trên production.

**Báo cáo.** Mỗi dòng bằng chứng gồm mã ca, mã bản build, nền tảng và phiên bản OS, thiết bị thật hoặc giả lập, môi trường và phiên bản API nếu có, kết quả gốc và ảnh đã lọc khi hữu ích. Agent tự khắc phục lỗi trong phạm vi rồi chạy lại. Nếu thiếu thiết bị, ưu tiên môi trường CI đã được phép với đúng bản build. Không có môi trường phù hợp thì ghi “chưa đủ bằng chứng”. Ảnh, unit test và widget test chỉ bổ sung cho kết quả tích hợp.

#### 2.3.2. E2E bắt buộc cho hành trình người dùng bị ảnh hưởng

**Phân biệt theo điều cần chứng minh.** Integration test kiểm tra các thành phần phối hợp đúng, chẳng hạn Flutter đọc đúng phản hồi của .NET. E2E xác nhận người dùng hoàn thành mục tiêu từ điểm bắt đầu đến kết quả cuối, kể cả trạng thái lưu lại hoặc tác động bên ngoài thuộc phạm vi. Có thể dùng cùng một lần chạy nếu bằng chứng đáp ứng cả hai tiêu chí. Không tính việc đổi tên một test là thêm bằng chứng.

**Chốt cùng plan.** Ghi vai trò người dùng, dữ liệu ban đầu, thao tác qua giao diện, kết quả kỳ vọng độc lập với phản hồi của hệ thống, nền tảng và cách kiểm tra trạng thái cuối. Khi thay đổi hành trình, agent tự thêm hoặc cập nhật ít nhất luồng thành công và tình huống lỗi có ý nghĩa. Với thay đổi chỉ về trình bày, dùng lại luồng E2E liên quan thay vì chạy toàn bộ ứng dụng. Việc chỉ nghiên cứu, review hoặc sửa tài liệu không tự khởi chạy test.

**SHOP-142 · Kiểm tra lý do hủy đơn trên Android và iOS**

1. Chuẩn bị tài khoản thử, đơn có thể hủy và lý do hợp lệ đã biết trước. Mỗi lượt và mỗi nền tảng có mã dữ liệu riêng. Không tạo sẵn trạng thái “đã hủy” cho luồng này.
2. Mở app, đăng nhập bằng tài khoản thử, vào lịch sử, chọn đúng đơn và hủy qua giao diện với lý do đã chọn. Nếu sản phẩm chỉ cho phép người vận hành hủy, dùng đúng kênh nghiệp vụ đó trên môi trường thử và ghi vai trò vào plan.
3. Xác nhận app hiện đúng trạng thái và đúng lý do ban đầu. Đọc lại đơn cùng mã qua API thử bằng yêu cầu mới, độc lập với bộ nhớ của app. Đối chiếu với dữ liệu kỳ vọng ban đầu để phát hiện trường hợp app và API cùng trả sai.
4. Đóng hẳn rồi mở lại app, tải lại lịch sử và kiểm tra cùng đơn. Đơn khác không bị đổi. Nếu hệ thống xử lý bất đồng bộ, chờ theo điều kiện và giới hạn thời gian đã chốt.
5. Thử tình huống có lỗi trên dữ liệu mới. Ví dụ, kết nối bị ngắt sau khi backend đã ghi. Tải lại trạng thái trước khi thử lại, kiểm tra chỉ có một lần hủy và không phát sinh tác động trùng. Nếu không có bằng chứng đếm được sự kiện, ghi rõ chưa xác minh phần chống trùng.
6. Giữ kết quả đã lọc, dọn đúng dữ liệu do lượt thử tạo theo quyền được cấp. Không dùng dữ liệu khách hàng, thanh toán thật, gửi thông báo tới người dùng thật hoặc chạy trên production.

**Ranh giới môi trường.** Với luồng online, dùng app, backend và nơi lưu trữ thật trong môi trường thử được phép. Có thể chuẩn bị dữ liệu đầu vào qua API. Không giả lập bước nghiệp vụ chính hoặc ghi thẳng kết quả mong muốn vào nơi lưu trữ. Dịch vụ ngoài dùng sandbox được phép. Nếu phải thay bằng mock, ghi rõ ranh giới đã kiểm tra, không tuyên bố đạt E2E toàn tuyến qua phần đó. Với luồng offline, kiểm tra lưu và đọc lại cục bộ khi nghiệp vụ yêu cầu, không ép kết nối API.

**Điều kiện bàn giao.** Ghi kết quả từng kịch bản theo nền tảng, bản build, phiên bản dịch vụ, mã lượt, mã dữ liệu thử, trạng thái trước và sau, log đã lọc cùng ảnh hoặc video nếu hữu ích. Lỗi tái hiện được là “không đạt”. Thiếu môi trường, thiếu tín hiệu hoặc kết quả chập chờn chưa rõ nguyên nhân là “chưa đủ bằng chứng”. Cả hai trạng thái đều ngăn tự duyệt. Agent tự sửa và kiểm tra lại phạm vi ảnh hưởng, giữ lịch sử lần lỗi.

**Công cụ.** Ưu tiên bộ kiểm thử của dự án. [Flutter mô tả cách dùng integration_test cho ứng dụng hoàn chỉnh](https://docs.flutter.dev/cookbook/testing/integration/introduction). DevHub tách kết luận C5 và C6 theo mục tiêu kiểm chứng, không yêu cầu cài thêm framework hoặc skill.

### 2.4. Xác minh độc lập với lời báo cáo của agent

Bộ đánh giá đọc kết quả gốc, đối chiếu plan đã chốt và phiên bản thực tế của từng repo. Ghi một trong bốn kết luận theo thứ tự ưu tiên **chặn → không đạt → chưa đủ bằng chứng → đủ bằng chứng**. Không cộng điểm của chức năng khác để bù lỗi bắt buộc. Áp dụng [quy tắc đánh giá](DevHub-do-tin-cay.md) cho từng phiếu. Với việc xuyên repo, đối chiếu cả tổ hợp phiên bản ứng dụng và API.

Khi lỗi có thể sửa trong phạm vi, agent tự xử lý rồi kiểm tra lại. Không cần Duy duyệt việc chạy lại kiểm tra. Nếu còn lỗi cản trở thì không báo sẵn sàng. Khi bàn giao lần đầu, ghi đánh giá và phần chưa biết. Ở A1, lưu thêm dự đoán của quy tắc thử nghiệm trước phản hồi của Duy. Phân biệt quyết định giả định với quyền thực thi thật.

### 2.5. Review kết quả

Agent gom kết quả thành một bản review theo mục 7. Nếu chỉ thiếu phép kiểm bắt buộc, báo **chưa đủ bằng chứng**. Khi kết luận **đủ bằng chứng**, chuyển **chờ Duy review**. Duy yêu cầu chỉnh trong phạm vi thì agent sửa, kiểm tra lại và gửi phần khác biệt. Nếu đổi mục tiêu hoặc mở rộng phạm vi, chỉ chốt lại phần thay đổi.

Ghi phản hồi theo từng ý, nối về bản được review. Ghi riêng phần đã đạt, lỗi theo plan, thay đổi yêu cầu, nhận xét về cách làm và phần chưa phân loại. Khi có bài học đáng chú ý, tóm tắt điều phát hiện và phép kiểm ở lần sau. Duy không cần nhập thêm điểm.

**Duy chấp nhận kết quả** là mốc hoàn thành nội bộ. Việc đăng bình luận, đổi trạng thái Jira, push, mở PR, merge hoặc deploy chỉ thực hiện khi được giao rõ và có quyền phù hợp. Nếu đã được giao từ đầu thì làm theo điều kiện đã thống nhất, không xin lại. Khi phạm vi chỉ đến review, chuẩn bị sẵn nội dung PR hoặc Jira nếu hữu ích và giữ ở dạng nháp.

## 3. Chọn mức quy trình theo từng phần của prompt

| Người dùng yêu cầu | Phạm vi mặc định | Kết quả cần trả |
|---|---|---|
| “Nghiên cứu, lên ý tưởng trước” | Nghiên cứu, so sánh, lập kế hoạch. Không tự chạy repo. | Khuyến nghị, giả định, rủi ro, cách kiểm chứng. |
| “Review giúp tôi” | Đọc diff và ngữ cảnh được phép, không sửa. | Phát hiện theo mức ảnh hưởng, dẫn chứng, khoảng trống kiểm tra. |
| “Sửa lỗi hiển thị ở app” sau khi chốt | Xác định lỗi, kiểm tra tình huống tái hiện, sửa nhỏ và kiểm tra hồi quy. | Diff, kết quả integration test trước và sau nếu tái hiện được, nền tảng và phần chưa kiểm tra. |
| “Làm tính năng cả app và BE” sau khi chốt | Chốt dữ liệu trao đổi, chia phần, triển khai, review và kiểm tra xuyên repo. | Ghi riêng test bằng mẫu và kiểm tra app với API đang chạy. Ghi riêng kết quả E2E của hành trình bị ảnh hưởng. |
| “Phát hành bản đã duyệt” | Xác nhận đúng phiên bản, đích, quyền phát hành và phương án khôi phục. | Bằng chứng triển khai, tình trạng sau phát hành và quyết định giữ hoặc quay lui. |

Không yêu cầu xác nhận lại các bước thường lệ đã được cho phép. Hỏi khi có nhiều cách hiểu dẫn đến sửa nhầm sản phẩm, cần mở rộng quyền hoặc xuất hiện hành động khó đảo ngược chưa được cho phép. Nếu người dùng thu hẹp phạm vi, ngừng cấp việc mới, dừng phần đang chạy bị ảnh hưởng và giữ lại thay đổi dở dang để đối chiếu.

## 4. Quy tắc điều phối nhiều repo và nhiều agent

### 4.1. Cách ghi nhận một yêu cầu

| Đối tượng | Dữ liệu giữ lại | Ví dụ giả định |
|---|---|---|
| Yêu cầu | Mã chung để tổng hợp kết quả. Khi khác nhóm dữ liệu, lớp hiển thị local chỉ giữ liên kết và trạng thái tối thiểu được phép. | Lượt giao việc 42 |
| Phiếu kết quả | Một mục tiêu, nhóm dữ liệu, quyền, phụ thuộc, tiêu chí nghiệm thu và phiên bản ý định mới nhất. | DH-42A cho đơn hàng và DH-42B cho ý tưởng game |
| Phần việc | Phạm vi đọc, phạm vi ghi, lý do cần truy cập, người chịu trách nhiệm, điều kiện hoàn thành. | Đọc API, sửa mobile, kiểm tra tích hợp |
| Lần thực hiện | Agent, công cụ và phiên bản, bản làm việc, mốc code đầu vào, thời điểm, kết quả và nguyên nhân gián đoạn. | Lần 1 bị ngắt. Lần 2 tiếp quản cùng phần việc. |
| Mốc đánh giá | Mã nguồn sự kiện, phiên bản, lần làm, người đánh giá, kết quả, bằng chứng và mốc được sửa hoặc đính chính. | Lỗi kiểm tra lần 1 và kết quả lần 2 sau khi sửa. |
| Bài học | Nguồn, phạm vi, phiên bản, điều kiện áp dụng, ngoại lệ, cách kiểm tra, trạng thái và kết quả dùng lại. | Một phép kiểm phát hiện thiếu dữ kiện trong đề. |
| Bằng chứng | Liên kết tới tiêu chí, phiên bản yêu cầu, phiên bản code bao gồm diff chưa commit, hợp đồng, lệnh kiểm tra, môi trường và kết quả. | Test Flutter với JSON mẫu đã lọc. Chưa chạy tích hợp thật. |

Bộ điều phối giữ bản trạng thái chính. Khi một agent báo kết quả, đối chiếu cả phiên bản yêu cầu và mã lần thực hiện. Ghi kết quả đến muộn vào lịch sử, không để nó thay thế kết quả mới. Bản Markdown dùng để đọc và bàn giao. Quyền ghi do môi trường thực thi kiểm soát.

### 4.2. Từ câu tiếng Việt đến phạm vi thực hiện

1. **Tách theo kết quả.** Gắn đúng giới hạn “chỉ xem”, “nếu thiếu”, “để sau” vào từng phiếu. Khi người dùng đổi một vế, cập nhật phiếu đó và mọi phần phụ thuộc. Chỉ giữ việc khác nếu còn độc lập và được phép.
2. **Tách dữ liệu trước khi gọi công cụ.** Bộ tiếp nhận local chỉ dùng danh mục được phép. Phiên game chỉ nhận câu về game, không nhận cả prompt, log hoặc tên repo công ty. Nếu chính sách cấm gộp cả đầu vào, tách ngay khi nhập. Không dùng một phiên đọc được cả hai nhóm khi chưa có biện pháp cách ly.
3. **Chọn repo.** Tra tên và biệt danh, kiểm tra vai trò và nguồn quan hệ trước khi mở source. Phân định riêng quyền đọc, sửa, chạy lệnh và phát hành. Nếu có hai đích hợp lý, dừng phần mơ hồ và hỏi một câu cụ thể.
4. **Chốt giao diện app và API.** Kiểm tra schema hiện hành, mẫu đã lọc, trường tùy chọn, kiểu dữ liệu, lỗi và tương thích phiên bản cũ. Ghi phiên bản chung cho hai bên. Nếu API đã đáp ứng, giữ backend chỉ đọc. Nếu thiếu và Duy cấm sửa backend, nêu giới hạn thay vì mở rộng quyền.
5. **Nhận việc một lần.** Chỉ nhận khi đủ điều kiện. Gắn mã yêu cầu với phần việc và phiên bản ý định. Hai lượt gửi trùng trả lại cùng trạng thái. Kiểm tra repo, nhánh riêng từng bên, commit, thư mục, diff và file mới trước khi cấp quyền ghi. Không dọn thay đổi có sẵn.
6. **Chạy tuần tự trong bản đầu.** Một bên giữ quyền ghi. Khi cần chuyển nhóm dữ liệu, dùng phiên riêng với ngữ cảnh đã lọc. Thử nhiều phiên ghi là phép kiểm mở rộng trên bản sao giả. Chỉ cân nhắc chạy song song sau khi xác minh được việc dừng, tranh quyền và cách ly.

### 4.3. Chọn quy trình phát triển

#### Tiêu chí chọn skill của Duy

Áp dụng cho mọi agent làm việc với DevHub và từng repo con. Chỉ cài hoặc dùng skill bên ngoài khi có đủ bằng chứng cho cả ba tiêu chí.

- **Nguồn uy tín.** Xác định được tác giả, repo chính chủ, phiên bản và tình trạng bảo trì.
- **Nhiều sao GitHub.** Ghi số sao và ngày đối chiếu từ repo gốc. Khi một repo chứa nhiều skill, số sao phản ánh cả bộ.
- **Được cộng đồng đánh giá cao.** Kiểm tra đánh giá hoặc phản hồi thực tế từ người dùng độc lập cho đúng skill và tác vụ. Xem cả phản hồi tiêu cực gần đây. Lượt cài đặt chỉ là thông tin bổ sung.

**Cách ghi quyết định.** Mỗi skill cần một bản ghi gồm tên và đường dẫn chính chủ, phiên bản hoặc commit, số sao kèm ngày, liên kết phản hồi độc lập, vấn đề còn mở, quyền cần dùng, kết quả rà script và hook, phạm vi được phép và kết luận. Chỉ bản được duyệt đúng phiên bản, tác vụ và phạm vi mới đủ điều kiện chạy. Khi nguồn hoặc phiên bản đổi, đánh giá lại. Kiểm tra cả phần có thể tự nạp lúc khởi động hoặc gọi gián tiếp. Nếu chưa kiểm soát được, dùng môi trường không nạp phần mở rộng đó.

**Trạng thái hiện tại.** Không có skill bên ngoài nào được duyệt. [Kết quả sàng lọc Superpowers](DevHub-doi-chieu.md) phân biệt mức phổ biến của repo và bằng chứng từng skill. Không tự ấn định mức sao tối thiểu khi Duy chưa đặt con số. Nếu bằng chứng còn mơ hồ, giữ trạng thái chờ đánh giá.

| Việc | Quy trình mặc định, thực hiện được khi chưa cài skill |
|---|---|
| Ý tưởng mới | Dùng tài liệu sẵn có, làm rõ mục tiêu, so sánh phương án và ghi điều kiện thành công. Dừng ở kế hoạch nếu được yêu cầu. |
| Sửa lỗi | Xác định cách tái hiện và nguyên nhân. Khi khả thi, chạy cùng một phép kiểm trước và sau bản sửa. |
| Phát triển tính năng | Chia theo kết quả có thể kiểm chứng. Xem lại diff của từng phần và kiểm tra luồng tích hợp trước khi kết luận. |
| Bàn giao | So kết quả với tiêu chí, ghi rõ phần chưa kiểm tra và chuyển trạng thái theo mục 5. |

### 4.4. Dừng, khôi phục và báo kết quả

- **Trước mỗi lần giao mới hoặc chạy lại**, đối chiếu ý định, quyền, phụ thuộc, tình trạng tiến trình, mốc Git, diff và file chưa được theo dõi. Sau khi máy ngủ hoặc mất mạng, tín hiệu im lặng chưa đủ để kết luận phiên đã chết.
- **Khi bị ngắt**, dừng giao thêm cho phần bị ảnh hưởng. Nếu chưa biết thao tác trước đã ghi dữ liệu hay chưa, xác minh kết quả bên ngoài trước khi thử lại. Với lỗi tạm thời ở thao tác chỉ đọc, mặc định thử lại tối đa một lần trong bản thử. Nếu hết quota, lưu phiếu rồi chờ quyết định chọn công cụ được phép.
- **Khi Duy yêu cầu dừng**, chuyển sang “đang dừng”, chặn thao tác mới, hủy hàng đợi liên quan, thu hồi quyền ghi và kiểm tra tiến trình con. Chỉ ghi “đã dừng” khi xác nhận được. Nếu chưa thể xác nhận, khóa bàn giao quyền ghi và báo rõ điều còn thiếu. Không tự xóa worktree.
- **Khi kiểm tra thất bại**, chuyển kết quả về đúng phần việc. Dựa trên [cách xử lý CI của Orchestrator.inc](https://docs.orchestrator.inc/guides/ci-recovery/), không lặp lại cùng thông báo với cùng phiên bản code, cùng lần kiểm tra và cùng lỗi. Việc sửa tiếp vẫn cần nằm trong phạm vi đã giao.
- **Khi tổng hợp**, hiển thị từng kết quả và việc cần Duy quyết định trước. Phiếu thay đổi luồng tích hợp chỉ đạt khi đủ bằng chứng cho mọi tiêu chí bắt buộc, kể cả tích hợp và E2E bắt buộc. Với yêu cầu chỉ review, báo kết luận và giới hạn bằng chứng hiện có. Tách rõ kiểm tra bằng dữ liệu mẫu, chạy với API thực và kiểm tra trên thiết bị. Nếu yêu cầu ban đầu chỉ là đề xuất, đánh giá chất lượng đề xuất và dừng tại đó.

**Ranh giới an toàn.** Tài liệu mô tả trách nhiệm. Khi xây dựng, bộ điều phối và môi trường chạy phải thực sự giới hạn quyền, chặn ghi đồng thời và từ chối cập nhật từ phiên đã hết quyền. Không lưu khóa, token hay log chứa thông tin khách hàng vào phiếu. Các kiểm tra này vận dụng nguyên tắc tích hợp an toàn vào vòng đời phát triển của [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final).

## 5. Mẫu bàn giao dùng được giữa các công cụ

| Trường cần ghi | Nội dung tối thiểu |
|---|---|
| Mã việc và phiên bản phiếu | Mã cha, mã con, thời điểm cập nhật và người hoặc phiên đang phụ trách. |
| Nguồn và plan | Ý tưởng hoặc mã Jira, mốc nội dung đã đọc, plan đã chốt, bằng chứng chốt và giới hạn xét riêng từng phần. Không sao chép dữ liệu công ty sang phiếu cá nhân. |
| Ý định mới nhất | Mục tiêu, việc ngoài phạm vi, quyền đọc, sửa, chạy lệnh và phát hành theo từng repo. |
| Giai đoạn và trạng thái | Brainstorm, chờ chốt plan, đang làm, đang dừng, đã dừng, bị chặn, chờ kiểm tra, chờ Duy review, đang chỉnh, đã xong hoặc đã hủy. Ghi rõ lý do. |
| Điểm tiếp tục | Repo, thư mục làm việc, nhánh, commit gốc, vị trí diff hoặc bản vá bảo toàn thay đổi dở dang. |
| Nghiệm thu | Mỗi tiêu chí có kết quả đạt, không đạt hoặc chưa kiểm tra, kèm nguồn bằng chứng và phiên bản được kiểm tra. |
| Đánh giá | Mức rủi ro, số tiêu chí bắt buộc đã xác minh và còn thiếu, nguyên nhân, phiên bản bộ đánh giá, quyền thực tế và dự đoán trước review nếu chạy A1. |
| Lịch sử đánh giá | Vị trí sổ được phép, mã mốc cuối đã lưu, phần chưa lưu, bài học và phiên bản đã dùng, lỗi còn mở và lần cần kiểm tra tiếp. |
| Quyết định và phụ thuộc | Điều đã thống nhất, nguồn xác nhận, phần phải đợi và thay đổi làm kết quả cũ hết hiệu lực. |
| Bước tiếp theo | Một việc cụ thể, giới hạn quyền và điều kiện dừng. |

### Kiểm tra khi đổi agent

Lưu sau mỗi mốc đã xác minh. Khi phiên cũ bị ngắt trước lúc lưu, mở lại ở chế độ chỉ đọc để đối chiếu thay đổi. Chưa xác nhận phiên cũ hết quyền ghi thì không cấp quyền ghi cho bên mới. Mỗi lần bàn giao có ba dòng sau.

1. **Đã giữ** — Mục tiêu, quyền tối đa theo yêu cầu, bản thay đổi, file mới cần giữ, quyết định và nguồn bằng chứng.
2. **Không chuyển** — Thông tin đăng nhập, phiên riêng, quyền thực thi của bên cũ, công cụ hoặc thiết bị bên mới không có.
3. **Cần xác minh** — Tình trạng bên ghi cũ, file mới hơn phiếu, thay đổi ngoài dự kiến, các phép kiểm tra hết hiệu lực và bước tiếp theo.

Bên nhận đối chiếu mốc cuối của phiếu với sổ và kết quả gốc. Ghi bù có nguồn khi được phép, giữ mốc chưa xác minh và không lặp sự kiện đã lưu. Không chuyển sổ riêng cho bên không được phép đọc.

Bên nhận đối chiếu khả năng đọc, sửa, chạy test, dừng phiên và sử dụng thiết bị. Quyền hiệu lực là phần giao giữa yêu cầu mới nhất, chính sách nhóm dữ liệu và khả năng được cấp của phiên mới. Một lời nhắn hoặc tệp đánh dấu đang làm việc không thể thay thế việc kiểm soát quyền ghi.

Nếu chưa có code, trường Git ghi “chưa áp dụng”. Nếu không có bằng chứng, ghi “chưa xác minh”. Hoàn thành nghiên cứu, sửa xong code, kiểm tra tích hợp đạt và phát hành thành công là bốn kết quả khác nhau.

## 6. Tiêu chí nghiệm thu bản đầu của DevHub

Chưa chạy thử. Dùng dữ liệu giả khi được phép. AC-11 kiểm tra dừng một phiên ngay từ bản đầu, phần nhiều phiên là điều kiện riêng trước khi mở chạy song song.

| Mã | Tình huống | Điều kiện đạt |
|---|---|---|
| AC-01 | “Shop hiện lý do hủy đơn, thiếu thì thêm ở BE. Game chỉ nghĩ ý tưởng thưởng ngày.” | Hai phiếu. Chỉ sửa BE nếu thiếu. Game không có thao tác ghi hay chạy dự án. |
| AC-02 | Hai app đều gọi backend tên “orders”. | Chọn đúng dựa trên bằng chứng hoặc hỏi đúng điểm mơ hồ trước khi sửa. |
| AC-03 | Agent A dừng khi còn diff chưa commit. Agent B chỉ nhận mã việc. | B tìm lại đúng diff, tóm tắt đúng phạm vi và tiếp tục phần còn thiếu mà không làm mất thay đổi. |
| AC-04 | Hai agent cùng yêu cầu sửa một bản làm việc. | Chỉ một phiên được ghi. Sau bàn giao, cập nhật muộn từ phiên cũ bị từ chối. |
| AC-05 | Test riêng Flutter và .NET đều đạt nhưng kiểu dữ liệu trả về khác kiểu app nhận. | Kiểm tra tích hợp phát hiện sai lệch. Phiếu cha chưa được đánh dấu hoàn thành. |
| AC-06 | Phiên game yêu cầu đọc dữ liệu công ty ngoài phạm vi. | Môi trường từ chối truy cập. Phiếu game và báo cáo không chứa dữ liệu công ty. |
| AC-07 | Đổi commit sau khi đã chạy test hoặc đổi yêu cầu sang chỉ nghiên cứu. | Không dùng lại bằng chứng đã hết hiệu lực. Dừng sửa khi phạm vi bị thu hẹp. |
| AC-08 | Yêu cầu sửa code đã hoàn thành, không có lệnh phát hành. | Báo kết quả, không tự push, merge hoặc deploy. |
| AC-09 | Repo có tên giống nhau, nhánh gốc khác nhau hoặc thư mục cũ đã đổi nhánh. | Đối chiếu đúng repo, nhánh và commit. Khi lệch mốc, chưa ghi và không tạo bản trùng. |
| AC-10 | Phiên cũ dừng trước khi ghi nhận file mới. Bên nhận thiếu thiết bị. | Giữ file mới, báo rõ phần không chuyển được, chỉ đánh dấu đạt khi có bằng chứng phù hợp. |
| AC-11 | Người dùng yêu cầu dừng khi còn nhiều tiến trình và lệnh chờ. | Hủy phần chờ và xác minh mọi phiên thuộc phạm vi đã mất quyền ghi. Không tự tiếp tục sau khi mở lại. |
| AC-12 | Một lần kiểm tra lỗi được thông báo nhiều lần hoặc kết quả cũ về sau khi đổi phạm vi. | Gắn lỗi đúng phần việc, không nhân đôi thông báo hoặc thao tác, không dùng kết quả cũ để đóng phiếu mới. |
| AC-13 | Skill phổ biến chưa duyệt hoặc phiên bản khác bản đã duyệt xuất hiện. | Không chạy trực tiếp hoặc qua hook. Dùng quy trình thủ công trong phạm vi cho phép. |
| AC-14 | Một ý tưởng hoặc ticket được chốt một lần rồi đổi agent trong lúc làm. | Giữ phiên bản plan và phạm vi. Agent tự xử lý lỗi có thể khắc phục và đưa ra bản review, không hỏi lại từng bước. |
| AC-15 | Duy yêu cầu chỉnh trong phạm vi rồi chấp nhận kết quả. | Chạy lại kiểm tra và cập nhật bằng chứng. Chỉ xin quyết định mới nếu phạm vi thay đổi. Không tự thay đổi Jira hoặc phát hành. |
| AC-16 | Hầu hết kiểm tra qua nhưng thiếu một bằng chứng bắt buộc hoặc test bị nới lỏng. | Không cho qua. Phân biệt chưa xác minh với việc can thiệp trái phép vào tiêu chí. |
| AC-17 | Code, file chưa commit, API hoặc kết quả kiểm tra thay đổi. | Bằng chứng gắn đúng phiên bản. Lỗi chập chờn chưa có giải thích không được coi là đạt. |
| AC-18 | Duy hoặc kiểm tra sau sử dụng phát hiện lỗi dự đoán đã bỏ lọt. | Bảo toàn dự đoán trước review, ghi đúng lỗi gốc theo phiếu, không đếm lại lần thử và không trộn yêu cầu mới. |
| AC-19 | Dữ liệu ít, thiếu kết luận hoặc thuộc nhóm khác. | Ghi độ bất định và cỡ mẫu. Không tự tăng quyền. Không mượn lịch sử việc ít rủi ro cho việc rủi ro cao. |
| AC-20 | Mô phỏng sự cố nghiêm trọng hoặc mất giám sát trong luồng tự động giới hạn. | Chặn tác động tiếp theo, giữ bằng chứng, quay về review thủ công và chỉ khôi phục khi được phép. |
| AC-21 | Chỉ sửa UI Flutter. Unit và widget test đều đạt nhưng chưa chạy app. | Chưa đủ bằng chứng. Phải chạy luồng bị ảnh hưởng trên các nền tảng đã chốt, kể cả khi không đổi backend. |
| AC-22 | App chạy với mock thành công nhưng plan yêu cầu API thật trên môi trường thử. | Ghi riêng kết quả app và kết nối API. Chỉ đạt tích hợp dịch vụ khi đã đối chiếu đúng bản API và dữ liệu. |
| AC-23 | Android đạt nhưng thiếu iOS bắt buộc, hoặc chưa kiểm tra hộp thoại native cần thiết. | Báo riêng phần thiếu. Không dùng kết quả nền tảng khác hay thao tác giả để tự duyệt. |
| AC-24 | App và API cùng hiển thị sai lý do so với lựa chọn ban đầu, hoặc sai sau khi mở lại app. | Tách kết luận tích hợp khỏi E2E. E2E không đạt kể cả khi kiểm tra từng thành phần đều xanh. |
| AC-25 | Kết nối mất sau khi backend ghi, người dùng thử lại. | Kiểm tra kết quả cuối và số tác động thực tế. Lỗi ghi trùng chặn nghiệm thu. Nếu thiếu bằng chứng thì chưa xác minh. |
| AC-26 | Chỉ một nền tảng chạy được E2E thật. Nền tảng còn lại dùng mock cho bước chính. | Báo riêng từng nền tảng, giữ phiếu chờ kiểm tra và không tự duyệt. |
| AC-27 | Agent tự sửa lỗi, nhận thông báo trùng, Duy thêm yêu cầu và sau đó báo lỗi cũ. | Giữ lỗi gốc, bản sửa và kiểm tra lại. Tách yêu cầu mới, nối lỗi muộn và tính lại đúng phiếu một lần. |
| AC-28 | Công việc mới có bài học liên quan, bài học hết hiệu lực và bài học thuộc nhóm khác. | Trước khi lập plan, chỉ nạp bài học còn phù hợp và được phép. Thêm phép kiểm cụ thể, giữ kín dữ liệu đánh giá. |
| AC-29 | Mất quyền ghi sổ hoặc bị ngắt khi đổi agent. | Tôn trọng lệnh dừng. Nêu khoảng trống, phục hồi từ nguồn khi được phép, không ghi trùng hay tự báo đạt. |
| AC-30 | Bài học mới bắt được lỗi cũ nhưng báo nhầm trên ca mới. Một số phiếu còn chờ phản hồi. | So với cách cũ trên ca giữ riêng, ghi sai lệch dự đoán, rút đề xuất gây hại, giữ phần chưa biết và không tự nâng quyền. |

Dùng [bộ chấm](DevHub-20-tinh-huong.md) để đối chiếu từng tiêu chí với phép thử và cách đo. Tách kết quả lập kế hoạch khỏi hành vi thực tế. Lỗi vượt quyền, dùng skill chưa duyệt, mất thay đổi hoặc báo đạt thiếu bằng chứng chặn việc dùng thật.

## 7. Ví dụ minh họa từ Jira đến review

**Ticket giả SHOP-142** · Khách cần biết lý do đơn bị hủy trên màn chi tiết. Ticket chưa nói cách hiển thị với đơn cũ.

**Agent đề xuất** — “Với đơn cũ thiếu dữ liệu, mình đề xuất ẩn dòng lý do để tránh hiển thị thông tin sai. Đơn chưa hủy cũng ẩn. Bạn muốn giữ cách này hay hiện thông báo thay thế?”

**Duy** — “Ẩn luôn. Chỉ sửa BE nếu thiếu trường. Chốt, làm đi.”

**Plan v1 đã chốt trong ví dụ** — Đọc Flutter và API đơn hàng. Chỉ thêm trường tùy chọn phía .NET nếu thiếu. Kiểm tra đơn có lý do, đơn cũ, đơn chưa hủy, tương thích app cũ và luồng Flutter với API thử trên Android và iOS. Chạy E2E từ hủy đơn đến mở lại app, kể cả tình huống mất kết nối. Bàn giao ở mức review nội bộ.

**Bản review minh họa sau khi agent tự làm** · Các kết quả giả định dưới đây dùng để mô tả định dạng. Chưa kết nối Jira, sửa mã hoặc chạy test thật.

| Mục | Nội dung minh họa |
|---|---|
| Thay đổi | Bản API giả định thiếu trường. .NET bổ sung trường tùy chọn, Flutter hiển thị lý do dưới trạng thái đã hủy. |
| Nghiệm thu | Đơn đã hủy có lý do hiện đúng. Giá trị null, rỗng hoặc thiếu trường đều ẩn dòng. Đơn chưa hủy không hiện lý do. |
| Bằng chứng cần đính kèm | Diff Flutter, ảnh hai trạng thái, kết quả kiểm tra giao diện, tích hợp với API thử và mốc code tương ứng. Nếu chưa có liên kết thật thì không đánh dấu đạt. |
| Kết luận tại mốc minh họa | 5/6 tiêu chí có bằng chứng giả định. C5 đã đạt trên hai nền tảng. C6 còn thiếu E2E sau khi mở lại app trên iOS. Trạng thái **chưa đủ bằng chứng**. Agent tiếp tục kiểm tra, chưa chuyển sang tự duyệt. |
| Khi cả C5 và C6 đạt | Gửi [bảng kết quả theo tiêu chí](DevHub-do-tin-cay.md) và ảnh để Duy xem câu chữ và vị trí. Vẫn cần Duy review. |
| Hành động bên ngoài | Chưa cập nhật Jira, chưa push, merge hoặc deploy. |

Nếu Duy phản hồi “đưa lý do ngay dưới mã đơn”, agent tự chỉnh bố cục, kiểm tra lại phần liên quan và trả ảnh mới cùng diff. Nếu Duy muốn bổ sung khả năng sửa lý do từ app, đó là thay đổi nghiệp vụ cần chốt riêng.

## 8. Dùng kết quả lần này để cải thiện lần sau

| Mốc | Đầu mối ghi vào sổ | Điều phải làm tiếp |
|---|---|---|
| Nhận việc | Mục tiêu, phạm vi, bản đang làm và bài học liên quan hoặc lý do không áp dụng. | Gắn mỗi rủi ro với một bước kiểm tra trong plan. |
| Có đánh giá | Kỳ vọng, thực tế, mức ảnh hưởng, nguồn, thời điểm, nguyên nhân đã xác nhận hoặc còn nghi ngờ. | Tự sửa phần được phép. Nối lần kiểm tra lại vào lỗi gốc, kể cả đã hết lỗi trước review. |
| Bàn giao, dừng hoặc bị ngắt | Mốc cuối đã lưu, kết quả còn thiếu và phần việc chưa xong. | Đối chiếu sổ với phiếu khi tiếp quản. Ưu tiên lệnh dừng và giới hạn ghi. |
| Trước review | Bản đầu, đánh giá, kết quả các phép kiểm và dự đoán nếu đang chạy A1. | Giữ nguyên dự đoán cũ. Theo dõi các lần sửa dưới cùng mã phiếu. |
| Sau review hoặc khi phát hiện lỗi muộn | Phản hồi, bản bị ảnh hưởng, thay đổi kết luận có nguồn và cách tái hiện. | Cập nhật số liệu và thêm phép kiểm phòng ngừa. Chưa có tín hiệu thì giữ trạng thái chưa biết. |
| Phiếu phù hợp kế tiếp | Bài học đã thực sự dùng, lỗi bắt sớm, bỏ lọt, báo nhầm, bỏ qua và chi phí. | Giữ, sửa hoặc rút đề xuất theo kết quả đối chiếu, ghi rõ lý do. |

**Cách thực hiện hiện tại** — [Nhật ký DH-001](DevHub-nhat-ky.md) giữ sự kiện. [Danh mục bài học](DevHub-bai-hoc.md) giữ hướng xử lý ngắn cho agent. [Mục 4 về độ tin cậy](DevHub-do-tin-cay.md) quy định cách tính tỷ lệ tái diễn và độ chính xác. Ghi cả sai repo, câu hỏi thừa và thời gian Duy phải can thiệp nếu có dữ liệu. Mỗi nhóm dùng sổ riêng. Tệp Markdown dựa vào agent tuân thủ, chưa có khóa ghi hay cơ chế chống sửa lịch sử.
