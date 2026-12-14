# DevHub · Sàng lọc 11 dự án

**Bản 0.3 · 12/12/2026 · Chưa cài hoặc chạy thử ứng viên nào**

**Quyết định** — Dùng môi trường hiện tại làm mốc. Khi được phép thử, ưu tiên đánh giá Orchestrator.inc cho việc đổi agent và quản lý nhiều repo, sau đó mới cân nhắc Agent of Empires nếu phần Git vẫn tốn công. Weft sát ý tưởng về tính năng nhưng chỉ có 6 sao khi đối chiếu. Rút khuyến nghị chọn Weft làm nền cho DevHub.

[Phiếu DH-001 và quy tắc chọn skill](DevHub-AI-DLC.md) · [Cách đánh giá](DevHub-20-tinh-huong.md) · [Thiết kế sản phẩm](DevHub-nghien-cuu.md)

## 1. Cách đọc kết quả

Số sao dưới đây lấy từ trang GitHub chính chủ tại thời điểm đối chiếu, làm tròn theo giao diện. Đó là mức quan tâm tới cả repo. Mỗi skill cần bằng chứng riêng về chất lượng và phiên bản. Quy tắc của Duy áp dụng cho skill. Với ứng dụng quản lý agent, bản rà soát này cũng ưu tiên dự án được dùng rộng rãi khi hai lựa chọn có chức năng gần nhau.

**Danh sách skill bên thứ ba đủ bằng chứng để bật trong DevHub hiện đang trống.** Các ứng dụng bên dưới chỉ là ứng viên để đánh giá. Chưa có quyết định dùng, cài, tự nạp plugin hay cho phép truy cập mã công ty.

## 2. Hai ứng dụng đáng kiểm tra trước

| Công cụ | Điều tài liệu xác nhận | Điểm cần thử trên dữ liệu giả |
|---|---|---|
| [Orchestrator.inc](https://github.com/OrchestratorInc/agent-orchestrator) · 15.800 sao | [Quản lý nhiều dự án](https://docs.orchestrator.inc/guides/multi-project/) cho phép đăng ký repo riêng hoặc nhóm các repo con trực tiếp dưới một thư mục cha. [Đổi agent](https://docs.orchestrator.inc/guides/per-role-agents/) trong phiên local giữ cùng worktree. Terminal UI và CLI yêu cầu phiên rảnh. Phiên cloud chưa hỗ trợ đổi theo cách này. | Repo ở các thư mục khác nhau có được chọn đúng từ một câu tiếng Việt? Khi đóng ứng dụng cũ, agent mới chỉ có phiếu và file có tiếp tục được không? Đo riêng trường hợp giữ nguyên lịch sử. |
| [Agent of Empires](https://github.com/agent-of-empires/agent-of-empires) · 5.500 sao | [Workspace nhiều repo](https://www.agent-of-empires.com/guides/multi-repo-workspaces/) cho phép một phiên làm việc trên nhiều worktree và chỉ định nhánh gốc riêng từng repo. | Thử hai nhánh gốc khác nhau và một thư mục đã đổi nhánh. Kiểm tra quyền thực sự ở hệ điều hành. Việc có worktree riêng chưa chứng minh đã cô lập dữ liệu. |

**Giới hạn chung.** Chưa có bằng chứng ở máy của Duy rằng một trong hai công cụ tự tách câu tiếng Việt thành đúng nhóm dữ liệu, tự giới hạn quyền và bàn giao được sang công cụ khác khi mất lịch sử. Không di chuyển repo thật để phù hợp cấu trúc thư mục mà một sản phẩm ưu tiên.

## 3. Bốn nguồn tham khảo về quy trình

| Dự án | Ý tưởng giữ lại | Giới hạn |
|---|---|---|
| [Superpowers](https://github.com/obra/superpowers) · 336.500 sao | Tìm nguyên nhân, kiểm tra theo từng thay đổi, xem lại kết quả tổng thể. | Chỉ tham khảo phương pháp. Trạng thái từng skill ở mục 4. |
| [Beads](https://github.com/gastownhall/beads) · 29.600 sao | [Một bên nhận việc khi có tranh chấp](https://github.com/gastownhall/beads/blob/main/claim.go). Chỉ đưa việc hết phụ thuộc vào hàng chờ. | Nhận phiếu thành công không đồng nghĩa tiến trình cũ đã dừng ghi file. |
| [OpenAI Symphony](https://github.com/openai/symphony) · 28.400 sao | [Đối chiếu phiên đang chạy trước khi giao mới](https://github.com/openai/symphony/blob/main/SPEC.md), giới hạn số lần chạy và xử lý phiên bị kẹt. | Dự án tự mô tả là bản thử nghiệm kỹ thuật. Chưa chọn làm nền vận hành. |
| [Gas Town](https://github.com/gastownhall/gastown) · 19.100 sao | [Theo dõi nhóm việc xuyên repo](https://github.com/gastownhall/gastown/blob/main/docs/overview.md) ngay cả khi người thực hiện đổi. | Bản đầu chỉ cần một đầu mối và một bên ghi tại một thời điểm. |

## 4. Kiểm tra riêng Superpowers

[GitHub](https://github.com/obra/superpowers) cho thấy quy mô cộng đồng. [Danh mục trên skills.sh](https://www.skills.sh/obra/superpowers) hiển thị lượt cài. Cả hai chưa cho biết người dùng độc lập đánh giá từng skill ở phiên bản dự kiến thế nào. Không suy ra điểm hài lòng từ sao repo, lượt cài hoặc kết quả quét tự động.

| Skill từng được nhắc đến | Bằng chứng và quyết định | Cách làm ngay trong thiết kế |
|---|---|---|
| [brainstorming](https://www.skills.sh/obra/superpowers/brainstorming) | [Phản hồi #2530](https://github.com/obra/superpowers/issues/2530) mô tả cả lợi ích lẫn việc hỏi thừa ở v7. [Ghi chú phát hành](https://github.com/obra/superpowers/releases) cho thấy nhóm đã điều chỉnh. Một phản hồi chưa đại diện cho cộng đồng. Chưa bật. | Đọc yêu cầu và tài liệu trước. Chỉ hỏi khi câu trả lời làm thay đổi phạm vi hoặc kết quả. |
| [systematic-debugging](https://www.skills.sh/obra/superpowers/systematic-debugging) và [verification-before-completion](https://www.skills.sh/obra/superpowers/verification-before-completion) | Có tín hiệu sử dụng rộng rãi. Chưa có đủ phản hồi độc lập cho từng phiên bản dự kiến. Chưa bật. | Ghi tình huống tái hiện, kiểm tra nguyên nhân, giữ bằng chứng kiểm tra đúng bản code. |
| [writing-plans](https://github.com/obra/superpowers/tree/main/skills/writing-plans) và [subagent-driven-development](https://github.com/obra/superpowers/tree/main/skills/subagent-driven-development) | Chưa đủ bằng chứng để đưa vào danh sách dùng. Việc tự giao thêm agent còn cần kiểm tra giới hạn quyền. | Một phiếu ngắn cho mỗi kết quả. Làm tuần tự trong bản thử đầu tiên. |

Mỗi lần xem xét chỉ đánh giá đúng skill cần cho một tình huống cụ thể. Không cài cả bộ để dùng một skill. Nếu nền tảng chỉ cho phép cài theo gói, cần kiểm tra mọi thành phần có thể tự kích hoạt. Mục 4.3 của [AI-DLC](DevHub-AI-DLC.md) quy định cách ghi và xử lý khi thiếu bằng chứng.

## 5. Năm dự án chỉ giữ làm tài liệu tham khảo

| Dự án | Sao khi đối chiếu | Bài học thiết kế, không dùng mã hay skill |
|---|---:|---|
| [Orbit](https://github.com/orbcli/orbit) | 15 | Xem tên, vai trò và điểm vào trước khi đọc source. |
| [Weft](https://github.com/SoloJiang/weft) | 6 | Tách mục tiêu khỏi từng lần agent chạy. [Mã xử lý worktree](https://github.com/SoloJiang/weft/blob/main/crates/weft-worktree/src/lib.rs) gợi ý kiểm tra thêm trường hợp thư mục cũ tồn tại nhưng nhánh đã đổi. Tự tiếp tục sau giới hạn quota nằm trong [lộ trình](https://github.com/SoloJiang/weft#roadmap). |
| [HarnessXP](https://github.com/mebusw/HarnessXP) | 4 | Một nguồn mô tả API chính thức để hai repo tham chiếu cùng phiên bản. |
| [Cross-Agent Handoff](https://github.com/kristianrolando/cross-agent-handoff) | 1 | Trong [thử nghiệm GAME-2 do tác giả công bố](https://github.com/kristianrolando/cross-agent-handoff/blob/main/docs/evidence/live-trial-2026-11-08.md), agent sau phát hiện file mới chưa ghi vào phiếu. Ca thử dùng dự án tạm trên một máy, chưa chứng minh phục hồi khi hết quota thật. |
| [AgentCarry](https://github.com/Jettlin927/agentcarry) | 0 | Nêu rõ phần không thể chuyển khi đổi công cụ. [Ma trận tương thích](https://github.com/Jettlin927/agentcarry/blob/main/docs/compatibility.md) đánh dấu hướng Codex sang Claude Code ở mức thử nghiệm. |

## 6. Điều gì đủ để ra quyết định?

Thử theo [bộ chấm](DevHub-20-tinh-huong.md), bắt đầu bằng một câu gồm cả đơn hàng và game. Cùng đầu vào, cùng mốc code, cùng quyền và cùng mô hình khi có thể. Nếu chỉ thiếu danh mục biệt danh hoặc phiếu bàn giao, ưu tiên bổ sung hai tài liệu đó. Chỉ cân nhắc giao diện riêng khi có chi phí thao tác lặp lại đã đo được.

Hai nghiên cứu bổ sung giải thích vì sao cần kiểm tra hành vi thực. [Stop Means Stop](https://arxiv.org/abs/2607.14166) ghi nhận có tác vụ vẫn gây tác động sau khi hủy trên một số framework được khảo sát. [Compose](https://arxiv.org/abs/2612.06202) nghiên cứu cách nhóm thay đổi tương tự khi di chuyển mã hàng loạt. DevHub ưu tiên kiểm tra dừng trước, hoãn tự động hóa nâng cấp diện rộng. Hai bài trên arXiv không đo hiệu năng của DevHub.

Nguồn là tài liệu công khai và báo cáo của các dự án. Chưa có đo lường về tốc độ, chi phí, độ chính xác tiếng Việt hay khả năng cách ly dữ liệu trên máy của Duy.
