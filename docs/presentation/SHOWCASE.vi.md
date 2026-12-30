<p align="center"><img src="images/banner-vi.png" alt="HiTechCloud cho ChatGPT"></p>

# Showcase: HiTechCloud cho ChatGPT

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Hỏi ChatGPT về dịch vụ, tên miền, hoá đơn và ticket HiTechCloud của chính bạn.

Tải về: [PowerPoint](hitechcloud-chatgpt-vi.pptx) · [PDF](hitechcloud-chatgpt-vi.pdf)

## Hỏi việc tài khoản ngay trong khung chat

| Trước đây | Với dự án này |
| --- | --- |
| Mở trang quản trị rồi tự đếm dịch vụ sắp đến hạn | Hỏi @HiTechCloud và nhận danh sách ngay trong chat |
| Chép bản ghi DNS vào chat để nhờ xem | ChatGPT tự đọc vùng DNS trong phạm vi quyền bạn cấp |
| Lo trợ lý tự đặt mua hoặc xoá nhầm | Thao tác đó bị từ chối nếu chưa có confirm: true sau khi bạn đồng ý |

## Bạn có được gì

<img src="images/features-vi.png" alt="Hướng dẫn kết nối; Quyền do bạn chọn; Gói cho thư mục plugin; Kiểm tra gói">

## Từ lúc kết nối đến câu trả lời đầu tiên

<img src="images/flow-vi.png" alt="Thêm máy chủ → Đăng nhập → Chọn quyền → Đặt câu hỏi">

## Trong repo có gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| plugin/plugin.json | Manifest có thông tin niêm yết, ghi chú phát hành và kịch bản duyệt |
| plugin/mcp.json | Máy chủ từ xa và thiết lập OAuth |
| plugin/skills/ | 52 skill chép nguyên văn từ hitechcloud-skills |
| scripts/ | Kiểm gói, đóng ZIP, đồng bộ skill và quét nội dung công khai |
| docs/submission.md | Danh sách việc cần làm khi nộp vào thư mục |

## Kết nối trong vài phút

1. Kiểm tra gói ChatGPT có cho thêm MCP tuỳ chỉnh
2. Thêm https://mcp.hitechcloud.vn/mcp với OAuth
3. Cấp quyền đọc trước
4. Hỏi dịch vụ nào đến hạn trong tháng

```bash
# ChatGPT > Plugins > + > Add custom MCP server
#   URL:             https://mcp.hitechcloud.vn/mcp
#   Authentication:  OAuth

# build the directory package from a clone
python -m pip install jsonschema
python -I scripts/check_package.py
python -I scripts/build_zip.py
```

## Điều cần biết

- **Tuỳ chính sách workspace.** Với Business, Enterprise và Edu, quản trị viên có thể phải cho phép trước
- **Chưa có trên thư mục plugin.** Việc nộp là bước thủ công của tài khoản nhà phát hành HiTechCloud
- **Thanh toán ở HiTechCloud.** ChatGPT có thể chuẩn bị thao tác, còn hoá đơn trả trên trang của HiTechCloud

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hitechcloud-chatgpt-vi.pdf)
