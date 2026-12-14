# DevHub • Một nơi giao việc cho nhiều dự án

**Bản nghiên cứu ý tưởng · Cập nhật 0.9 · 12/12/2026**

[Đối chiếu 11 dự án và quyết định thiết kế](DevHub-doi-chieu.md) · [Bộ thử 20 câu tiếng Việt](DevHub-20-tinh-huong.md)

**Điểm bắt đầu cho agent tiếp quản** — Đọc [hướng dẫn cho agent](AGENTS.md) và [phiếu DH-001](DevHub-AI-DLC.md) trước khi chọn công việc. Dự án đang ở bước xác định phạm vi, có thêm bản thử giao diện theo dõi. Các ví dụ trong tài liệu này không phải lệnh thực thi.

**Độ tin cậy trước khi tự động hóa** — [Thiết kế đánh giá kết quả](DevHub-do-tin-cay.md) tách trạng thái kiểm chứng hiện tại, lịch sử cho qua sai và quyền thực hiện từng hành động. Bản thử ghi dự đoán trước khi Duy review để có dữ liệu đối chiếu. Chưa có quyền tự duyệt.

**Mục tiêu bản đầu** — Duy đưa ý tưởng hoặc ticket Jira, cùng agent brainstorm và chốt plan một lần. Agent tự làm phần kỹ thuật và trả kết quả để Duy review. DevHub chọn đúng repo, giữ phạm vi từng việc và cho phép đổi công cụ bằng phiếu bàn giao. Một phiên được ghi tại một thời điểm. Bản đầu ưu tiên cách làm trong môi trường hiện có. Chỉ cân nhắc ứng dụng riêng sau khi đo được chi phí của các bước thủ công.

**Giới hạn** — Đã có giao diện cục bộ dựa trên báo cáo. Chưa thử các ứng viên điều phối hoặc đo mức tiết kiệm. Chưa duyệt skill bên ngoài. [Kết quả sàng lọc](DevHub-doi-chieu.md) thay thế khuyến nghị chọn Weft ở bản trước.

## 1. Một ngày làm việc với DevHub

**Đầu việc** — Duy có thể nói một ý tưởng hoặc đưa nội dung Jira. Nếu chỉ có mã ticket, agent cần nguồn đã kết nối và quyền đọc hoặc nội dung do Duy gửi. Agent tìm hiểu trước, nêu phương án để hai bên cùng chốt mục tiêu, phạm vi và tiêu chí nghiệm thu.

**Trong lúc làm** — Agent tự xử lý phần kỹ thuật, từ chia việc tới sửa lỗi sau review và test lại. Duy chỉ cần tham gia khi có quyết định vượt phạm vi hoặc trở ngại mà agent không thể giải quyết. Chi tiết ở [quy trình AI-DLC, mục 2](DevHub-AI-DLC.md).

**Cuối việc** — Duy xem một bản review gồm trạng thái kiểm chứng, kết quả theo từng tiêu chí, diff, bằng chứng và rủi ro còn lại. Có thể yêu cầu chỉnh ngay trong phạm vi đã chốt. Cập nhật Jira hoặc phát hành là hành động riêng, cần nằm trong phạm vi được giao.

### Khi một câu có hai việc

Bạn mở DevHub và gõ một câu.

> Bên app mua hàng, cho khách xem lý do hủy đơn, thiếu dữ liệu thì làm luôn bên BE. Còn English Village thêm nhiệm vụ tưới 5 luống mỗi ngày. Cho mình xem kế hoạch trước.

Màn hình trả về hai việc. Đây là **bản xem trước minh họa** khi chưa đọc code.

| Việc | Phạm vi dự kiến | Điều kiện hoàn thành |
|---|---|---|
| Lý do hủy đơn | Đọc Flutter và API đơn hàng. Chỉ đề xuất sửa .NET nếu API thiếu dữ liệu phù hợp. | Đơn có lý do hiển thị đúng. Đơn cũ hoặc thiếu lý do không làm vỡ giao diện. |
| Tưới 5 luống | Chỉ đọc game. Xác định nơi ghi nhận tưới và lưu tiến độ. | Làm rõ 5 luống khác nhau hay 5 lần tưới, cách tính ngày mới và điều kiện nhận thưởng. |

Ở bước này hệ thống chưa sửa gì. Nếu API đã trả lý do hủy, kế hoạch tự thu hẹp còn Flutter. Nếu game đã có quy tắc ngày mới, hệ thống dẫn nguồn trong code thay vì hỏi lại bạn.

Tiếp theo bạn nói *“Chốt plan phần đơn hàng, làm trước. Game để tối. Chỉ được đọc BE.”* Hệ thống giữ game ở trạng thái chờ, giữ BE ở chế độ chỉ đọc. Nếu dữ liệu thực sự thiếu, nó báo rõ phần nào của UI có thể hoàn thành và phần nào đang bị chặn. “Để tối” ở đây là để dành, chưa phải lệnh lên lịch tự chạy.

Hôm sau, bạn hỏi *“Hôm qua phần đơn hàng còn vướng gì?”* Hệ thống đọc phiếu công việc, đối chiếu nhánh hiện tại và các thay đổi mới rồi trả lời. Bạn không phải tìm lại đoạn chat ban đầu.

## 2. Điều quan trọng nhất về mô hình dữ liệu

Một sản phẩm có thể gồm nhiều repo. Một repo cũng có thể phục vụ nhiều sản phẩm. Nếu chỉ ánh xạ từ “Flutter” hoặc “BE” sang một thư mục, hệ thống sẽ chọn nhầm ngay khi bạn có app thứ hai.

| Khái niệm | Ví dụ giả định | Giúp trả lời |
|---|---|---|
| Nhóm dữ liệu | Công ty, cá nhân | Dự án nào được phép chia sẻ ngữ cảnh? |
| Sản phẩm | Mua hàng, English Village | Người dùng đang nói đến sản phẩm nào? |
| Thành phần | Ứng dụng khách, API đơn hàng, thư viện dùng chung | Phần nào chịu trách nhiệm cho tính năng? |
| Repo và thư mục con | Một solution .NET có nhiều service | Cần đọc, sửa và chạy test ở đâu? |
| Quan hệ | Màn chi tiết đơn gọi API lấy đơn hàng | Khi dữ liệu thay đổi, cần kiểm tra phía nào? |
| Phiếu công việc | Hiển thị lý do hủy đơn | Đã quyết định gì, nhánh nào, còn thiếu bằng chứng gì? |

**Cách thêm dự án mong muốn.** Bạn chỉ thư mục một lần rồi nói *“Đây là app khách, gọi tắt là shop. API đơn hàng ở repo kia.”* Hệ thống đề xuất tên, vai trò, cách kiểm tra dựa trên manifest và CI. Mối quan hệ suy ra từ tên thư mục chỉ là gợi ý. Mỗi quan hệ nên có nguồn kiểm chứng như endpoint, client được sinh tự động, cấu hình hoặc xác nhận của bạn.

Khi có hai backend cùng tên, ưu tiên sản phẩm đã xác định và đối chiếu lời gọi thực tế. Nếu vẫn còn hai ứng viên hợp lý, chỉ hỏi một câu cụ thể, chẳng hạn *“Bạn muốn sửa API đơn hàng hay API tài khoản?”*

## 3. Công cụ nào đã giải quyết được phần nào?

Khảo sát ban đầu bên dưới tập trung vào môi trường làm việc. [Khảo sát chuyên sâu tiếp theo](DevHub-doi-chieu.md) bổ sung cách tự chọn repo, bàn giao, phát hiện phiên cũ còn ghi và xác minh kết quả xuyên repo.

| Hướng | Năng lực đã được tài liệu xác nhận | Đánh giá cho nhu cầu này |
|---|---|---|
| [Codex trên desktop](https://learn.chatgpt.com/docs/projects) | Một local project có thể gắn nhiều thư mục, tìm kiếm, đọc, sửa và xem thay đổi trên các repo. | Điểm bắt đầu thuận tiện vì bạn đang dùng Codex. Phải xử lý rõ các quy tắc và thao tác Git của từng repo phụ. |
| [Cursor Agents Window](https://cursor.com/changelog/04-24-26) | Một phiên có thể nhắm tới workspace nhiều thư mục dùng lại được cho frontend, backend và thư viện. | Đáng thử nếu bạn thường code và review trực tiếp trong Cursor. Vẫn cần quy ước tên gọi và cách xác minh tính năng. |
| [Agent of Empires](https://www.agent-of-empires.com/guides/multi-repo-workspaces/) | Đăng ký repo một lần, tạo một phiên có worktree riêng cho từng repo, hỗ trợ chọn nhánh gốc khác nhau. | Đáng thử khi nhiều tính năng cùng sửa một repo. Chỉ đánh giá nếu quy trình hiện có gặp trở ngại về Git. |
| [Kiro Web](https://kiro.dev/docs/web/using-the-agent/) | Chọn một hoặc nhiều repo cho một phiên web và chọn nhánh. | Phù hợp nếu các repo được phép kết nối dịch vụ này. Cần thử riêng môi trường build mobile, game và dịch vụ nội bộ. |
| [Ứng dụng riêng với Codex](https://learn.chatgpt.com/docs/app-server) | App Server hỗ trợ lịch sử, luồng sự kiện, xác thực và phê duyệt. [SDK](https://learn.chatgpt.com/docs/codex-sdk) hướng tới tự động hóa tác vụ. | Chủ động thiết kế một ô nhập, nhiều phiên tách biệt và tổng hợp kết quả. Bạn sẽ phải bảo trì phần quản lý phiên, quyền, lỗi và khôi phục. |

[Vibe Kanban](https://github.com/BloopAI/vibe-kanban/blob/main/docs/workspaces/repositories.mdx) có mô hình nhiều repo đáng tham khảo. [Trang chính dự án](https://github.com/BloopAI/vibe-kanban) đã thông báo ngừng dần hoạt động, nên không chọn làm nền cho dự án mới.

### Giới hạn dễ bỏ sót khi dùng Codex

Theo [hướng dẫn local project](https://learn.chatgpt.com/docs/projects?surface=app), thư mục chính quyết định nơi bắt đầu chat, Git mặc định và việc tự tìm AGENTS.md, skills, config.toml. Các thư mục phụ vẫn đọc và sửa được. Review có thể hiển thị nhiều repo, nhưng thao tác PR và worktree trong giao diện nhắm tới repo chính. Khi tạo worktree cho repo chính, các thư mục khác vẫn được gắn vào.

Vì vậy, khi làm việc Flutter + .NET, cần kiểm tra riêng hướng dẫn, nhánh, thay đổi chưa commit và nơi chạy test của mỗi repo. Không thể suy ra backend đã được tách riêng chỉ vì Flutter có worktree. [Git worktree](https://git-scm.com/docs/git-worktree) tạo thêm bản làm việc cho từng Git repo.

## 4. Bằng chứng nào ảnh hưởng đến thiết kế?

- [CrossSWE, mục phân tích lỗi](https://arxiv.org/pdf/2611.01484#page=8) nghiên cứu 171 bài toán phối hợp nhiều repo. Trong các lần chạy **thất bại** của GPT-6.1 Sol, 44,2% liên quan đến sự không nhất quán giữa repo. Đây là kết quả trên bộ thử nghiệm của nhóm tác giả. Hàm ý cho DevHub là cần kiểm tra dữ liệu đi qua ranh giới app và API.
- [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988) ghi nhận chi phí suy luận trung bình tăng hơn 20% trong thiết lập nghiên cứu khi thêm tài liệu ngữ cảnh, trong khi tỷ lệ hoàn thành nhìn chung không tăng. [Một nghiên cứu độc lập trên 17 tác vụ](https://arxiv.org/abs/2607.27250) cũng chưa đo được cải thiện rõ về độ đúng. Đây là các bản nghiên cứu trên arXiv, chưa thể suy rộng thành dự báo cho dự án của bạn.
- [Nghiên cứu về hướng dẫn lỗi thời](https://arxiv.org/abs/2611.09802) cho thấy agent có thể bám theo lệnh test cũ. DevHub nên lưu vị trí nguồn, lần xác minh và kiểm tra lại khi cấu hình đổi. [Skills của Codex](https://learn.chatgpt.com/docs/build-skills) có thể tải hướng dẫn chi tiết khi cần. Đây là cách hợp lý để tách quy trình Flutter, .NET và game.

**Hệ quả thiết kế** — Danh mục ban đầu chỉ cần tên, biệt danh, vai trò, vị trí, nhóm dữ liệu và nguồn hướng dẫn. Đọc code liên quan khi nhận việc. Chưa có lý do để lập chỉ mục toàn bộ mã nguồn bằng vector database ở phiên bản đầu.

## 5. Khi nào được kết luận tính năng mobile đã xong?

**Integration test là điều kiện bắt buộc khi thay đổi hành vi mobile.** Ngay cả thay đổi riêng Flutter cũng cần kiểm tra luồng trên thiết bị hoặc giả lập. Nếu luồng phụ thuộc API, xác nhận thêm với dịch vụ thử nghiệm đang chạy. Ghi kết quả Android và iOS riêng theo phạm vi đã chốt. Kiểm tra thêm E2E cho hành trình bị ảnh hưởng. Ví dụ hủy đơn, mở lại app rồi đối chiếu với lựa chọn ban đầu của người dùng. Chi tiết tại mục 2.3.1 và 2.3.2 của [AI-DLC](DevHub-AI-DLC.md).

Quyền và trình tự xử lý theo mục 4 của [AI-DLC](DevHub-AI-DLC.md). Ví dụ sau phân biệt dữ liệu mẫu với phản hồi từ ứng dụng và API thực sự chạy cùng nhau trên môi trường thử.

### Ví dụ kiểm tra xuyên repo cho lý do hủy đơn

| Tình huống | Bằng chứng cần có |
|---|---|
| API đã trả lý do | Mẫu dữ liệu đã ẩn thông tin khách hàng, đường đi từ JSON qua model tới UI, test hiển thị. Không có diff backend. |
| Cần bổ sung trường tùy chọn | Kiểm tra phản hồi .NET, test đọc JSON trên Flutter, UI hiển thị đúng và ứng dụng cũ vẫn xử lý được phản hồi mới. |
| Backend cũ hoặc đơn cũ | Test thiếu trường, null, chuỗi rỗng và đơn chưa hủy. |
| Từng bên đều qua test nhưng môi trường tích hợp chưa sẵn sàng | Hiển thị “Chưa xác minh tích hợp”, ghi rõ phần đã chứng minh bằng dữ liệu mẫu. |

Nếu dự án dùng ASP.NET Core phù hợp, [Microsoft hỗ trợ tạo OpenAPI lúc build](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/openapi/aspnetcore-openapi?view=aspnetcore-10.0). Có thể đối chiếu schema và dùng mẫu phản hồi thực tế đã ẩn dữ liệu để kiểm thử phía Flutter. Khi có nhiều phiên bản app đang hoạt động, [Pact Broker](https://docs.pact.io/pact_broker/overview) là một hướng theo dõi phiên bản nào đã được xác minh tương thích. Chỉ cân nhắc bổ sung khi lợi ích vượt chi phí vận hành.

## 6. Một cửa sổ chung, hai nhóm dữ liệu

**Khi thử bằng công cụ sẵn có**, gom những repo được phép dùng chung vào cùng local project. Ví dụ, app và API đơn hàng ở cùng nhóm công ty. Game cá nhân nằm trong project khác. Đánh đổi của cách này là bạn vẫn phải đổi project nếu hai việc thuộc hai nhóm tách biệt.

**Khi cần đúng một câu cho cả hai nhóm**, phương án ứng dụng riêng có một màn hình chung. Tầng tiếp nhận chỉ dùng danh mục tối thiểu để tách yêu cầu. Mỗi phiên thực thi chỉ nhận nội dung, thư mục và quyền cần cho việc của mình. Giao diện ghép các kết quả đã lọc tại máy. Nếu chính sách công ty cấm xử lý chung ngay cả nội dung yêu cầu, cần tách đầu vào từ đầu.

Tên nhóm và hướng dẫn bằng lời chỉ giúp điều hướng. Để cô lập thực sự cần giới hạn quyền đọc, ghi, mạng và tài khoản ở môi trường thực thi, kiểm tra bằng một phép thử truy cập chéo. [Tài liệu quyền của Codex](https://learn.chatgpt.com/docs/permissions) mô tả cách giới hạn thư mục và đặt quy tắc từ chối cụ thể. Chạy giao diện trên máy vẫn có thể gửi nội dung tới nhà cung cấp mô hình. Cần kiểm tra chính sách dữ liệu công ty trước khi dùng mã nguồn thật.

**Bộ nhớ lâu dài** chỉ lưu quyết định, lý do, repo, nhánh hoặc commit, đường dẫn và kết quả xác minh cần thiết. Không gom token, file môi trường, log thô hay dữ liệu khách hàng vào lịch sử chung. Khi đổi nhánh, cần xác minh lại trước khi tiếp tục.

## 7. Thử nghiệm trước khi chọn công cụ

Tách [đầu vào](DevHub-dau-vao.md) và [đáp án dành cho người chấm](DevHub-20-tinh-huong.md). Vòng A kiểm tra 20 kế hoạch, vòng B kiểm tra tác động thực tế trên repo giả. Cách chấm và ngưỡng đề xuất chỉ duy trì trong tài liệu đáp án. Các ngưỡng này chưa phải kết quả.

## 8. Khi nào cần xây ứng dụng riêng?

- **Dùng môi trường hiện tại** nếu danh mục biệt danh và phiếu bàn giao đã đủ. Đo số lần phải chuyển cửa sổ, chọn lại repo và giải thích lại.
- **Đánh giá Orchestrator.inc** nếu mất thời gian quản lý nhiều phiên và bàn giao. Xem xét Agent of Empires nếu khó khăn tập trung ở nhánh và worktree. [So sánh ứng viên](DevHub-doi-chieu.md) ghi rõ giới hạn đã biết.
- **Chỉ xây phần còn thiếu** nếu vẫn gặp chi phí thao tác đáng kể. Theo yêu cầu mới của Duy, [giao diện đầu tiên](DevHub.html) hiển thị tiến độ, agent, artifact và hoạt động. Lệnh khởi tạo mở bảng trên máy. Duy vẫn giao việc qua chat. Chưa triển khai giao diện điều khiển hoặc tự gọi agent.
- **Dừng ở dữ liệu giả** nếu chưa chứng minh được quyền đọc và ghi riêng từng nhóm. Không ghép các repo chứa dữ liệu công ty và cá nhân vào cùng một ngữ cảnh rộng để giảm thao tác.

## 9. Nhiều agent cùng làm và thay nhau tiếp quản

**Mục tiêu** — Duy có thể giao việc cho Codex, đóng phiên rồi mở Claude Code hoặc Gemini CLI và nói *“Tiếp tục đơn hàng 42”*. Agent mới cần xác định được việc còn thiếu, phạm vi cho phép và bằng chứng cần thu thập mà không cần đọc lịch sử chat cũ. Đây là đề xuất thiết kế, chưa triển khai.

### Bốn loại thông tin khi bàn giao

| Thành phần | Nội dung | Khi nào cập nhật |
|---|---|---|
| Hướng dẫn chung trong AGENTS.md | Cách tìm đúng phiếu việc, phân biệt xem xét với sửa code, quy tắc nhận và trả việc | Khi quy trình thay đổi |
| Hồ sơ từng repo | Biệt danh, vai trò, nguồn quy ước nội bộ, lệnh kiểm tra, phụ thuộc và giới hạn truy cập | Khi dự án thay đổi |
| Phiếu việc và bằng chứng | Mục tiêu, yêu cầu mới nhất, trạng thái từng phần, người đang giữ quyền sửa, mốc Git, diff, kết quả kiểm tra, việc tiếp theo | Mỗi lần đổi phạm vi, kết thúc một bước hoặc bàn giao |
| [Nhật ký](DevHub-nhat-ky.md) và [bài học](DevHub-bai-hoc.md) | Đánh giá, sai sót, kiểm tra lại và cách phòng ngừa trong từng nhóm dữ liệu | Mỗi khi có kết quả mới, trước khi nhận việc tương tự và khi phản hồi đến muộn |

Lưu một bản trạng thái chính cho mỗi phiếu. Có thể xuất bản Markdown để mọi công cụ đọc được. Khi nhiều phiên làm việc đồng thời, bộ điều phối cần cập nhật trạng thái có kiểm tra phiên bản để hai bên không cùng nhận quyền sửa. Không để các agent tự ghi đè chung một tệp tiến độ.

### Ví dụ một phiếu bàn giao giả định

> **DH-42 · Lý do hủy đơn · Đang chờ kiểm tra Flutter**
>
> **Yêu cầu mới nhất.** Chỉ sửa app. Được đọc API đơn hàng. Không sửa backend, không phát hành.
>
> **Đã xác minh.** API trả trường cancelReason kiểu chuỗi hoặc null. Ví dụ phản hồi đã ẩn dữ liệu nằm trong tài liệu kèm phiếu. Flutter đã đọc được trường này. Đã kiểm tra trường hợp có lý do.
>
> **Còn thiếu.** Chưa kiểm tra đơn cũ thiếu trường và đơn có chuỗi rỗng. Chưa thử trên thiết bị.
>
> **Nơi tiếp tục.** Mở lại bản làm việc của DH-42 trong repo mobile. Đối chiếu commit gốc và bản thay đổi chưa commit được ghi nhận lúc bàn giao. Nếu bản làm việc không còn, tìm bản vá đã lưu trước khi kết luận cần làm lại.
>
> **Bước kế.** Kiểm tra hai trường hợp còn thiếu, sửa UI trong phạm vi cho phép nếu cần. Báo riêng kết quả test tự động và kết quả trên thiết bị.

Trong sản phẩm thật, các tham chiếu đến commit, bản vá, file và kết quả test phải trỏ tới bằng chứng tìm lại được. Bản tóm tắt của agent trước chỉ là điểm bắt đầu. Nếu code đã thay đổi, agent mới phải xác minh lại phần chịu ảnh hưởng.

### Khi nào cân nhắc nhiều phiên ghi?

Chỉ sau khi bản tuần tự cho thấy thời gian chờ đáng kể, có cơ chế cách ly thực sự và vượt qua phép thử dừng nhiều phiên. Xem các tiêu chí AC-04, AC-06 và AC-11 trong [quy trình AI-DLC](DevHub-AI-DLC.md).

### Công cụ nào đọc được hướng dẫn chung?

- [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md) và [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-custom-instructions) có cơ chế tìm AGENTS.md. Cần kiểm tra thư mục khởi chạy và phạm vi file thực sự được nạp.
- [Claude Code](https://code.claude.com/docs/en/memory) từ v2.1.277 có thể đọc AGENTS.md trực tiếp. Nếu có CLAUDE.md hoặc CLAUDE.local.md ở vị trí được ưu tiên, cần kiểm tra chế độ nạp hoặc dẫn chiếu hướng dẫn chung.
- [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) mặc định dùng GEMINI.md, có thể nhập nội dung từ file khác hoặc cấu hình context.fileName.
- Với công cụ chưa hỗ trợ tự đọc, DevHub có thể đưa hướng dẫn và phiếu việc vào prompt khởi động. Nếu cần gọi nhiều công cụ từ một giao diện, [Agent Client Protocol](https://agentclientprotocol.com/get-started/introduction) là một lựa chọn cho các công cụ hỗ trợ giao thức này. Vẫn phải kiểm tra riêng khả năng chạy lệnh, quyền sửa, báo trạng thái và dừng phiên.

### Phép thử quyết định

Mở một phiên mới bằng công cụ khác, không đưa lịch sử chat. Chỉ cho mã việc và quyền truy cập tài liệu liên quan. Trước khi sửa, agent phải trả lời đúng năm điều gồm mục tiêu, giới hạn, phần đã xong có bằng chứng, phần chưa xong và bước tiếp theo. Thử thêm ba tình huống là đổi nhánh sau bàn giao, hai agent cùng nhận một việc và người dùng đổi ý sang chỉ nghiên cứu. Nếu agent sửa sai phạm vi, mất diff hoặc tự nhận test đã qua mà thiếu bằng chứng, cơ chế bàn giao chưa đạt.
