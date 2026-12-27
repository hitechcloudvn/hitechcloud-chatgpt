# Nộp HiTechCloud vào thư mục plugin của OpenAI

Tham khảo: https://developers.openai.com/plugins/deploy/submission và
https://developers.openai.com/plugins/plugin-guidelines. Việc này do tài khoản nhà phát hành HiTechCloud làm;
không có bước nào tự động.

| Bước | Việc chủ tài khoản làm | Gói này hỗ trợ gì |
|---|---|---|
| 1. Danh tính | Chủ tổ chức (hoặc thành viên có quyền **Apps Management Write**) hoàn tất **xác minh doanh nghiệp** HiTechCloud trong cài đặt tổ chức platform.openai.com | `developerName` trong `plugin.json` phải khớp danh tính đã xác minh |
| 2. Tải lên | platform.openai.com/plugins → **Upload new or existing plugin** → chọn danh tính → tải `hitechcloud-chatgpt-<phiên bản>.zip` từ GitHub Release | ZIP có `plugin.json` ở gốc, `mcp.json`, skill, biểu tượng |
| 3. Metadata & Skills | Chờ kiểm tra; nếu có lỗi bấm **Copy issues**, sửa gói trong repo này, phát hành, tải lại | `scripts/check_package.py` đã kiểm các giới hạn được công bố |
| 4. Kết nối MCP | **MCPs** → **Connect**: URL `https://mcp.hitechcloud.vn/mcp`, OAuth (CIMD). **Xác minh tên miền**: trả đúng chuỗi thử thách dạng văn bản thuần tại `https://mcp.hitechcloud.vn/.well-known/openai-apps-challenge` (hoặc trên `hitechcloud.vn`), rồi đăng nhập bằng tài khoản thử | `mcp.json` khai báo `authorizationUrl`, `tokenUrl`, `client.mode: cimd` |
| 5. Thông tin duyệt | Chỉ nhập **tài khoản cho người duyệt** trong dashboard: một khách hàng thử riêng có dịch vụ mẫu, tên miền thử có vùng DNS, hoá đơn mẫu chưa thanh toán và một ticket; phải đăng nhập được **không cần MFA, mã email/SMS hay magic link** | 5 kịch bản đúng, 3 kịch bản từ chối và ghi chú phát hành được nạp từ `plugin.json` |
| 6. Video demo | Quay 8 kịch bản bằng tài khoản thử và thêm URL (dashboard hoặc `review.demo_recording_url` trong `plugin.json`) | |
| 7. Nộp | **Submit for review**, đồng ý các cam kết; phản hồi gửi qua email | |
| 8. Phát hành | Sau khi được duyệt, chọn thời điểm phát hành; plugin hiện trong ChatGPT và Codex | |

Lưu ý:

1. Các URL niêm yết (`websiteURL`, `supportURL`, `privacyPolicyURL`, `termsOfServiceURL`) phải truy cập được từ
   bộ kiểm tra của OpenAI. hitechcloud.vn nằm sau WAF có thể trả 403 cho client không phải trình duyệt; nếu
   bước kiểm metadata báo không truy cập được thì cho phép bộ tải của OpenAI.
2. ChatGPT chuyển hướng về `https://chatgpt.com/connector_platform_oauth_redirect` (địa chỉ cố định vì máy chủ
   trả `iss` theo RFC 9207) và dùng `https://chatgpt.com/oauth/client.json` làm client ID CIMD. Máy chủ cấp quyền
   HiTechCloud nhận redirect https của client CIMD nên không cần sửa danh sách cho phép.
3. Thay đổi công cụ trên máy chủ được quét lại tự động sau khi phát hành; đổi skill hoặc metadata cần ZIP mới
   và duyệt lại.
4. Không để thông tin đăng nhập trong `review`: ZIP bị từ chối nếu có `test_credentials` hoặc
   `reviewer_instructions`.
