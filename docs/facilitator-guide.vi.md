> [English](facilitator-guide.md) | **Tiếng Việt**

# Hướng dẫn cho người dẫn

## Trước ngày diễn ra

* Gửi [phần chuẩn bị](prerequisites.vi.md) trước một tuần; đề nghị học viên chạy bước kiểm tra nhanh.
* Dựng slide: `npx @marp-team/marp-cli slides/vi/workshop.md -o workshop-vi.html`
  (hoặc tải bản HTML/PDF đính kèm trong GitHub release).
* Tự chạy từng lab bằng `scripts/run-lab.sh 01` … `06` — script nạp dữ liệu, chứng minh bộ kiểm tra
  báo chưa đạt, áp dụng lời giải tham khảo rồi chứng minh bộ kiểm tra báo đạt.
* Chuẩn bị máy dự phòng hoặc một instance vDB MariaDB dùng chung (mỗi học viên một cơ sở dữ liệu)
  cho những ai không chạy được Docker.

## Trong lúc làm lab

* Làm theo cặp: một người điều khiển agent, một người soát đề xuất.
* Nhấn mạnh quy trình **agent đề xuất → con người duyệt → bộ kiểm tra xác nhận**. Điểm chính không phải
  agent biết viết SQL, mà là đội ngũ vẫn nắm quyền kiểm soát.
* Khi `check.sh` báo lỗi, hãy cùng đọc thông điệp — đó là lúc học tốt nhất.
* Có thể làm lại một lab bất cứ lúc nào bằng cách chạy lại seed.

## Sự cố thường gặp

| Hiện tượng | Cách xử lý |
|---|---|
| `set LAB_ROOT_PASSWORD` | chạy `set -a; . ./.env; set +a` trong shell hiện tại |
| Cổng 3306 bị chiếm | dừng MariaDB/MySQL trên máy hoặc đổi cổng và `LAB_PORT` |
| Lab 4: không biết kiểu `VECTOR` | đang dùng máy chủ 11.4; hãy dùng dịch vụ `vector` (cổng 3308) |
| Lab 5: `Slave_IO_Running: Connecting` | sai mật khẩu `repl` hoặc replica không chạy cùng `--profile lab5` |
| Lab 6: lệnh binlog lỗi | dùng dịch vụ `db` trong `compose.yaml` (đã bật binary log) |

## Lưu ý khi truyền đạt

* Workshop là dự án độc lập của HiTechCloud; không giới thiệu như tài liệu chính thức hay được
  MariaDB Foundation hoặc MariaDB plc bảo trợ.
* Khi nói về vDB MariaDB, chỉ dùng thông tin trên trang sản phẩm công khai
  (<https://hitechcloud.vn/vdb-mariadb/>) — không hứa hẹn giá hay SLA trong buổi học.

## Giấy phép

Slide và văn bản: CC BY 4.0 — được tái sử dụng, giữ ghi công "HiTechCloud". Mã (bộ kiểm tra,
script, SQL): Apache-2.0.
