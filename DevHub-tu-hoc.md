# Học lập trình qua DevHub

**Từ một câu giao việc đến nhân vật trên bản đồ** · Dành cho Duy · 13/12/2026

Bạn đang xem nhiệm vụ hủy đơn. QA báo mất kết nối iOS. Tiêu đề chuyển sang **Bị chặn**, nhân vật QA đứng ở phòng thí nghiệm, nhưng chặng kiểm thử vẫn ghi **Đang làm** và thanh tiến độ đứng ở **60%**. Nếu là người sửa lỗi, bạn sẽ mở file nào đầu tiên?

Hãy giữ câu hỏi đó trong đầu. Cuối bài, bạn có thể giải thích cả bốn dấu hiệu, tái hiện chúng trên bản sao và viết một kiểm tra để phát hiện khi hành vi thay đổi.

**Cách đọc.** Muốn hiểu nhanh, đọc chương 1–3. Muốn tự sửa được một tính năng, làm theo chương 4–7. Chương 8 là bài tập chuyển kiến thức sang Flutter và .NET. Bạn có thể đọc song song với [bảng DevHub](DevHub.html#DH-001) và [mã Python](DevHub-UI/hub.py).

## 1. Từ ý tưởng đến phạm vi bản thử

Bạn muốn giao nhiều việc từ một nơi, chẳng hạn thêm tính năng cho app Flutter, kiểm tra hợp đồng API .NET và chỉ brainstorm cơ chế thưởng trong game. Câu hỏi khó đầu tiên là **với từng phần, agent được làm tới đâu và dựa vào đâu để nói đã xong?**

Tôi tách câu hỏi này thành ba phần. **Quy trình** giúp người và agent thống nhất cách làm. **Bản ghi** lưu việc đã xảy ra. **Giao diện** giúp bạn kiểm tra bản ghi. Bạn có thể thay bản đồ bằng danh sách mà kết quả nghiệp vụ vẫn phải giữ nguyên.

| Việc đã làm | Quyết định và lý do | Cách bạn kiểm tra |
|---|---|---|
| Nghiên cứu 11 dự án | Giữ một nơi nhận việc, phiếu bàn giao và một đầu mối ghi. Giảm số chỗ có thể tự kết luận một việc đã xong. | Đọc [bảng đối chiếu](DevHub-doi-chieu.md) và tìm một giả định chưa được thử. |
| Thiết kế AI-SDLC | Bạn và agent brainstorm, chốt kế hoạch. Agent tự làm trong phạm vi, đưa bằng chứng để bạn review. | Xem mục 2 và 5 trong [quy trình AI-DLC](DevHub-AI-DLC.md). |
| Thêm đánh giá và phản hồi | Giữ kết quả đầu tiên kể cả khi đã sửa. Một lượt thử lại thuộc cùng phiếu. | So [nhật ký sự kiện](DevHub-nhat-ky.md) với [bài học áp dụng lại](DevHub-bai-hoc.md). |
| Làm bảng cục bộ | Dùng Python để ghi, HTML và JavaScript để đọc. Người xem mở được bản lưu ngay cả khi không có máy chủ. | Trong [hướng dẫn chạy](DevHub-UI/README.md), tra sự khác nhau giữa `report` và `stage`. |
| Đổi sang pixel art | Dùng chặng, nhân vật và kho đồ để biểu diễn dữ liệu sẵn có. | Chuyển qua lại giữa Bản đồ và Danh sách rồi so số bước hoàn tất. |

**Ranh giới của phiên bản đang học.** Quy trình 0.9 mô tả cách tổ chức công việc. Giao diện 0.10 và công cụ `hub.py` thực sự ghi, đọc và trình bày báo cáo. DH-001 có một agent thật là Codex. Bốn vai trong SHOP-142 do `demoData(frame)` dựng từ dữ liệu giả. Bấm Phát chỉ chuyển khung mô phỏng. Bản này chưa tự đọc Jira, phân việc cho nhiều công cụ, chạy Flutter hay .NET, tự huấn luyện mô hình hoặc tự duyệt phát hành.

### Cách phân tích trước khi viết code

Ví dụ giả định bạn giao “Cho app hiện lý do hủy đơn, thiếu thì bổ sung BE. Game chỉ nghĩ ý tưởng thưởng ngày”. Tôi sẽ tạo hai phiếu độc lập. Với game, đầu ra là đề xuất. Với app, trước hết đọc hợp đồng API để biết điều kiện sửa backend có xảy ra không. Nếu backend đã trả đủ dữ liệu, phép thử cần chứng minh app đọc và hiển thị đúng. Nếu phải bổ sung trường, thêm kiểm tra app cũ vẫn đọc được.

Cách tự luyện là viết **một câu kết quả có thể quan sát** trước khi chọn công cụ. “Đã sửa model” chỉ mô tả thay đổi kỹ thuật. “Khi mở lại đơn vừa hủy, người mua thấy đúng lý do mình đã chọn” cho ta điểm kết thúc để kiểm tra.

## 2. Nhìn dữ liệu trước khi đọc giao diện

Một **workflow** là một lượt theo dõi có mã riêng. **Chặng** là mốc của cả lượt. **Agent** là bên đang làm việc. **Artifact** là sản phẩm có thể mở xem. **Sự kiện** ghi lại một thay đổi. **Bằng chứng** là dữ liệu đủ để đối chiếu với một yêu cầu cụ thể. Một file mang tên “test đạt” vẫn cần được đọc và đối chiếu.

```text
Duy + agent chốt mục tiêu, giới hạn, tiêu chí
              ↓
Đầu mối nhận báo cáo → hub.py → cập nhật một workflow
                                  ├─ feed.js       → mốc mới cho tab đang mở
                                  └─ DevHub.html   → bản lưu khi mở trang
                                           ↓
                   Bản đồ · Đội hình · Kho đồ · Nhật ký
```

Trong `hub.py`, một đối tượng gốc chứa `revision`, `current` và `runs`. `current` là mã mặc định. Một liên kết có `#DH-001` có thể ghim riêng lượt đang xem. Mỗi phần tử trong `runs` có bốn danh sách quan trọng.

| Danh sách | Câu hỏi nó trả lời | Cách tra trong mã |
|---|---|---|
| `steps` | Cả chặng nào đã hoàn tất? | `steps[step - 1]` vì lệnh đếm từ 1 và mảng đếm từ 0. |
| `agents` | Ai làm gì, ở bước nào, báo lần cuối khi nào? | Tìm theo `name` trong lượt. Hai phiên cần tên khác nhau. |
| `files` | Có thể mở bản tài liệu nào? | Tìm theo đường dẫn tương đối `file`. Đăng ký lại cùng đường dẫn thay bản hiển thị. |
| `events` | Gần đây đã xảy ra chuyện gì? | `event()` chèn sự kiện mới vào đầu danh sách. |

**Thử phân biệt hiện tại và lịch sử.** Nếu QA chuyển từ `blocked` sang `done`, hàng QA chỉ giữ kết quả mới. Hai mốc báo cáo vẫn có thể xem trong nhật ký hoạt động. Sự kiện hiện giữ người gửi, lời báo, bước, thời gian và tham chiếu. Nó thiếu một số thông tin như toàn bộ trạng thái trước và sau. Vì vậy không thể dựa vào riêng `events` để dựng lại mọi phiên bản cũ.

### Ba nơi dễ nhầm

- **Nhật ký trên UI** lấy từ `events`, giúp xem diễn biến một workflow.
- **[Sổ đánh giá](DevHub-nhat-ky.md)** ghi cả sai sót, lần sửa và kết quả kiểm tra lại theo mã NK. Đầu mối phải ghi các nhận xét đó.
- **[Danh mục bài học](DevHub-bai-hoc.md)** rút ra quy tắc kiểm tra có phạm vi theo mã BH. Agent đọc lại trước khi lập kế hoạch. Việc lưu file tự nó chưa đảm bảo một công cụ khác sẽ đọc và áp dụng.

## 3. Theo dấu một báo cáo QA

Xét lượt thực hành `LAB-01` có năm bước mặc định. Ba bước đầu đã xong, QA đang kiểm tra, bước review còn chờ. Hãy dự đoán kết quả trước khi đọc tiếp. Các lệnh trong chương này dùng bản sao tạo ở chương 6.

```sh
python3 DevHub-UI/hub.py report LAB-01 QA 4 blocked "Mất kết nối iOS"
```

Đọc từ trái sang phải. `report` là động tác. `LAB-01` là lượt. `QA` là người gửi. `4` là chặng. `blocked` là trạng thái của QA. Phần trong dấu ngoặc kép là lời báo. Câu lệnh chưa nói kết luận của cả chặng.

### Đọc Python theo đường chạy

Mở [hub.py](DevHub-UI/hub.py). Bắt đầu bằng `main()` ở dòng 181. Bạn có thể tìm theo tên hàm nếu mã thay đổi sau bản này.

1. `parse()`, dòng 147–179, chuyển tham số dòng lệnh thành `args`. Nó giới hạn các tên trạng thái. Bước có tồn tại trong lượt này hay không được kiểm tra sau khi nạp dữ liệu.
2. `load()`, dòng 36–47, đọc phần JSON bên trong `feed.js`. Nếu file này không tồn tại, hàm lấy bản nhúng trong HTML. Nếu file có nhưng hỏng cấu trúc, lệnh báo lỗi.
3. `perform()`, dòng 119–135, tìm đúng bước và đúng người. Đọc kỹ bốn dòng sau, trích từ nhánh `report`.

```python
a.update(step=step, state=args.state, task=args.message, at=now())
# Lược phần cập nhật tên vai trò.
if args.phase:
    row.update(state=args.phase, note=args.message, at=a['at'])
event(r, 'agent', args.agent, args.message, step, args.agent)
```

`a` tham chiếu đến hàng QA. `row` tham chiếu đến bước thứ tư. Dòng đầu luôn chạy. Dòng sửa `row` chỉ chạy nếu có `--phase`. Khi nhiều người cùng kiểm tra, một người xong phần Android chưa đủ để kết luận phần iOS cũng xong.

4. `save()`, dòng 48–56, tăng `revision` rồi ghi cùng dữ liệu ra hai tệp. Mỗi lần ghi qua tệp tạm và `os.replace`. Nếu tiến trình dừng giữa hai lần thay tệp, hai bản vẫn có thể lệch.
5. Ở dòng 183–188, khi có `fcntl`, tiến trình giữ khóa qua cả vòng đọc, sửa và lưu. Nếu chỉ khóa lúc ghi, hai tiến trình có thể cùng đọc bản 10 rồi lần lượt ghi hai bản 11, làm mất một thay đổi. Khóa này chỉ giúp khi các bên cùng tuân theo cơ chế đó.

### Giải câu hỏi mở đầu

| Quan sát | Giá trị ngay sau lệnh | Hàm quyết định |
|---|---|---|
| Người thực hiện | QA bị chặn | `perform()` sửa `agents`. |
| Bước 4 | Vẫn đang làm | `args.phase` đang trống. |
| Tiêu đề | Bị chặn | `overall()` kiểm tra có agent nào bị chặn trước. |
| Nhân vật | QA tại bước 4 | `leader()` ưu tiên agent bị chặn. |
| Thanh tiến độ | 3/5 = 60% | `flow()` chỉ đếm bước có `state === 'done'`. |

Sau khi xác minh rằng thiếu iOS thực sự ngăn nghiệm thu cả chặng, đầu mối có thể ghi đồng thời hai trạng thái.

```sh
python3 DevHub-UI/hub.py report LAB-01 QA 4 blocked "Mất kết nối iOS" --phase blocked
```

Lúc này công trình kiểm thử cũng có màu cảnh báo. Tiến độ vẫn là 60%. Nếu chỉ muốn đổi kết luận của một chặng, dùng `stage`. Nếu cần ghi người thực hiện và chặng cùng lúc trong một lần lưu, dùng `report` kèm `--phase`.

**Điểm yếu đáng học.** Công cụ kiểm tra cú pháp và số bước, nhưng chưa buộc người báo nộp kết quả test trước khi nhận `done`. Đánh giá bằng chứng vẫn là trách nhiệm trong quy trình. Đây là lý do chưa thể dùng thanh 100% để bật tự động phát hành.

## 4. Vì sao nhân vật biết đi đâu?

Mở [DevHub.html](DevHub.html#DH-001) bằng IDE ở chế độ mã nguồn và tìm theo tên hàm. Hai dòng chứa dữ liệu nhúng và ảnh pixel rất dài. Bạn có thể thu gọn chúng trong IDE. Các số dòng dưới đây được đối chiếu với bản 0.10.

### Một lần làm mới

Khi mở trang, `db` lấy bản lưu từ phần tử `initial` ở dòng 581. `draw()` chọn workflow rồi vẽ giao diện. Sau đó `poll()` tạo thẻ script đọc `DevHub-UI/feed.js`. File này chứa lời gọi `window.devhubUpdate(...)` với dữ liệu mới.

| Hàm | Dòng | Điều nên kiểm tra khi debug |
|---|---|---|
| `poll()` | 915–928 | Tab hiện kiểm tra nguồn khoảng 4 giây một lần. Khi thẻ bị ẩn, nhịp tự động được bỏ qua. |
| `window.devhubUpdate` | 906–914 | Chỉ bản có `revision` lớn hơn bản đang xem mới vào `pending`. |
| `apply()` | 896–905 | Khi bạn mở chi tiết, đang mô phỏng hoặc nhập bộ lọc, giao diện có thể hoãn thay dữ liệu. |
| `draw()` | 779–785 | Chọn workflow đang xem, dựng lại HTML, cập nhật kết nối và vị trí nhân vật. |

**Tại sao dùng hai bản lưu?** Mở trực tiếp HTML rất tiện. File đi kèm giúp tab nhận mốc mới mà không phải tải lại toàn bộ trang. Đổi lại, dữ liệu xuất hiện ở cả hai nơi. `feed.js` còn được chạy như mã JavaScript. Chỉ mở bản do bạn quản lý. Nếu chỉ cần chia sẻ kết quả, hãy xuất bản tóm tắt đã lọc riêng. Đừng gửi cả thư mục dashboard khi bên nhận chỉ được xem một phiếu.

### Từ trạng thái đến tọa độ

`overall()` chọn trạng thái tiêu đề. `hotIndex()` chọn công trình cần chú ý. `leader()` ưu tiên agent bị chặn, rồi agent đang làm, cần xác minh và chờ review. Nếu chưa tìm thấy, hàm thử lấy người ở bước được nhấn mạnh. Vì hai hàm đọc hai danh sách khác nhau, nhân vật và dấu chỉ chặng có thể tách nhau. Mở **Đội hình** nếu cần xem đồng thời nhiều agent.

Tôi vẽ nền và nhân vật ở độ phân giải thấp rồi nhúng ảnh vào đối tượng `pixels`. CSS `image-rendering: pixelated` giữ cạnh vuông khi phóng to. Các công trình là nút HTML đặt trên nền. Chọn một nút truyền mã bước tới hàm mở chi tiết. Cách này cho phép dùng cùng dữ liệu với chế độ Danh sách.

Đây là phần tính tọa độ viết lại cho dễ đọc từ `gamePosition` ở dòng 631.

```js
function position(i, count) {
  const x = count === 1 ? 300 : 60 + 480 * i / (count - 1)
  const y = Math.round(106 + 12 * Math.cos((x - 60) * Math.PI / 60))
  return [x, y]
}
```

Bản đồ rộng 600, cao 168 đơn vị. Bỏ lề hai bên mỗi bên 60, còn 480 để chia đều. Năm chặng tạo bốn khoảng. Bước 4 có chỉ số `i = 3` nên `x = 60 + 480 × 3 / 4 = 420`, đúng 70% chiều rộng. `cos(6π) = 1` nên `y = 118`. Thử thay x bằng 120. Lúc này cos(π) = −1 và y = 94. Vì sao đường uốn lượn mà năm công trình lại thẳng hàng? Khoảng cách 120 giữa hai chặng bằng đúng một chu kỳ của hàm cos, nên năm điểm đặt công trình có cùng độ cao.

`flow()` dịch nhân vật sang trái 39 đơn vị để tránh che công trình. `moveHere()` nội suy 41 vị trí trong 850 ms khi đủ điều kiện chuyển động. Đổi hiệu ứng không thay đổi kết quả test. Nếu chỉ có một bước, nhánh `count === 1` đặt nó ở giữa và tránh phép chia cho 0.

### Khi bảng có vẻ đứng yên

1. Xem mình đang chọn đúng mã, đang ở mô phỏng hay đang mở khung chi tiết.
2. Kiểm tra đầu mối đã gửi `report`, `stage` hoặc `sync` chưa. Việc sửa file trong IDE không tự gọi `sync`.
3. Đọc giờ mốc cuối. Sau 5 phút, một bản ghi `active` có thể hiển thị “Cần xác minh”. Đây là giá trị tính khi xem. Dữ liệu gốc vẫn là `active`.
4. Nếu thấy “Bản lưu cục bộ”, thử tải lại HTML. Nếu hai file có `revision` khác nhau, đối chiếu nguồn và lịch sử trước khi tiếp tục ghi.

## 5. Làm sao biết kết quả thật sự đúng?

Quay lại tính năng lý do hủy đơn. Giả sử người dùng chọn **Giao quá chậm**. App gửi nhầm mã và backend lưu **Đổi ý**. Khi mở lại, ứng dụng đọc đúng những gì backend trả về. Phép kiểm “app hiển thị giống API” có thể xanh. Người mua vẫn nhận kết quả sai.

| Tầng kiểm tra | Một phép kiểm có ích | Điểm có thể bỏ lọt |
|---|---|---|
| Unit | Hàm chuyển mã lý do thành nhãn xử lý đúng cả `null`. | Giao diện truyền nhầm mã khi nhấn nút. |
| Widget | Nút chạm được khi tăng cỡ chữ. Nếu thiếu lý do, ẩn cả dòng. | Dữ liệu giả khác phản hồi thật. |
| Integration theo plan | Flutter mở đúng đơn có sẵn qua bản API .NET thử. Đối chiếu mã đơn và dữ liệu trên từng nền tảng. | Luồng tạo thay đổi có thể ghi sai ngay từ đầu. |
| E2E theo plan | Ghi lại lựa chọn ban đầu, hủy từ app, mở lại, đọc độc lập đơn cùng mã và đối chiếu với lựa chọn gốc. | Có thể bỏ sót tác động trùng nếu không kiểm tra số lần ghi. |

Đây là cách chia trách nhiệm kiểm tra của DevHub. Một bộ công cụ có thể thực hiện nhiều tầng. Hãy phân biệt theo điều được chứng minh. Khi mất kết nối sau lúc server đã ghi, thử lại với dữ liệu thử và kiểm tra số lần hủy thật. Chưa quan sát được tác động thì ghi rõ còn thiếu bằng chứng.

### Đừng trộn ba mẫu số

- **Tiến độ** đếm chặng. Bốn trong năm chặng hoàn tất cho 80%.
- **Bằng chứng** đếm tiêu chí bắt buộc đã xác minh. Năm trong sáu tiêu chí có bằng chứng vẫn có thể thiếu E2E iOS bắt buộc.
- **Độ tin cậy** cần nhiều phiếu phù hợp đã được đối chiếu. Ví dụ giả, trong 20 phiếu mà hệ thống dự đoán sẽ cho qua và đã biết kết quả, 2 phiếu sai theo plan. Tỷ lệ cho qua sai quan sát được là 2/20 = 10%. Các phiếu thiếu kết luận phải được báo riêng.

DH-001 được Duy chấp nhận về giao diện ở NK-031. Mốc NK-030 vẫn ghi rõ giới hạn của kiểm thử. Hai nhận xét cùng đúng. Hiện ở A0 với review của Duy. A1 là đề xuất lưu quyết định giả định trước review rồi đối chiếu. Đọc [thiết kế độ tin cậy, mục 4–5](DevHub-do-tin-cay.md) để hiểu khi nào có đủ dữ liệu xét tăng quyền.

### Một lỗi tôi đã gặp

Ở NK-022, bộ kiểm tra đếm được 8 phần tử artifact dù dữ liệu có 7 file. Một SVG dùng chung lớp `file` với nút mở artifact. Tôi tách lớp icon thành `ico-file` rồi so sánh số nút với số bản ghi. Đến bản pixel art, một kiểm tra cũ lại cấm mọi ảnh trên trang. Điều cần bảo vệ là văn bản từ báo cáo không tạo được thẻ ảnh tùy ý. Bản kiểm tra mới xem đúng vùng chứa văn bản và chỉ chấp nhận bộ ảnh giao diện đã khai báo.

Đó là cách viết một bài học dùng lại được. Ghi **điều kiện xuất hiện**, **sai lệch quan sát được**, **cách bắt lỗi** và **trường hợp hợp lệ vẫn phải qua**. Tra BH-08 trong [danh mục bài học](DevHub-bai-hoc.md).

## 6. Tự chạy và sửa một lỗi nhỏ

Bạn cần Python 3.9 trở lên. Bài tập dùng thư viện chuẩn và bản sao của [hub.py](DevHub-UI/hub.py). Không cần tài khoản Jira, API key, Flutter SDK hay thiết bị. [lab.py](DevHub-UI/lab.py) bỏ dữ liệu workflow thật khỏi HTML trước khi ghi bản sao, tạo nguồn dữ liệu mới và gọi công cụ bằng tiến trình con. Mở Terminal tại thư mục gốc chứa setup.py. Nếu vừa clone, chạy python3 setup.py trước khi làm bài.

### Lượt một · Xem kết quả mẫu

```sh
python3 DevHub-UI/lab.py
```

Chương trình dùng thư mục tạm và tự dọn sau khi chạy. Hãy đọc hai dòng giữa để xem điều gì thay đổi khi thêm `--phase`.

| Mốc | QA | Bước 4 | Bước 5 | Xong |
|---|---|---|---|---|
| Đang kiểm tra | active | active | queued | 3/5 |
| Chỉ đổi QA | blocked | active | queued | 3/5 |
| Chặn cả chặng | blocked | blocked | queued | 3/5 |
| Xong kiểm thử | done | done | queued | 4/5 |
| Chờ review | done | done | review | 4/5 |
| Đã duyệt trong bài tập | done | done | done | 5/5 |

### Lượt hai · Tự điều khiển

Vẫn ở thư mục `outputs`, chạy hai lệnh dưới. Tham số `--out` giữ lại bản sao ở mốc đầu. Nếu đã có `lab-01`, chọn tên mới cho cả hai lệnh. Chương trình từ chối ghi đè. Từ đây chỉ dùng Terminal ở thư mục vừa tạo.

```sh
python3 DevHub-UI/lab.py --out lab-01
cd lab-01
```

Mở `DevHub.html` **trong lab-01**. Bạn chỉ thấy LAB-01. Nếu thấy DH-001 hoặc DH-002, bạn đang xem bảng chính. Thao tác nhanh sau lúc tạo giúp tránh mốc 5 phút của trạng thái cũ.

**Thử A.** Dự đoán màu chặng 4. Chạy từng dòng, đợi một nhịp cập nhật hoặc tải lại trang sau mỗi dòng.

```sh
python3 DevHub-UI/hub.py report LAB-01 QA 4 blocked "Mất kết nối iOS"
python3 DevHub-UI/hub.py report LAB-01 QA 4 blocked "Mất kết nối iOS" --phase blocked
```

**Thử B.** Mở vật phẩm E2E. Trong IDE, sửa `lab-01/e2e.md` thành “Dữ liệu giả, đã đối chiếu cả hai nền tảng”. Lưu rồi đóng khung xem chi tiết. Bản nào xuất hiện trước khi chạy lệnh sau?

```sh
python3 DevHub-UI/hub.py sync LAB-01
```

Nội dung thay đổi sau khi đồng bộ, nhưng nhãn vẫn là bản nháp. `sync` chỉ cập nhật dữ liệu tệp. Thử đăng ký lại cùng đường dẫn và đưa việc đến bước review.

```sh
python3 DevHub-UI/hub.py add LAB-01 QA 4 e2e.md "Kết quả E2E giả lập" --state ready
python3 DevHub-UI/hub.py report LAB-01 QA 4 done "Đã đối chiếu dữ liệu giả" --phase done
python3 DevHub-UI/hub.py report LAB-01 Lead 5 review "Chờ người duyệt giả lập" --phase review
```

Kết quả cần thấy là một artifact, 4/5 chặng hoàn tất, nhân vật Lead ở review. Chỉ trong bài tập, mô phỏng quyết định cuối.

```sh
python3 DevHub-UI/hub.py report LAB-01 Lead 5 done "Đã duyệt trong bài tập" --phase done
```

**Thử C.** Gửi bước 6 khi chỉ có 5 bước. Hãy dự đoán file nào được ghi.

```sh
python3 DevHub-UI/hub.py stage LAB-01 6 done "Sai chỉ số"
```

Kết quả mong đợi là lỗi “Bước không tồn tại.” Kiểm tra ở dòng 120 dừng `perform` trước khi tới `save`. Trạng thái vẫn là 5/5. Đây là một ca kiểm thử âm, tức là cố ý đưa đầu vào sai để kiểm tra chương trình từ chối đúng.

## 7. Bài sửa code đầu tiên

**Đề bài.** Khi cần khoảng nghỉ, bạn muốn giao diện chờ 10 phút mới cảnh báo im lặng. Chỉ làm trên `lab-01/DevHub.html`. Tìm `const stale=`. Trước khi sửa, giải thích vì sao đổi `setInterval(poll,4000)` sẽ làm sai mục tiêu.

Tách phép tính thành một hàm nhận thời gian, để bạn có thể kiểm tra bằng số thay vì ngồi đợi. Thay dòng định nghĩa `stale` trong bản sao bằng đoạn sau. Giữ nguyên hàm `status` ở dòng kế.

```js
const QUIET_MS = 10 * 60 * 1000
function overdue(item, nowMs, demoMode) {
  return !demoMode && item.state === 'active' &&
    nowMs - Date.parse(item.at) > QUIET_MS
}
const stale = item => overdue(item, Date.now(), demo)
```

Ví dụ kiểm tra độc lập. Dán phần sau ngay dưới hàm trong bản sao, tải lại trang và xem Console. Cũng có thể chạy hai khối mã này cùng nhau bằng Node.js. Các phép kiểm thành công sẽ không in cảnh báo.

```js
const sample = { state: 'active', at: '2026-12-13T09:00:00+07:00' }
const t = Date.parse(sample.at)
console.assert(!overdue(sample, t + 600000, false), 'Đúng ngưỡng')
console.assert(overdue(sample, t + 600001, false), 'Vượt ngưỡng')
console.assert(!overdue(sample, t + 600001, true), 'Mô phỏng')
console.assert(!overdue({ ...sample, state: 'done' }, t + 600001, false), 'Đã xong')
```

**Giải thích.** Dấu `>` có nghĩa là đúng 10 phút vẫn chưa quá ngưỡng. `poll` kiểm soát tần suất đọc nguồn. `stale` quyết định khi nào thông tin đã cũ. Khi đổi ngưỡng thật, nhớ tìm cả câu “5 phút” trong hướng dẫn và phần trợ giúp. Nếu trang chỉ có bước `done`, thử đưa bước 4 về `active` trên LAB-01 để quan sát.

### Thử review một lỗi ngay trong bản này

Dừng ở mốc **Xong kiểm thử** trong bài sáu mốc. Bốn bước đã `done`. Bước review còn `queued`. Không ai bị chặn. Dashboard có thể vừa hiện **80%** vừa ghi **Chưa bắt đầu**. Tình huống này xuất hiện giữa hai lệnh báo xong kiểm thử và bắt đầu review.

Đọc `overall()` ở dòng 586–591. Hàm lần lượt tìm `blocked`, `active`, `stale`, `review` và `queued`. Nó tìm thấy `queued` trước khi xét lựa chọn cuối cùng. Nhãn dành cho **một bước chưa bắt đầu** vì vậy được dùng cho **cả workflow đã làm được bốn bước**.

**Bạn thử sửa trên bản sao.** Đề xuất thêm một trạng thái chỉ để hiển thị “Đang chờ bước tiếp” khi có cả `done` và `queued`, sau khi đã ưu tiên lỗi, công việc đang làm, tín hiệu cũ và review. Cập nhật nhãn và kiểu hiển thị tương ứng. Không ghi đè dữ liệu bước để sửa chữ trên giao diện.

| Đầu vào rút gọn | Kết quả mong muốn sau khi sửa |
|---|---|
| Tất cả `queued` | Chưa bắt đầu |
| Bốn `done` và một `queued` | Đang chờ bước tiếp, 80% |
| Bốn `done`, một `queued` và một agent `blocked` | Bị chặn, 80% |
| Bốn `done` và một `review` | Chờ review, 80% |
| Cả năm `done`, không có agent bị chặn | Hoàn tất, 100% |

Đây là đề xuất cho bài tập. Bản chính giữ nguyên để bạn đối chiếu trước và sau.

### Nếu muốn tự nâng độ khó

- **Dữ liệu.** Thêm trạng thái trước và sau vào sự kiện `report`. Chụp giá trị cũ trước `a.update`. Dùng hai lần báo liên tiếp để kiểm tra sự kiện đầu không bị thay đổi.
- **Giao diện.** Thay đổi độ cao đường đi trong `gamePosition`. Tra cả `flow` và `moveHere` để hiểu vì sao ba nơi cùng dùng hệ số 12. Gom chúng về một hàm `roadY(x)`. Đường mòn trong ảnh nền đã được vẽ sẵn nên khi đổi biên độ, bạn còn phải xử lý sự khớp giữa hình nền và tọa độ.
- **Độ tin cậy.** Tạo một bản thử từ chối đánh dấu kiểm thử hoàn tất khi thiếu xác nhận cho một nền tảng bắt buộc. Thử cả trường hợp tính năng chỉ tác động Android. Trước khi code, phải biết phạm vi nền tảng lấy từ đâu.

## 8. Chuyển kiến thức về dự án của bạn

Hãy thử dựng lại cùng ví dụ trên công nghệ bạn quen. Các tên dưới đây là gợi ý thiết kế cho bài tập, chưa có trong mã DevHub.

| Ý tưởng trong bản thử | Nếu bạn viết Flutter | Nếu bạn viết backend .NET |
|---|---|---|
| `steps` và `agents` độc lập | Tạo `StepState` và `AgentState`. Widget nhận dữ liệu đã tính. | Tách cập nhật báo cáo agent khỏi quyết định hoàn tất chặng. |
| `overall`, `leader`, `stale` | Viết hàm tính từ state và đồng hồ có thể thay trong test. | Tạo dịch vụ đọc bản ghi, thời gian và chính sách để trả kết quả. |
| `revision` | Khi hai phản hồi về ngược thứ tự, thử loại bỏ bản cũ. | Dùng phiên bản khi cập nhật, kiểm thử hai người ghi trên cùng bản. |
| `events` và `files` | Tách dòng lịch sử khỏi màn hình xem tài liệu. | Lưu thông tin phiên bản, chủ sở hữu và quyền đọc của từng artifact. |
| `report` và `--phase` | Hiển thị rõ ai bị chặn, bước nào còn làm được. | Thiết kế lệnh cập nhật riêng, kiểm tra quyền và bằng chứng trước khi chấp nhận. |

**Bài tốt nghiệp nhỏ.** Trong một dự án thử, tạo một màn hình Flutter chỉ có tên nhiệm vụ, số chặng xong và tên agent cần chú ý. Dùng sáu mốc của chương 6 làm dữ liệu. Thử thêm tình huống bản 9 về sau bản 10. Khi màn hình giải thích được vì sao QA bị chặn trong khi bước 4 vẫn đang làm, bạn đã hiểu phần quan trọng nhất.

Để phản biện thiết kế của tôi, hãy chọn một giới hạn cụ thể. Ví dụ, mở `hub.py` và tìm xem hệ thống dựa vào đâu để tin người báo `done`. Viết một ca sai khiến nó vẫn hiện xanh. Đề xuất dữ liệu cần lưu, điều kiện từ chối và một ca hợp lệ phải được giữ nguyên. Đây là bài tập có ích trước khi cân nhắc trao thêm quyền cho agent.

### Lần tới khi nhờ AI làm một task

Bạn có thể dùng yêu cầu sau để học dần trong lúc làm việc.

> Trước khi code, nêu kết quả người dùng sẽ thấy và một tình huống dễ làm sai. Sau khi làm, chọn một thay đổi quan trọng, chỉ cho tôi đường đi từ đầu vào tới kết quả, trích đoạn mã ngắn nhất giải thích được quyết định, rồi cho một bài tập nhỏ có đáp án để riêng. Ghi rõ điều đã kiểm tra và điều còn chưa biết.

**Tra cứu nhanh.** [Quy ước agent](AGENTS.md) · [Thiết kế AI-SDLC](DevHub-AI-DLC.md) · [Cách chạy bảng](DevHub-UI/README.md) · [Mã CLI](DevHub-UI/hub.py) · [Bài thực hành](DevHub-UI/lab.py) · [Thiết kế đo lường](DevHub-do-tin-cay.md).
