<p align="center"><img src="docs/presentation/images/banner-vi.png" alt="Workshop: AI agent (MCP) và MariaDB: Sáu bài lab thực hành có kiểm tra tự động, slide và hướng dẫn cho người dẫn, hai ngôn ngữ"></p>

# Workshop: AI agent (MCP) và MariaDB

[English](README.md) · **Tiếng Việt**

Đủ tài liệu để tổ chức một buổi workshop nửa ngày hoặc cả ngày, viết cho các startup AI Việt Nam. Người học biết cách nối agent vào MariaDB an toàn, thiết kế schema, sửa truy vấn chậm, tìm kiếm bằng MariaDB Vector, thêm read replica và khôi phục sau sự cố. Slide, bài lab và hướng dẫn có tiếng Việt và tiếng Anh. Bạn cũng có thể tự học một mình với Docker trên máy.

> Dự án độc lập của HiTechCloud. Không phải sản phẩm chính thức của, và không được MariaDB Foundation hay MariaDB plc bảo trợ. MariaDB là nhãn hiệu của MariaDB plc / MariaDB Foundation.

**Showcase**: [tính năng, luồng xử lý, thành phần](docs/presentation/SHOWCASE.vi.md) · **Bài giới thiệu**: [PowerPoint](docs/presentation/vdb-mariadb-workshop-vi.pptx), [PDF](docs/presentation/vdb-mariadb-workshop-vi.pdf)

<p align="center"><img src="docs/presentation/images/features-vi.png" alt="Sáu bài lab: Lab 1: agent truy cập an toàn; Lab 2: thiết kế schema; Lab 3: truy vấn chậm; Lab 4: MariaDB Vector; Lab 5: chuẩn bị mở rộng; Lab 6: sao lưu và khôi phục"></p>

<p align="center">
<img src="docs/presentation/images/shot-slide-title-vi.png" width="32%" alt="Slide mở đầu, bản tiếng Việt">
<img src="docs/presentation/images/shot-slide-mcp-en.png" width="32%" alt="Lab 1: MCP là gì và vì sao cần cẩn thận (bản tiếng Anh)">
<img src="docs/presentation/images/shot-slide-index-vi.png" width="32%" alt="Lab 3: quy tắc chỉ mục ghép">
<img src="docs/presentation/images/shot-slide-vector-en.png" width="32%" alt="Lab 4: truy vấn láng giềng gần nhất (bản tiếng Anh)">
</p>

## Cách hoạt động

<p align="center"><img src="docs/presentation/images/flow-vi.png" alt="Nạp dữ liệu → Thực hành → Kiểm tra → Đối chiếu"></p>

## Các bài lab

| # | Lab | Bạn sẽ | Máy chủ |
|---|---|---|---|
| 1 | [MCP + quyền tối thiểu](labs/01-mcp-least-privilege/README.vi.md) | cài plugin AI chính thức của MariaDB, tạo tài khoản MCP chỉ đọc | 10.11 / 11.4 / 11.8 |
| 2 | [Thiết kế lược đồ cùng agent](labs/02-schema-design/README.vi.md) | biến đặc tả thành DDL có collation tiếng Việt, khoá ngoại, CHECK | 10.11 / 11.4 / 11.8 |
| 3 | [Truy vấn chậm & chỉ mục](labs/03-slow-queries/README.vi.md) | đọc `EXPLAIN FORMAT=JSON`, thêm chỉ mục ghép | 10.11 / 11.4 / 11.8 |
| 4 | [RAG với MariaDB Vector](labs/04-vector-rag/README.vi.md) | `VECTOR(n)`, chỉ mục vector, láng giềng gần nhất, embedding tiếng Việt | 11.8 |
| 5 | [Chuẩn bị mở rộng](labs/05-scale-replicas/README.vi.md) | bản sao đọc GTID, connection pool, tuỳ chọn HA | 10.11 / 11.4 / 11.8 |
| 6 | [Sao lưu & PITR](labs/06-backup-pitr/README.vi.md) | dump + phát lại binlog tới ngay trước sự cố | 10.11 / 11.4 / 11.8 |

vDB MariaDB cung cấp 11.8 LTS, 11.4 LTS và 10.11 LTS; MariaDB Vector (lab 4) cần bản 11.8. Mọi lab
chạy được với các container cục bộ trong `compose.yaml`; lab 1–4 cũng chạy được trên một instance
vDB MariaDB.

Mỗi lab có `seed.sql`, `README` (EN + VI), lời giải tham khảo và `check.sh` (pytest) xác nhận trạng
thái cuối cùng. CI chạy **seed → bộ kiểm tra phải báo chưa đạt → lời giải → bộ kiểm tra phải báo
đạt** cho mọi lab trên MariaDB 10.11, 11.4 và 11.8.

## Bắt đầu nhanh

```bash
git clone https://github.com/hitechcloudvn/vdb-mariadb-workshop.git
cd vdb-mariadb-workshop
cp .env.example .env && set -a && . ./.env && set +a   # đổi mật khẩu trước
docker compose up -d --wait                            # thêm --profile lab4 / --profile lab5 khi cần
python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
python labs/lablib.py seed labs/01-mcp-least-privilege
labs/01-mcp-least-privilege/check.sh                   # báo chưa đạt cho tới khi bạn làm xong
```

Người dẫn: `scripts/run-lab.sh 01` chạy trọn một lab với lời giải tham khảo.

## Tài liệu

* Slide (Marp): [tiếng Việt](slides/vi/workshop.md) · [tiếng Anh](slides/en/workshop.md). Bản HTML và
  PDF được đính kèm trong mỗi [release](https://github.com/hitechcloudvn/vdb-mariadb-workshop/releases)
  và được tạo bằng `scripts/build-slides.sh`.
* [Chương trình (nửa ngày / cả ngày)](docs/agenda.vi.md) · [Chuẩn bị trước](docs/prerequisites.vi.md) ·
  [Hướng dẫn cho người dẫn](docs/facilitator-guide.vi.md)

## Dự án liên quan

* Plugin AI và máy chủ MCP chính thức của MariaDB: <https://github.com/mariadb/ai-plugins>
* [vdb-mariadb-vector-rag-vi](https://github.com/hitechcloudvn/vdb-mariadb-vector-rag-vi): bộ khởi tạo RAG tiếng Việt
* [vdb-mariadb-slow-query-advisor](https://github.com/hitechcloudvn/vdb-mariadb-slow-query-advisor): công cụ tư vấn chỉ mục chỉ đọc
* vDB MariaDB: <https://hitechcloud.vn/vdb-mariadb/> (xem giá hiện hành trên trang sản phẩm)

## CI

[![CI](https://github.com/hitechcloudvn/vdb-mariadb-workshop/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/vdb-mariadb-workshop/actions/workflows/ci.yml)

## Giấy phép

* Nội dung workshop (slide, văn bản lab, hướng dẫn): [CC BY 4.0](LICENSE-CC-BY-4.0.txt), ghi công "HiTechCloud".
* Mã (bộ kiểm tra, script, SQL, file compose): [Apache-2.0](LICENSE).

## Tài liệu dự án

[Giấy phép](LICENSE) · [Chính sách bảo mật](SECURITY.md) · [Đóng góp](CONTRIBUTING.md) · [Quy tắc ứng xử](CODE_OF_CONDUCT.md) · [Hỗ trợ](SUPPORT.md) · [Nhật ký thay đổi](CHANGELOG.md)
