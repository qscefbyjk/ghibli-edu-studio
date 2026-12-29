# 01 — Quy Trình Sản Xuất Tối Ưu Nhất (100% Phim Động — 0 Ảnh Tĩnh)

Quy trình này giúp **1 người (+ freelancer lồng tiếng thật VN)** sản xuất đều đặn **2 tập phim hoạt hình ĐỘNG 100% (~2.5–3 phút/tập, 0 ảnh tĩnh ở bản xuất cuối)** + **6–8 video dọc (Shorts/TikTok/Reels)** mỗi tháng — giữ đồng nhất nhân vật bằng **Kling Elements** và gói gọn trong **`$97.55/tháng`**.

```mermaid
flowchart LR
    A["0. Khóa Nhân vật (1 lần)"] --> B["1. Chọn Chủ đề (≥20/25)"]
    B --> C["2. Kịch bản VI + EN"]
    C --> D["3. Thu âm Giọng thật (VN)"]
    D --> E["4. Keyframe Màu nước (Ref)"]
    E --> F["5. Animatic Nháp (Cổng Credit)"]
    F --> G{"Đạt nhịp?"}
    G -- "Chưa" --> C
    G -- "Đạt" --> H["6. Chuyển 100% sang Video AI"]
    H --> I["7. Auto-Edit FFmpeg (80/20)"]
    I --> J["8. Đăng Song ngữ & Phễu $1K"]
```

## Điểm Khác Biệt: Duyệt bằng Ảnh Tĩnh, Xuất Bản bằng 100% Video Động
- Ảnh tĩnh **CHỈ** xuất hiện ở **Bước 5 (Animatic nháp)** để bạn chắc chắn nhịp thở, câu hook và cảm xúc đã chạm tim *trước khi* bấm tốn credit.
- Sang **Bước 6**, **100% các shot (18/18)** đều được chuyển thành video chuyển động (*Image-to-Video*) từ chính các keyframe đã duyệt → **bản xuất cuối 0 ảnh tĩnh**, đồng thời giảm tới 40–50% tỷ lệ render lỗi!

---

## Chi Tiết Các Bước Thực Thi

### Bước 0: Khóa Hệ Thống Nhân Vật Đồng Nhất *(Chỉ làm 1 lần đầu!)*
- Dùng bộ ảnh *Character Turnaround Sheet* trong `assets/characters/` (**Linh**, **Mẹ Hạnh**, và mở rộng thêm **Minh**, **Ông Bảy**).
- Upload từng ảnh vào **Kling Elements** (và dùng làm *Image Reference* trên Google Flow / Kling Image 4.0) để cố định gương mặt, tóc, màu áo và phụ kiện từ tập 1 tới tập 100.

### Bước 1: Chọn & Chấm điểm Chủ đề (~30 phút)
- Dùng skill `ghibli-topic-researcher` lấy chủ đề từ [content/topic-bank.md](../content/topic-bank.md), chỉ duyệt chủ đề **≥ 20/25 điểm**.
- Tạo Issue mới trên GitHub bằng mẫu `.github/ISSUE_TEMPLATE/episode-pitch.md`.

### Bước 2: Viết Kịch bản Song ngữ VI + EN (~2 giờ)
- Dùng skill `ghibli-scriptwriter` viết kịch bản 5 nhịp (*Cold Hook → Đời thường/Mâu thuẫn → Điểm vỡ/Biểu tượng → Chuyển hóa nhẹ → Dư âm & câu hỏi mở*).
- Chốt độ dài mục tiêu (~380–450 từ ≈ **2:45–3:00**) + bản chuyển thể tiếng Anh (transcreation).

### Bước 3: Thu âm Diễn viên Lồng tiếng Thật (~1–2 ngày chờ file)
- Dùng skill `ghibli-voice-casting` xuất `03-voice-actor-sheet.md`.
- Nhận file **`WAV 48kHz / 24-bit`**, lưu lên Google Drive 5 TB (`/Studio/EPxx/02-audio/`).

### Bước 4: Tạo Keyframe Màu nước Đồng nhất (~2 giờ)
- Dùng skill `ghibli-storyboard-prompter` + agent `art-director` rà soát prompt.
- Tạo 16–20 keyframe chuẩn `16:9` bằng **Kling Image 4.0** có gắn **`[Element: Linh]`, `[Element: Hanh]`** — đảm bảo không đổi mặt, đổi áo và giữ `Style Tail` trong World Bible.

### Bước 5: Dựng Animatic Nháp — Cổng Kiểm Soát Credit! (~20 phút)
- Chạy [scripts/build_animatic.py](../scripts/build_animatic.py) để ghép tạm keyframe + giọng thật WAV.
- Duyệt kỹ: 12 giây đầu có cuốn không? Thời lượng từng shot có khớp tiếng thở của diễn viên không? **Sửa tại đây = tốn `$0`!**

### Bước 6: Sinh 100% Video Động (*2-Tier Full-Motion*, ~3–4 giờ)
Toàn bộ các shot đều là **video chuyển động mượt**, chia 2 tầng để **dùng model mạnh nhất đúng chỗ mà không vỡ trần `$100/tháng`**:

| Tầng Shot | Tỷ lệ | Model & Gói | Loại cảnh phù hợp | Chi phí credit |
|---|---:|---|---|---|
| **`[AMBIENT MOTION]`** | **~60%** (10–11 shot / tập) | **Google Flow — `Veo 3.1 Lite` (720p, 4–8s)** trong gói Google AI Pro (`$19.99`) | Bối cảnh động, mưa rơi, hoa giấy lay gió, khói canh nóng, đồng hồ quay, ánh đèn rung nhẹ, bàn tay/góc máy lướt chậm | **10 credits / clip 8s** (rất tiết kiệm!) |
| **`[HERO MOTION]`** | **~40%** (7–8 shot / tập) | **Kling 4.0 + Elements (720p → upscale 1080p)** trong gói Kling Pro (`$32.56`) | Cận mặt nhân vật, ánh mắt đổi cảm xúc, tương tác mẹ–con, cử chỉ diễn xuất đinh cần độ đồng nhất cao nhất! | ~115–180 credits / clip 5–8s |

*(Mẹo: Ưu tiên render **720p** rồi upscale nét bằng `lanczos` + unsharp nhẹ trong `scripts/assemble_episode.py` để tiết kiệm ~30% credit so với render 1080p gốc trên app!)*

### Bước 7: Hậu Kỳ Lai 80/20 Bằng FFmpeg (`assemble_episode.py`) + Tinh Chỉnh (~30–60 phút)
- Tạo 2–3 bản nhạc nền **instrumental** có bản quyền thương mại bằng **Suno Pro (`$10/tháng`)**.
- Chạy [scripts/assemble_episode.py](../scripts/assemble_episode.py) (FFmpeg — **$0 phí, không dùng AI làm méo hình**):
  1. Tự động scale/upscale **100% clip `.mp4` động** lên chuẩn `1920x1080` (`libx264 -crf 18`, giữ nguyên nét màu nước).
  2. Tự động **cắt/loop mềm** khớp chính xác thời lượng từng shot trong `edit_manifest_vi.csv`.
  3. **Auto-ducking** tự hạ nhạc nền Suno khi giọng diễn viên thật cất lên.
  4. Chuẩn hóa âm lượng **`-14 LUFS`** đúng chuẩn YouTube.
  5. Chèn phụ đề `.srt` và **xuất luôn bản dọc `9:16` Shorts**!
- *(Tùy chọn cho tập trụ cột)*: Kéo bản xuất vào **DaVinci Resolve Free** chỉnh thêm màu nghệ thuật, SFX đời thường (tiếng đũa, quạt quay, mưa mái ngói) và 0.2–0.3s khoảng lặng cảm xúc.

### Bước 8: Đóng Gói Song Ngữ & Đẩy Phễu `$1,000` (~1.5 giờ)
- Dùng skill `ghibli-release-monetization` tạo `04-publish-pack.md`, thiết kế Thumbnail trên **Canva**.
- Chạy [templates/qa-checklist.md](../templates/qa-checklist.md) trước khi bấm Publish (quét sạch từ khóa thương hiệu cấm, kiểm tra nhãn AI, quyền nhạc Suno, quyền giọng thật).
- **Chiến lược mở Mid-Roll Ads (`8+ phút`):** Cứ mỗi **3 tập động ngắn (3 × 2:50 ≈ 8:30 phút)** có thể ghép thành **1 tập tuyển tập dài 8:30 phút** không tốn thêm 1 credit video nào!
