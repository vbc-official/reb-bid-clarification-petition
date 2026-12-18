---
name: reb-bid-clarification-petition
description: >-
  Kích hoạt khi: Khi phát hiện E-HSMT có nội dung mâu thuẫn, không rõ ràng hoặc có tiêu chí hạn chế cạnh tranh cần đề nghị Bên mời thầu làm rõ trước khi đóng thầu. Soạn thảo văn bản đề nghị làm rõ E-HSMT, văn bản giải trình/làm rõ E-HSDT khi Bên mời thầu yêu cầu, và Đơn kiến nghị về kết quả lựa chọn nhà thầu đúng trình tự, thời hiệu theo Điều 90-91 Luật Đấu thầu 2023. Đầu ra: Văn bản đề nghị làm rõ E-HSMT (Clarification Request) chuẩn trích dẫn pháp lý.
---

# Soạn Văn bản làm rõ E-HSMT và kiến nghị kết quả lựa chọn nhà thầu

> **Nhóm chuyên môn:** Bất động sản, Xây dựng & Đấu thầu | **Repository:** `vbc-official/reb-bid-clarification-petition`

## 1. Khi nào kích hoạt
- Khi phát hiện E-HSMT có nội dung mâu thuẫn, không rõ ràng hoặc có tiêu chí hạn chế cạnh tranh cần đề nghị Bên mời thầu làm rõ trước khi đóng thầu.
- Khi Bên mời thầu có văn bản yêu cầu nhà thầu làm rõ tài liệu năng lực, nhân sự hoặc đơn giá khác thường trong E-HSDT.
- Khi nhà thầu bị loại hoặc đánh giá kết quả lựa chọn nhà thầu chưa thỏa đáng và muốn thực hiện quyền kiến nghị hợp pháp.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Luật Đấu thầu số 22/2023/QH15 (Điều 90, 91, 92 về Giải quyết kiến nghị trong đấu thầu).
- Nghị định 24/2024/NĐ-CP (quy trình gửi làm rõ trên Hệ thống mạng đấu thầu quốc gia và mức chi phí giải quyết kiến nghị).
- Thông tư 06/2024/TT-BKHĐT về thời hạn tiếp nhận và trả lời yêu cầu làm rõ.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin gói thầu và văn bản liên quan** | Mã TBMT, tên gói thầu, Bên mời thầu, Chủ đầu tư, nội dung E-HSMT hoặc Thông báo kết quả lựa chọn nhà thầu. |
| **Nội dung cần làm rõ hoặc kiến nghị** | Điều khoản cụ thể trong E-HSMT bị mâu thuẫn/hạn chế cạnh tranh, hoặc lý do nhà thầu bị loại trong Báo cáo đánh giá. |
| **Tài liệu chứng minh kèm theo** | Bản sao E-HSDT đã nộp, tài liệu chứng minh năng lực/kỹ thuật hợp lệ, trích dẫn điều khoản Luật Đấu thầu/Thông tư 06/2024. |
| **Thời điểm phát sinh sự kiện** | Ngày đóng thầu hoặc ngày đăng tải kết quả lựa chọn nhà thầu để tính thời hiệu nộp văn bản đúng luật. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Kiểm tra thời hiệu (Deadline) nộp văn bản làm rõ hoặc kiến nghị
  - Đề nghị làm rõ E-HSMT: phải gửi trên Hệ thống tối thiểu 03 ngày làm việc trước ngày có thời điểm đóng thầu.
  - Kiến nghị kết quả lựa chọn nhà thầu: phải gửi trong vòng 10 ngày kể từ ngày thông báo kết quả được đăng tải trên Hệ thống (trước khi ký hợp đồng).

### Bước 2: Xác định đúng chủ thể nhận văn bản và quy trình gửi
  - Gửi yêu cầu làm rõ E-HSMT và kiến nghị trước khi có kết quả đến Bên mời thầu/Chủ đầu tư trực tiếp trên Hệ thống mạng đấu thầu quốc gia.
  - Nếu không đồng ý với giải quyết của Chủ đầu tư, gửi đơn kiến nghị lên Người có thẩm quyền (kèm Hội đồng tư vấn giải quyết kiến nghị) trong vòng 05 ngày làm việc kể từ ngày hết hạn trả lời.

### Bước 3: Soạn thảo lập luận sắc bén, viện dẫn đúng điều khoản pháp luật
  - Trình bày khách quan, ngắn gọn: Nêu trích dẫn chính xác mục/trang của E-HSMT hoặc Kết quả đánh giá -> Đối chiếu với quy định tại Luật Đấu thầu 2023 / Nghị định 24/2024 / Thông tư 06/2024 -> Đề xuất kiến nghị cụ thể.
  - Tuyệt đối tránh ngôn từ cảm tính, quy chụp; tập trung vào bằng chứng tài liệu đã nộp trong E-HSDT.

### Bước 4: Xử lý yêu cầu làm rõ E-HSDT từ Bên mời thầu (nếu là bên bị hỏi)
  - Trả lời đúng thời hạn Bên mời thầu ấn định trên Hệ thống.
  - Nguyên tắc vàng: Làm rõ E-HSDT không được làm thay đổi nội dung cơ bản của E-HSDT đã nộp và không được làm thay đổi giá dự thầu (trừ sửa lỗi/hiệu chỉnh sai lệch theo quy định).

### Bước 5: Chuẩn bị chi phí giải quyết kiến nghị (nếu kiến nghị lên Người có thẩm quyền)
  - Nộp chi phí giải quyết kiến nghị cho bộ phận thường trực Hội đồng tư vấn theo tỷ lệ quy định tại Nghị định 24/2024/NĐ-CP (được hoàn trả nếu kiến nghị được kết luận là đúng).
  - Theo dõi văn bản trả lời chính thức và quyết định cuối cùng của Người có thẩm quyền.

## 5. Công thức & Quy tắc kiểm soát
- Thời hiệu kiến nghị kết quả lựa chọn nhà thầu: 10 ngày kể từ ngày kết quả được đăng tải trên Hệ thống mạng đấu thầu quốc gia.
- Chi phí giải quyết kiến nghị do nhà thầu nộp lên Hội đồng tư vấn: 0,02% giá dự thầu của nhà thầu có kiến nghị (tối thiểu 2.000.000 đồng và tối đa 50.000.000 đồng) theo Nghị định 24/2024/NĐ-CP.
- Khi trả lời làm rõ E-HSDT, nhà thầu được phép bổ sung tài liệu chứng minh tư cách hợp lệ, năng lực, kinh nghiệm nhưng không được thay thế nhân sự/thiết bị đã kê khai làm thay đổi bản chất hồ sơ (trừ trường hợp pháp luật cho phép).

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Gửi đơn kiến nghị bằng bản giấy qua đường bưu điện mà quên gửi qua Hệ thống mạng đấu thầu quốc gia, hoặc gửi quá thời hiệu 10 ngày nên bị từ chối thụ lý.
- [!] Khi làm rõ E-HSDT lại tự ý gửi kèm bảng giá sửa đổi làm thay đổi giá dự thầu, dẫn đến bị loại trực tiếp.
- [!] Không nộp chi phí giải quyết kiến nghị khi gửi đơn lên Người có thẩm quyền khiến hồ sơ kiến nghị không được xem xét.

### Checklist đầu ra bắt buộc
- [ ] Văn bản đề nghị làm rõ E-HSMT (Clarification Request) chuẩn trích dẫn pháp lý.
- [ ] Văn bản giải trình làm rõ E-HSDT kèm bộ tài liệu chứng minh bổ sung.
- [ ] Đơn kiến nghị kết quả lựa chọn nhà thầu gửi Chủ đầu tư / Người có thẩm quyền.
- [ ] Bảng theo dõi thời hiệu (Timeline Tracker) và chứng từ nộp chi phí kiến nghị.
