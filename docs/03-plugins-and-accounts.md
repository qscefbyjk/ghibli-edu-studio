# 03 — Kết Nối Plugins, Tài Khoản & Công Cụ (Cả GitHub)

Danh sách đầy đủ những gì bạn cần cài đặt/kết nối — tách rõ **Bắt buộc ngay từ Tuần 1** và **Mở rộng khi cần tự động hóa**.

---

## 1. Plugins Trong Antigravity (Cài từ Marketplace Card)

### Bắt buộc / Nền tảng (Core)
| Plugin | Dùng để làm gì? | Cần tài khoản trả phí? |
|---|---|---|
| **GitHub** (`antigravity-plugins-official/plugin/github`) | Tự cài `gh` CLI, quản lý repo kịch bản/prompt, Issues/Projects theo từng tập, chạy CI kiểm tra từ khóa bản quyền | **Miễn phí** (GitHub Free) |
| **Kling AI** (`antigravity-plugins-partners/plugin/kling-ai`) | Gọi trực tiếp Kling Image 4.0, Kling 4.0/Flash video, tái sử dụng **Elements** để khóa nhân vật ngay từ Antigravity | Dùng gói **Standard $8.80** hoặc **Pro $32.56** |
| **Gemini API** (`antigravity-plugins-official/plugin/gemini-api`) | Tự động hóa sinh kịch bản, chuyển ngữ song ngữ, tạo ảnh/video/speech/music qua CLI/Interactions API | Dùng `$10/tháng` API credit kèm **Google AI Pro** hoặc API key trả theo lượt |

### Khuyến nghị thêm (Tối ưu vận hành & quản lý tiền)
| Plugin | Dùng để làm gì? | Ghi chú |
|---|---|---|
| **Google Drive** (`antigravity-plugins-official/plugin/gdrive`) | Upload/download raw video `.mp4`, voice `.wav`, chia sẻ link trực tiếp cho diễn viên lồng tiếng | Tận dụng **5 TB** kèm Google AI Pro |
| **Google Sheets** (`antigravity-plugins-official/plugin/gsheets`) | Đồng bộ `budget-tracker.csv`, `revenue-1k-tracker.csv`, `episode-pipeline.csv` theo thời gian thực | Miễn phí |
| **Canva** (`antigravity-plugins-partners/plugin/canva`) | Tạo Thumbnail YouTube/TikTok, ảnh bìa bộ thẻ PDF (sản phẩm số), Media Kit gửi nhãn hàng | Canva Free là đủ ở mốc $1K |
| **Notion** (`antigravity-plugins-partners/plugin/notion`) | Kho ý tưởng & lịch phát sóng trực quan (nếu bạn thích giao diện Kanban hơn GitHub Issues) | Notion Free là đủ |
| **Zapier** (`antigravity-plugins-partners/plugin/zapier`) | Tự động thông báo khi có tập mới / đăng chéo Facebook Pages, Instagram, Pinterest | Dùng ở giai đoạn mở rộng |
| **invideo** (`antigravity-plugins-partners/plugin/invideo`) | Dựng nhanh nháp/cutdown bằng timeline AI khi bận | Tùy chọn |

---

## 2. Tài Khoản Ngoài (Đăng ký Trực tiếp)

1. **Google AI Pro (`$19.99/tháng`)** — Truy cập Gemini, **Google Flow (Veo 3.1 Lite / Omni Flash)**, **5 TB Google Drive**, `$10/tháng` API credits.
2. **Suno Pro (`$10.00/tháng`)** — Tạo nhạc nền instrumental có **bản quyền thương mại** (đừng dùng bản Free cho kênh kiếm tiền!).
3. **Midjourney Basic (`$10.00/tháng`)** *(chỉ cần nếu chọn Phương án A)* — Tạo keyframe màu nước đẹp & đa dạng ánh sáng.
4. **ElevenLabs Starter (`$6.00/tháng`)** *(chỉ cần khi mở kênh tiếng Anh theo Phương án B)* — Lồng tiếng Anh test RPM cao trước khi thuê VA bản ngữ.
5. **Kênh Phát Hành (Miễn phí)**:
   - YouTube Channel (VN) + YouTube Channel (EN — hoặc dùng tính năng Multi-language audio khi đủ điều kiện)
   - TikTok + Facebook Reels/Fanpage + Instagram Reels
6. **Cổng Nhận Tiền & Bán Sản Phẩm Số (Miễn phí tạo tài khoản)**:
   - **Việt Nam**: VietQR / ngân hàng cá nhân, PayOS hoặc Gumroad/LadiPage/Shopify mini để bán bộ thẻ PDF 49k–99k.
   - **Quốc tế**: Payoneer / Wise (nhận YouTube AdSense, Gumroad, Buy Me a Coffee).
7. **Tìm Diễn Viên Lồng Tiếng Thật tại Việt Nam**:
   - Hội nhóm cộng đồng Voice Talent / Lồng tiếng Việt Nam (Facebook), Vlance, Fiverr, hoặc liên hệ sinh viên khoa Báo chí/Phát thanh/Sân khấu Điện ảnh.
   - Luôn yêu cầu **1 bản demo đọc 30 giây đúng tone ấm áp đời thường** trước khi chốt gói tháng!

---

## 3. Công Cụ Cài Trên Máy Windows (100% Miễn phí)

Hiện máy bạn chưa có sẵn `git`, `gh`, `node`, `ffmpeg` và Python thật (đang là alias Microsoft Store). Khi sẵn sàng cài đặt, chạy từng lệnh PowerShell dưới đây (hoặc cài bản tải trực tiếp từ trang chủ):

```powershell
# Git & GitHub CLI (nếu không cài qua plugin GitHub)
winget install --id Git.Git -e
winget install --id GitHub.cli -e

# Python 3.12 (để chạy các script trong thư mục scripts/)
winget install --id Python.Python.3.12 -e

# FFmpeg (để chạy build_animatic.py & xử lý âm thanh -14 LUFS)
winget install --id Gyan.FFmpeg -e

# DaVinci Resolve Free (tải trực tiếp từ blackmagicdesign.com)
```

---

## 4. Kết Nối & Đẩy Kho Lên GitHub

1. Bấm cài plugin **GitHub** từ thẻ Marketplace và đăng nhập tài khoản GitHub của bạn.
2. Trong thư mục dự án `C:\Users\USER\.gemini\antigravity\scratch\ghibli-edu-studio`:
   ```powershell
   git init
   git branch -M main
   git add .
   git commit -m "feat: initialize watercolor educational animation studio"
   gh repo create ghibli-edu-studio --private --source=. --push
   ```
3. Repo được khuyến nghị để chế độ **Private** để bảo vệ kho kịch bản, bộ prompt, và bảng tài chính doanh thu riêng tư của bạn!
