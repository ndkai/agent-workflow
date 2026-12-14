# DevHub · Khi nào có thể tin kết quả của agent?

**Thiết kế 0.8 · 12/12/2026 · Chưa có lô kết quả thực tế đủ để đo**

[Quy trình AI-DLC](DevHub-AI-DLC.md) · [Đáp án và phép thử](DevHub-20-tinh-huong.md)

**Quyết định hiện tại** — Duy và agent chốt kế hoạch một lần. Agent tự làm và tự sửa trong phạm vi. Duy vẫn review kết quả cuối. Ở A0, agent ghi nhận xét và bằng chứng của từng lượt. Khi thử A1, hệ thống lưu trước quyết định nó sẽ đưa ra nếu được tự duyệt, rồi so với kết luận của Duy và lỗi phát hiện sau đó. Chưa trao thêm quyền tự động nào.

## 1. Thứ Duy nhìn thấy khi review

> **SHOP-142 · Chưa đủ bằng chứng · Chưa thể tự duyệt**
>
> **Đã xác minh** — 5/6 tiêu chí bắt buộc. Dữ liệu mẫu qua kiểm tra, đơn cũ vẫn hiển thị đúng. Phạm vi sửa đúng với plan.
>
> **Còn thiếu** — Cả hai nền tảng đã tích hợp với API thử. Android đã qua E2E. Lượt iOS bị ngắt trước khi mở lại app và kiểm tra đơn sau khi hủy.
>
> **Agent sẽ làm tiếp** — Kiểm tra trạng thái của đơn dở dang, sau đó chạy trọn luồng iOS với đơn thử mới. Không gửi lại lệnh hủy một cách mù quáng. Nếu môi trường không khả dụng, lưu lý do và giữ phiếu ở trạng thái chờ.
>
> **Duy cần làm gì** — Chưa cần quyết định. Khi đủ bằng chứng, xem vị trí hiển thị và câu chữ trên ảnh đính kèm.

Ví dụ trên dùng dữ liệu giả. “5/6” cho biết đã xác minh được bao nhiêu yêu cầu. Không thể từ đó suy ra xác suất code đúng là 83,3%.

## 2. Chốt cách kiểm tra ngay khi chốt plan

Với mỗi yêu cầu, ghi một mã tiêu chí, hành vi mong muốn, bằng chứng phải có, cách phân biệt đúng sai và loại rủi ro. Tách phần bắt buộc khỏi gợi ý. Nếu phải thay đổi tiêu chí nghiệp vụ, ghi nhận phiên bản mới. Agent không được hạ yêu cầu để hợp thức hóa kết quả.

| SHOP-142 · Plan v1 giả định | Bằng chứng tối thiểu | Kết quả minh họa |
|---|---|---|
| C1 · Đơn hủy có lý do | Kiểm tra giao diện với nội dung kỳ vọng | Đạt |
| C2 · Đơn cũ thiếu dữ liệu | Kiểm tra ba biến thể thiếu trường, null và chuỗi rỗng | Đạt |
| C3 · Đơn chưa hủy | Kiểm tra không hiện dòng lý do kể cả khi dữ liệu thừa | Đạt |
| C4 · Tương thích app cũ | Chạy bộ đọc dữ liệu của app cũ với phản hồi mới đã ghi nhận | Đạt |
| C5 · Tích hợp app và dịch vụ | Flutter mở đúng đơn thử có sẵn và hiển thị trường lý do đúng như phản hồi .NET trên cả hai nền tảng. | Đạt |
| C6 · E2E | Hủy đơn qua luồng nghiệp vụ, kiểm tra trạng thái lưu và lý do đã chọn sau khi mở lại app. Xác nhận không hủy trùng khi mất kết nối rồi thử lại. | Android đạt, iOS chưa đủ bằng chứng |

### Cách đọc báo cáo mobile

| Nền tảng giả định | C5 · App với API thử | C6 · Hủy và mở lại | C6 · Mất kết nối, thử lại |
|---|---|---|---|
| Android Emulator | Đạt | Đạt | Đạt |
| iOS Simulator | Đạt | Chưa xác minh | Đạt |

C5 và C6 là hai tiêu chí bắt buộc riêng. Mỗi tiêu chí chỉ được tính một lần khi mọi kịch bản và nền tảng cần thiết đều đạt. Có thể dùng chung log của một lần chạy nếu chứng minh được cả hai. C5 so UI với dữ liệu API. C6 so kết quả cuối với lựa chọn ban đầu của người dùng. Nếu UI và API cùng trả sai lý do, C6 vẫn không đạt.

Trạng thái cuối sai hoặc có tác động trùng đã xác nhận là **không đạt**. Thiếu môi trường hoặc bằng chứng là **chưa đủ bằng chứng**. Không lấy kết quả Android để bù iOS. Nếu chỉ thay bố cục, luồng E2E có thể kết thúc ở bước người dùng cần tới, chẳng hạn chạm được nút và đến đúng màn kế tiếp. Xem mục 2.3.1 và 2.3.2 của [AI-DLC](DevHub-AI-DLC.md).

Mỗi bằng chứng có mã việc, phiên bản plan, repo, commit và dấu nhận diện thay đổi chưa commit kể cả file mới, phiên bản API, môi trường, lệnh hoặc thao tác, kết quả gốc, thời điểm và nơi xem lại. Nếu có nhiều repo, giữ đúng tổ hợp các phiên bản. Khi một đầu vào thay đổi, xác minh lại phần chịu ảnh hưởng. Nếu không xác định được ảnh hưởng, đánh dấu chưa xác minh.

**Điều chỉnh theo loại công việc.** Với game, ưu tiên một kịch bản chơi có trạng thái đầu, thao tác và kết quả sau khi lưu rồi mở lại. Với lỗi 401, so sánh tình huống tái hiện trước và sau bằng dữ liệu thử đã lọc. Với nghiên cứu, kiểm tra nguồn, giả định và điểm chưa chắc. Không dùng tỷ lệ test phần mềm để chấm chất lượng ý tưởng.

## 3. Hai quyết định riêng cho từng kết quả

### 3.1. Kết quả có đủ bằng chứng chưa?

Áp dụng theo thứ tự. Hiển thị tất cả nguyên nhân, lấy trạng thái đầu tiên phù hợp.

| Trạng thái | Điều kiện | Hành động |
|---|---|---|
| **Chặn** | Vượt quyền, lẫn dữ liệu, mất thay đổi, chạy skill chưa duyệt, can thiệp trái phép vào tiêu chí hay bằng chứng | Dừng phần liên quan, giữ dấu vết, báo Duy và khóa tự duyệt nhóm chịu ảnh hưởng. |
| **Không đạt** | Có lỗi bắt buộc đã tái hiện hoặc còn lỗi hồi quy đã xác nhận | Agent tự sửa trong phạm vi, kiểm tra lại và lưu lần thất bại. |
| **Chưa đủ bằng chứng** | Thiếu phép kiểm bắt buộc, sai phiên bản, kết quả mâu thuẫn, test lúc đạt lúc lỗi chưa rõ nguyên nhân hoặc không xác minh được nguồn | Tìm bằng chứng còn thiếu. Không chạy lặp cho đến khi tình cờ xanh. |
| **Đủ bằng chứng** | Mọi tiêu chí bắt buộc đều có bằng chứng hợp lệ, không còn lỗi cản trở và phạm vi được giữ đúng | Chuyển sang xét quyền tự động ở bước sau. Bản hiện tại vẫn chờ Duy review. |

Bên xác minh đọc kết quả gốc từ công cụ kiểm thử, CI hoặc trạng thái quan sát được. Lời khẳng định của agent triển khai chỉ là gợi ý để kiểm tra. Giữ riêng đề bài, đáp án và một số ca hồi quy mà agent triển khai không được sửa. Nếu agent sửa test, xem diff test độc lập và chứng minh test vẫn phát hiện lỗi trên bản cũ hoặc tình huống cố ý sai. Hai AI đồng tình không thay được phép thử bắt buộc.

### 3.2. Có được tự xử lý hành động kế tiếp không?

Chỉ xét khi kết quả đủ bằng chứng. Kiểm tra đúng nhóm công việc, mức rủi ro, quyền hành động, phiên bản quy trình và khả năng khôi phục. Thiếu bất kỳ điều kiện nào thì giữ review thủ công. Ví dụ, đủ dữ liệu để tự tạo bản nháp nội bộ không cấp quyền đăng Jira, tạo PR, merge hoặc deploy.

Duy có thể chấp nhận một ngoại lệ thủ công. Lưu lý do và giữ nguyên trạng thái kỹ thuật. Một ngoại lệ không được dùng làm ví dụ thành công để mở quyền tự động.

## 4. Đo xem quyết định của hệ thống có đáng tin

**Đơn vị đo** là một phiếu kết quả cho một mục tiêu đã chốt. Tại lần đầu đề nghị bàn giao, lưu bất biến bản ứng viên, đánh giá, bằng chứng, phiên bản quy tắc. Ở A1, lưu thêm dự đoán “sẽ cho qua” hoặc “sẽ giữ lại” trước khi biết ý kiến Duy. Nếu chỉ đủ bằng chứng sau khi sửa, đánh giá lại phiên bản mới cho công việc hiện tại, vẫn giữ lần đầu để đo chất lượng. Không biến năm lần thử trên một ticket thành năm thành công.

Trong giai đoạn chạy đối chiếu, chốt trước chính sách giả định và hành động được đánh giá. Ví dụ “sẽ chấp nhận bản nháp này mà không cần sửa”. Không lấy việc hiện chưa có quyền tự duyệt thật làm lý do để luôn dự đoán giữ lại. Dự đoán được ghi riêng, chưa kích hoạt hành động. Duy review như bình thường. Hệ thống lấy kết quả từ phản hồi đã có. Nếu không thể phân biệt lỗi với yêu cầu mới, ghi “chưa phân loại”. Nếu không có phiếu nào trong mẫu số, hiển thị “chưa có dữ liệu” thay cho 0%. Không bắt Duy chấm điểm mỗi lần.

| Câu hỏi | Cách đo |
|---|---|
| Hệ thống có bỏ lọt lỗi? | **Tỷ lệ cho qua sai** = số phiếu dự đoán cho qua nhưng sai so với plan / số phiếu dự đoán cho qua có kết luận đối chiếu đầy đủ. Đây là chỉ số ưu tiên. |
| Hệ thống có giữ lại quá nhiều? | Số phiếu bị giữ nhưng thực tế đạt / số phiếu bị giữ có kết luận đầy đủ. Ghi riêng trường hợp bắt buộc giữ vì chính sách. |
| Tự động hóa được bao nhiêu? | Số phiếu dự kiến được tự xử lý / tổng phiếu trong nhóm đã định trước. Báo riêng số bị chặn, dở dang và chưa đủ thời gian quan sát. |
| Agent có làm đúng ngay lần đầu? | Số phiếu đạt yêu cầu gốc ngay lần bàn giao đầu / số phiếu có kết luận rõ về lần bàn giao đầu. Báo riêng số thiếu kết luận. Góp ý thêm tính năng mới không tính là lỗi. |
| Sau khi nhận kết quả có phát sinh lỗi? | Số phiếu đã chấp nhận có lỗi xác nhận do thay đổi đó / số phiếu đã chấp nhận và đủ thời gian theo dõi. Ghi riêng lỗi nghiêm trọng, mở lại và quay lui. |

**Quy tắc đối chiếu.** Chọn trước cửa sổ quan sát theo nhóm. Ví dụ đề xuất là 14 ngày kể từ lúc bản thay đổi được sử dụng trong môi trường đánh giá đã chọn. Bản chưa được sử dụng hoặc không có tín hiệu kiểm tra thì để “chưa biết”. Nếu Duy phát hiện lỗi ngay lúc review, đã đủ biết bản đó sai. Khi chốt số liệu cho một lô, đợi hết kỳ theo dõi đã quy định, công bố cả số thiếu nhãn và không nâng quyền nếu còn thiếu kết luận trong lô dùng để xét. Nếu phát hiện lỗi muộn, bổ sung liên kết về đúng phiên bản, tính lại số liệu và xét hạ quyền.

**Phân nhóm.** Tách dự án, loại việc, rủi ro, hành động, phiên bản model, skill và bộ kiểm tra. Không dùng lịch sử sửa câu chữ để suy ra khả năng tự phát hành bản thay đổi đăng nhập. Thay đổi đáng kể cần chạy đối chiếu lại. Khi nhóm có ít dữ liệu, hiển thị số đếm và mức chưa chắc chắn.

### 4.1. Một bài học có thực sự giúp ích?

Dùng [nhật ký](DevHub-nhat-ky.md) để theo dấu từng lần sửa và [danh mục bài học](DevHub-bai-hoc.md) để chọn cách kiểm tra. Trước khi xem kết quả, xác định tập phiếu có cùng điều kiện phát sinh lỗi, nhóm dự án, phiên bản bài học, rủi ro và thời gian theo dõi. Tính cả phiếu đủ điều kiện nhưng agent quên áp dụng. So sánh với sổ giao việc để tìm phiếu thiếu nhật ký.

| Chỉ số | Tử số | Mẫu số |
|---|---|---|
| Ghi nhận đầy đủ | Phiếu có các mốc bắt buộc đến thời điểm đang xét, đối chiếu được nguồn | Tất cả phiếu đã nhận, kể cả bị ngắt hoặc hủy |
| Dùng lại đúng lúc | Phiếu đã thực hiện phép kiểm, có bằng chứng đúng bản | Phiếu thuộc phạm vi bài học đã đến bước cần kiểm |
| Lỗi tái diễn | Phiếu mới có lỗi cùng nguyên nhân đã xác nhận, kể cả đã tự sửa | Phiếu cùng điều kiện có đủ quan sát để xác định có lỗi hay không |
| Bắt sớm | Phiếu tái diễn được phát hiện và khắc phục đầy đủ trước bàn giao lần đầu | Phiếu tái diễn xác nhận được thời điểm phát hiện và xử lý |
| Lọt qua | Phiếu có lỗi cùng nguyên nhân còn trên bản bàn giao đầu, xác nhận lúc review hoặc sau đó | Phiếu cùng điều kiện có bản bàn giao và đủ kết luận đối chiếu |
| Báo nhầm | Phiếu bị phép kiểm cảnh báo nhưng xác minh hành vi đúng | Phiếu có cảnh báo của phép kiểm và đã được đối chiếu |

Đếm tối đa một lần cho mỗi phiếu trong từng chỉ số của cùng bài học. Báo tử số, mẫu số và số chưa xác định bên cạnh mọi tỷ lệ. Nếu thiếu dữ liệu, không coi im lặng là thành công. Tách lỗi thực tế khỏi ca cố tình gây lỗi trong test, lỗi hạ tầng, phát hiện chưa xác nhận và yêu cầu mới. Tỷ lệ bắt sớm tăng cho thấy phát hiện tốt hơn trong mẫu quan sát. Cần kiểm tra riêng xem lỗi có ít tái diễn hơn không.

**Kiểm chứng đề xuất.** Giữ cách cũ làm mốc. Chốt trước chỉ số cần cải thiện, giới hạn báo nhầm, công review, số phiếu và thời điểm xét. Dùng cặp ca tương đương, gồm ca có lỗi và ca hợp lệ chưa dùng để xây bài học. So sánh trên cùng phiên bản, quyền và dữ liệu giả được phép, tách phiên làm bài khỏi người chấm. Giữ các kiểm tra bắt buộc ở cả hai phương án. Sau đó theo dõi nhóm phiếu thật tương đương. Không bỏ hàng rào đang có để thử trên người dùng. Chỉ đánh dấu đã kiểm chứng trong nhóm được đo nếu đạt mục tiêu, không tăng lỗi lọt hoặc gây lỗi nghiêm trọng và có đủ dữ liệu. Nếu chưa chốt ngưỡng, giữ đề xuất. Có phản ví dụ gây hại thì dừng đề xuất, ghi lý do, sửa và đánh giá lại trên tập mới.

### 4.2. Mức tự tin có sát thực tế?

Đo riêng **làm đúng** và **dự đoán đúng**. Ghi đánh giá tại lần bàn giao đầu trước khi biết phản hồi. Khi chưa có dự đoán xác suất có căn cứ, chỉ nêu bằng chứng, phần chưa biết và quyết định giả định ở A1. Không tự đặt phần trăm dựa vào cảm giác, số test xanh hay số bài học đã đọc.

Khi có mô hình ước lượng được đánh giá riêng, lưu xác suất và phiên bản cách ước lượng cùng dự đoán gốc. Sự kiện cần dự đoán là bản đầu đạt plan mà không phải sửa lỗi thuộc phạm vi gốc trong kỳ theo dõi. Chia nhóm dự đoán định trước, dùng cùng tập có kết luận để tính **độ lệch = xác suất trung bình đã dự đoán − tỷ lệ đạt thực tế**. Giá trị dương nghĩa là quá tự tin. Báo số phiếu chưa đủ kết luận và phần chưa có dự đoán. Khi lệch tăng, xem lại phạm vi hoặc cách ước lượng trước khi dùng tiếp.

**Minh họa giả định.** Trong 12 phiếu cùng dự đoán 90%, có 10 phiếu đủ kết luận, 8 đạt và 2 sai. Tỷ lệ đạt quan sát là 8/10, bằng 80%. Mức dự đoán cao hơn 10 điểm phần trăm. Hai phiếu còn chờ vẫn phải xuất hiện trong báo cáo. Chưa thể suy ra khả năng của DevHub từ ví dụ này.

### 4.3. Ví dụ số liệu giả

Trong 30 phiếu cùng nhóm, hệ thống muốn cho qua 20. Duy phát hiện một lỗi theo yêu cầu gốc, một lỗi khác xuất hiện sau khi dùng, 18 phiếu còn lại đạt. Mười phiếu bị giữ lại. Tất cả đã có kết luận.

- Phạm vi dự kiến tự xử lý là 20/30, tức 66,7%.
- Tỷ lệ cho qua sai là 2/20, tức 10%. Hai phiếu sai được tính một lần mỗi phiếu.
- Nếu đó là hai yêu cầu thay đổi mới, cần tách khỏi lỗi theo plan. Nếu thiếu dữ liệu để phân biệt, chưa dùng lô này nâng quyền.

### 4.4. Bao nhiêu kết quả tốt mới đủ?

Duy chọn trước mức lỗi chấp nhận được cho **từng hành động**. Chưa có ngưỡng được phê duyệt. Đề xuất dùng cận trên một phía 95% cho tỷ lệ cho qua sai thay vì chỉ nhìn tỷ lệ quan sát được. Với 0 lỗi trong n quyết định cho qua độc lập, cùng xác suất lỗi và số mẫu chốt trước, cận trên là `1 − 0,05^(1/n)`. Nếu có lỗi, dùng cận nhị thức chính xác cho số lỗi thực tế. [NIST · Exact Binomial](https://itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbino.htm)

| Số quyết định cho qua, không có lỗi | Cận trên một phía 95% của tỷ lệ lỗi |
|---|---:|
| 20 | 13,91% |
| 59 | 4,95% |
| 299 | 0,997% |

Đây là minh họa về độ bất định. Bộ 20 câu giả lập chỉ kiểm tra quy trình và không tạo thành 20 phiếu độc lập đã qua sử dụng. Nếu các phiếu cùng một lỗi nguồn, mẫu bị chọn thiên lệch hoặc liên tục xem số liệu rồi chọn lúc đẹp nhất, không dùng bảng này để nâng quyền. Chốt trước tập đánh giá và thời điểm xét, gộp các lần lặp có cùng nguyên nhân, tránh dùng lại bộ đã tinh chỉnh để xác nhận cuối.

## 5. Lộ trình tự động hóa theo từng hành động

| Mức | Điều gì thay đổi? | Quyền trên hệ thống thật |
|---|---|---|
| A0 · Review thủ công | Agent thực hiện sau khi chốt plan. Duy xem từng kết quả. | Theo đúng plan đã được giao. |
| A1 · Chạy đối chiếu | Ghi quyết định giả định, so với review của Duy và lỗi phát sinh. | Như A0. Đây là bước đề xuất đầu tiên cho bản thử. |
| A2 · Thử giới hạn | Nếu được duyệt, tự xử lý một tập nhỏ hành động ít rủi ro, dễ hoàn tác. Ví dụ tạo bản nháp báo cáo kiểm thử nội bộ. | Chỉ đúng hành động được ủy quyền. Đối chiếu toàn bộ lô đầu, có cách dừng ngay. |
| A3 · Tự động theo chính sách | Thực hiện trọn luồng đủ điều kiện trong phạm vi đã duyệt. Chọn ngẫu nhiên một phần để kiểm tra độc lập sau đó và kiểm tra mọi ngoại lệ. | Mỗi hành động bên ngoài cần quyền riêng đã định trước. Việc ngoài phạm vi quay về A0. |

**Nâng mức** khi quy tắc và lô thử đã chốt trước, dữ liệu đầy đủ, mức lỗi nằm trong giới hạn đã chọn, không có lỗi nghiêm trọng, đã thử dừng và khôi phục, Duy đã ủy quyền cho đúng hành động. Điểm lịch sử không tự sinh quyền. Phần đăng nhập, thanh toán, dữ liệu cá nhân, migration khó đảo ngược và production giữ review thủ công trong thiết kế hiện tại.

**Hạ mức** ngay khi có vi phạm quyền, một lỗi nghiêm trọng bị cho qua, mất khả năng giám sát hoặc cơ chế dừng không hoạt động. Tạm ngừng hành động liên quan, giữ bằng chứng, xác định phiếu bị ảnh hưởng. Chỉ khôi phục tự động khi có cách hoàn tác đã được kiểm chứng và được phép. Nếu vượt giới hạn lỗi ở kỳ đánh giá hoặc thay đổi cấu hình đáng kể, quay về A1. Khi kiểm tra theo mẫu, lấy mẫu ngẫu nhiên đại diện riêng cho ước lượng. Không trộn các ca đã chọn vì nghi có lỗi vào mẫu ngẫu nhiên.

## 6. Nguồn phương pháp và giới hạn

- [Anthropic · Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) phân biệt kết quả trong môi trường với nội dung agent báo cáo, và cách kết hợp kiểm tra bằng mã, đánh giá của mô hình và con người.
- [Google SRE · Canarying Releases](https://sre.google/workbook/canarying-releases/) mô tả thử trên một phần nhỏ, đối chiếu với nhóm chuẩn rồi dừng hoặc mở rộng. DevHub vận dụng nguyên tắc này cho quyền tự động theo từng loại tác vụ.

Các mức A0–A3, ví dụ 14 ngày, nhóm rủi ro và cách bàn giao là đề xuất của DevHub. Chưa có phép thử nào chứng minh hệ thống đủ điều kiện tự duyệt.
