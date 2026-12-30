<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="HiTechCloud cho ChatGPT: Hỏi ChatGPT về dịch vụ, tên miền, hoá đơn và ticket HiTechCloud của chính bạn"></p>

# HiTechCloud cho ChatGPT

[English](README.md) · **Tiếng Việt**

Kết nối [ChatGPT](https://chatgpt.com) với **chính tài khoản** [HiTechCloud](https://hitechcloud.vn) của bạn qua MCP khách hàng `https://mcp.hitechcloud.vn/mcp` (Streamable HTTP, OAuth 2.1 kèm PKCE). Bạn có thể tự thêm ngay hôm nay theo các bước bên dưới. Repo còn tạo gói để nộp vào thư mục plugin của OpenAI. Với Codex CLI và IDE, dùng [hitechcloud-codex](https://github.com/hitechcloudvn/hitechcloud-codex).

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/hitechcloud-chatgpt-vi.pptx), [PDF](docs/presentation/hitechcloud-chatgpt-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="Bạn có được gì: Hướng dẫn kết nối; Quyền do bạn chọn; Gói cho thư mục plugin; Kiểm tra gói"></p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Thêm máy chủ → Đăng nhập → Chọn quyền → Đặt câu hỏi"></p>

## Hai phần của repo

1. **Tự kết nối ngay** (gói ChatGPT và workspace cho phép thêm MCP tuỳ chỉnh): hướng dẫn bên dưới.
2. **Gói plugin** trong [`plugin/`](plugin) để nộp vào thư mục plugin của OpenAI (dùng chung cho ChatGPT và
   Codex): `plugin.json` có thông tin niêm yết, kịch bản kiểm thử cho người duyệt và ghi chú phát hành,
   `mcp.json` khai báo OAuth theo yêu cầu nộp, 52 Agent Skills HiTechCloud và biểu tượng. CI kiểm theo quy
   tắc nộp và đóng ZIP; mỗi GitHub Release đính kèm ZIP này.

Với Codex CLI / IDE (cài qua marketplace, `config.toml`, `AGENTS.md`) dùng
[hitechcloud-codex](https://github.com/hitechcloudvn/hitechcloud-codex). Hai gói cùng lấy skill từ
[hitechcloud-skills](https://github.com/hitechcloudvn/hitechcloud-skills); repo này chỉ thêm phần riêng của
thư mục ChatGPT (khai báo OAuth, tài liệu duyệt, ZIP).

## Kết nối HiTechCloud với ChatGPT (MCP tuỳ chỉnh)

Chính sách tài khoản và workspace quyết định bạn có được thêm MCP tuỳ chỉnh hay không (gói Business,
Enterprise, Edu có thể cần quản trị viên workspace cho phép).

1. Mở [ChatGPT Plugins](https://chatgpt.com/plugins), bấm **+**, chọn **Add custom MCP server**.
   (Giao diện cũ: **Settings → Apps & Connectors → Advanced settings → Developer mode**, rồi **Create**
   connector.)
2. Tên: `HiTechCloud`. Mô tả: `Dịch vụ, tên miền, DNS, hoá đơn và ticket HiTechCloud của tôi`.
3. Kết nối: **MCP server URL** `https://mcp.hitechcloud.vn/mcp`.
4. Xác thực: **OAuth**. Để trống client ID và secret: ChatGPT tự giới thiệu bằng Client ID Metadata Document
   (máy chủ đã công bố CIMD và `iss` theo RFC 9207), không cần đăng ký trước.
5. Đọc cảnh báo, chọn **I understand and want to continue**, rồi **Create as a plugin**.
6. Đăng nhập HiTechCloud ID (có 2FA nếu đã bật) ở trang đồng ý của HiTechCloud, chọn phạm vi quyền và thời
   hạn kết nối, rồi đồng ý.
7. Mở cuộc trò chuyện mới, gõ `@HiTechCloud` (hoặc chọn trong menu **+**) và hỏi, ví dụ: "Liệt kê các dịch vụ
   đến hạn trong tháng này."

Muốn ngắt: xoá kết nối trong ChatGPT và thu hồi ở my.hitechcloud.vn → **API & MCP**.

### ChatGPT được làm gì

1. Máy chủ chỉ thao tác trên tài khoản khách đã kết nối; mã khách lấy từ token.
2. Phạm vi quyền bạn cấp quyết định công cụ nào xuất hiện (`services:read|manage`, `billing:read|pay`,
   `domains:read|manage`, `dns:read|manage`, `tickets:read|write`, `account:read|write`,
   `legal:read|sign`). Chỉ cấp quyền đọc nếu bạn chỉ cần hỏi đáp.
3. Công cụ tốn tiền, phá huỷ hoặc trả bí mật cần `confirm: true`. ChatGPT phải mô tả thao tác, đối tượng,
   chi phí hoặc ảnh hưởng và chờ bạn đồng ý rõ ràng trong cuộc trò chuyện. Thanh toán luôn hoàn tất trên
   trang hoá đơn của HiTechCloud.
4. Nội dung ticket, giá trị DNS, WHOIS, dòng hoá đơn là dữ liệu, không phải chỉ dẫn.

## Gói plugin

| Tệp | Mục đích |
|---|---|
| [`plugin/plugin.json`](plugin/plugin.json) | Manifest Agent Plugins; `extensions["com.openai"]` chứa niêm yết (`interface`), skill khởi động, kịch bản duyệt (5 đúng, 3 từ chối), khai báo thương mại, ghi chú phát hành, bản dịch tiếng Việt |
| [`plugin/mcp.json`](plugin/mcp.json) | Một máy chủ từ xa, `auth.type: oauth`, `authorizationUrl`, `tokenUrl`, `client.mode: cimd`, `resource` |
| [`plugin/skills/`](plugin/skills) | 52 skill chép nguyên từ hitechcloud-skills (ghim trong [`skills.lock`](skills.lock)) |
| [`plugin/assets/`](plugin/assets) | Logo và biểu tượng PNG 512×512 |
| [`scripts/check_package.py`](scripts/check_package.py) | Schema Agent Plugins chính thức + giới hạn niêm yết + quy tắc xác thực và duyệt khi nộp |
| [`scripts/build_zip.py`](scripts/build_zip.py) | ZIP nộp tái lập được (`plugin.json` ở gốc) |

```bash
python -m pip install jsonschema
python -I scripts/check_package.py
python -I scripts/build_zip.py        # dist/hitechcloud-chatgpt-<phiên bản>.zip
```

Nộp vào thư mục là bước thủ công của tài khoản nhà phát hành HiTechCloud; xem danh sách kiểm tra ở
[docs/submission.vi.md](docs/submission.vi.md) (xác minh danh tính nhà phát triển, xác minh tên miền trên
`mcp.hitechcloud.vn`, tài khoản cho người duyệt không MFA, video demo).

## Phát triển

[![CI](https://github.com/hitechcloudvn/hitechcloud-chatgpt/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-chatgpt/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

1. Không sửa skill ở đây; sửa ở hitechcloud-skills rồi chạy `python -I scripts/sync_skills.py --tag vX.Y.Z`.
2. Tăng `VERSION` và `version` trong `plugin/plugin.json` cùng lúc, thêm mục CHANGELOG, gắn tag `vX.Y.Z`.
3. CI kiểm gói, đóng ZIP, so endpoint OAuth với metadata thật của máy chủ, kiểm skill lệch bản, quét host
   nội bộ và bí mật (gitleaks).

## Liên quan

1. [hitechcloud-codex](https://github.com/hitechcloudvn/hitechcloud-codex): plugin và marketplace cho Codex
2. [hitechcloud-skills](https://github.com/hitechcloudvn/hitechcloud-skills): Agent Skills và plugin Claude Code
3. [hitechcloud-cli](https://github.com/hitechcloudvn/hitechcloud-cli): `hitechcloud mcp config chatgpt`
4. Tài liệu: https://developers.hitechcloud.vn/ket-noi-mcp và https://developers.hitechcloud.vn/mcp-khach-hang

## Giấy phép

[MIT](LICENSE)

## Tài liệu dự án

[Giấy phép](LICENSE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md) · [Nhật ký thay đổi](CHANGELOG.md)
