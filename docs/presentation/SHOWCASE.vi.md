<p align="center"><img src="images/banner-vi.png" alt="Workshop: AI agent (MCP) và MariaDB"></p>

# Showcase: Workshop: AI agent (MCP) và MariaDB

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Sáu bài lab thực hành có kiểm tra tự động, slide và hướng dẫn cho người dẫn, hai ngôn ngữ.

Tải về: [PowerPoint](vdb-mariadb-workshop-vi.pptx) · [PDF](vdb-mariadb-workshop-vi.pdf)

## Học bằng cách làm, có công cụ chấm

| Trước đây | Với dự án này |
| --- | --- |
| Xem slide xong là quên | Mỗi chủ đề kết thúc bằng một bài lab trên máy chủ MariaDB thật |
| Người dẫn phải đi kiểm tra từng máy | check.sh cho mỗi người biết còn thiếu gì |
| Không rõ bài tập có còn chạy được không | CI chạy mọi bài lab: chưa giải phải báo lỗi, giải xong phải đạt |

## Sáu bài lab

<img src="images/features-vi.png" alt="Lab 1: agent truy cập an toàn; Lab 2: thiết kế schema; Lab 3: truy vấn chậm; Lab 4: MariaDB Vector; Lab 5: chuẩn bị mở rộng; Lab 6: sao lưu và khôi phục">

## Hình ảnh thực tế

**Slide mở đầu, bản tiếng Việt**

<img src="../../docs/presentation/images/shot-slide-title-vi.png" alt="Slide mở đầu, bản tiếng Việt">

**Lab 1: MCP là gì và vì sao cần cẩn thận (bản tiếng Anh)**

<img src="../../docs/presentation/images/shot-slide-mcp-en.png" alt="Lab 1: MCP là gì và vì sao cần cẩn thận (bản tiếng Anh)">

**Lab 3: quy tắc chỉ mục ghép**

<img src="../../docs/presentation/images/shot-slide-index-vi.png" alt="Lab 3: quy tắc chỉ mục ghép">

**Lab 4: truy vấn láng giềng gần nhất (bản tiếng Anh)**

<img src="../../docs/presentation/images/shot-slide-vector-en.png" alt="Lab 4: truy vấn láng giềng gần nhất (bản tiếng Anh)">

## Một bài lab diễn ra thế nào

<img src="images/flow-vi.png" alt="Nạp dữ liệu → Thực hành → Kiểm tra → Đối chiếu">

## Trong kho mã có gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| labs/ | Sáu thư mục: README, dữ liệu, bộ kiểm tra và lời giải |
| slides/vi, slides/en | Slide Marp, xuất ra HTML và PDF |
| docs/agenda.vi.md | Chương trình nửa ngày và cả ngày |
| docs/prerequisites.vi.md | Những gì người học cần cài trước |
| docs/facilitator-guide.vi.md | Ghi chú cho người dẫn workshop |
| compose.yaml | MariaDB cục bộ, thêm profile cho lab 4 và lab 5 |
| scripts/ | Dựng slide, chạy một bài lab kèm lời giải |

## Chuẩn bị bài lab đầu tiên

1. Đọc docs/prerequisites.vi.md, cài Docker và Python
2. Chép .env.example, đổi mật khẩu, bật các container
3. Nạp dữ liệu lab 1 và chạy check.sh

```bash
git clone \
  https://github.com/hitechcloudvn/vdb-mariadb-workshop
cd vdb-mariadb-workshop
cp .env.example .env    # change the passwords first
set -a && . ./.env && set +a
docker compose up -d --wait
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt

python labs/lablib.py seed labs/01-mcp-least-privilege
labs/01-mcp-least-privilege/check.sh   # fails until solved
```

## Dành cho người học và người dẫn

- **Container chỉ dùng một lần.** Không đưa dữ liệu thật vào máy chủ của workshop
- **Lab 5 và 6 chạy cục bộ.** Lab 1 đến 4 làm được cả trên dịch vụ vDB MariaDB
- **Hai giấy phép.** Slide và bài viết theo CC BY 4.0, ghi nguồn HiTechCloud. Mã theo Apache-2.0

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](vdb-mariadb-workshop-vi.pdf)
