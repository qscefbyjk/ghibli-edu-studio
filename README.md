# Xưởng Hoạt Hình Giáo Dục Màu Nước Phương Đông (VN & Asia)

Hệ thống sản xuất phim hoạt hình giáo dục **động 100% (0 ảnh tĩnh ở bản xuất cuối)** với phong cách màu nước ấm áp, nhân vật đồng nhất, gần gũi đời sống Việt Nam và châu Á — tối ưu cho **ngân sách `$97.55/tháng` (dưới trần `$100/tháng`, có quỹ thuê diễn viên lồng tiếng thật)** và lộ trình đạt **cột mốc `$1,000` đầu tiên**.

> **Lưu ý thương hiệu:** Dự án lấy cảm hứng từ cảm mỹ hoạt hình vẽ tay ấm áp, nhưng **100% nhân vật, bối cảnh, cốt truyện và âm nhạc là nguyên bản**. Không sử dụng tên thương hiệu/nhân vật bên thứ 3 trong nội dung công khai.

## Cấu trúc Thư mục
```text
ghibli-edu-studio/
├── README.md
├── .gitignore
├── .github/
│   ├── ISSUE_TEMPLATE/episode-pitch.md
│   └── workflows/repo-check.yml         # CI kiểm tra CSV & quét từ khóa bản quyền cấm
├── assets/
│   └── characters/                      # Character Turnaround Sheets (khóa Kling Elements!)
├── docs/
│   ├── 01-workflow-blueprint.md         # Quy trình tối ưu 8 bước (100% Phim Động, 0 ảnh tĩnh)
│   ├── 02-budget-and-1k-roadmap.md      # Ngân sách $97.55/tháng (Full-Motion) & lộ trình $1,000
│   ├── 03-plugins-and-accounts.md       # Hướng dẫn kết nối GitHub, Kling, Gemini, Drive, Sheets...
│   └── 04-copyright-and-monetization-safety.md
├── bible/
│   ├── world-and-style-bible.md         # Bảng màu, ánh sáng, chất liệu vẽ & quy tắc văn hóa
│   └── character-sheets.md              # 4 nhân vật gốc (Visual Anchor + Elements)
├── content/
│   └── topic-bank.md                    # 30 chủ đề giáo dục Việt Nam / châu Á đã chấm điểm
├── templates/
│   ├── episode-brief-template.md
│   ├── voice-actor-brief-template.md
│   └── qa-checklist.md
├── tracking/
│   ├── budget-tracker.csv               # Ngân sách $97.55/tháng (nhập thẳng Google Sheets)
│   ├── revenue-1k-tracker.csv           # Theo dõi 4 luồng doanh thu tới $1,000
│   └── episode-pipeline.csv             # Theo dõi tiến độ từng tập
├── episodes/
│   └── ep01-mam-com-khong-noi-thanh-loi/ # Tập pilot ĐẦY ĐỦ (18/18 shot động!)
└── scripts/
    ├── create_episode.py                # Tạo nhanh thư mục tập mới từ template
    ├── budget_calc.py                   # Tính nhanh chi phí tháng & tiến độ $1,000
    ├── build_animatic.py                # Bước nháp: dựng animatic duyệt nhịp trước khi tốn credit!
    └── assemble_episode.py              # Auto-edit bản cuối: ghép 100% video động, auto-ducking, -14 LUFS, VI/EN & 9:16 Shorts!
```

## Bắt đầu nhanh (Quickstart)
1. Cài các plugin trong Antigravity: **GitHub**, **Kling AI**, **Gemini API** (tùy chọn thêm: Google Drive, Google Sheets, Canva, Notion, Zapier).
2. Upload ảnh nhân vật trong `assets/characters/` vào **Kling Elements** để khóa đồng nhất gương mặt xuyên suốt series.
3. Mở [docs/01-workflow-blueprint.md](docs/01-workflow-blueprint.md) và [docs/02-budget-and-1k-roadmap.md](docs/02-budget-and-1k-roadmap.md) để áp dụng gói **Full-Motion 100% (`$97.55/tháng`)**.
4. Xem trọn bộ tập pilot đầu tiên tại [episodes/ep01-mam-com-khong-noi-thanh-loi/](episodes/ep01-mam-com-khong-noi-thanh-loi/) — đủ kịch bản song ngữ, **storyboard 18/18 shot động**, `edit_manifest_vi.csv`, sheet lồng tiếng thật và publish pack!
5. Khi đã có các clip video + voice + nhạc Suno + phụ đề `.srt`, lắp ráp tự động bản cuối bằng:
   ```powershell
   python scripts/assemble_episode.py --manifest episodes/ep01-mam-com-khong-noi-thanh-loi/edit_manifest_vi.csv --voice ep01_voice_vi.wav --bgm ep01_suno_bgm.wav --srt ep01_vi.srt --output renders/ep01_vi_16x9.mp4 --export-shorts
   ```
6. Khi đã kết nối GitHub:
   ```powershell
   git init
   git branch -M main
   git add .
   git commit -m "feat: initialize full-motion watercolor edu animation studio"
   gh repo create ghibli-edu-studio --private --source=. --push
   ```
