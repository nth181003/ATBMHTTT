# Phiếu đọc bài báo — ghi chú tóm tắt tiếng Việt

**Citation:** Mazaher Kianpour & Ulrik Franke (2025), *The use of simulations in economic cybersecurity decision-making*, Journal of Cybersecurity 11(1), tyaf003, DOI 10.1093/cybsec/tyaf003.

**Mục tiêu chính:** Phân tích tiềm năng và rủi ro của việc dùng mô phỏng để hiểu xác suất và hậu quả trong quyết định kinh tế về an ninh mạng.

**Bản chất nghiên cứu:** Phân tích phương pháp luận, minh họa bằng các nghiên cứu khác và đề xuất khung câu hỏi đánh giá; không phải bản mô tả một thuật toán train/test với dataset đóng gói kèm.

**Câu hỏi nền:** Khi có dữ liệu không đủ hoặc lệch, liệu mô phỏng có làm quyết định đầu tư an ninh mạng tốt hơn, hay gây tin tưởng quá mức vào những giả định sai?

**Phương pháp của bài báo:** Phân tích lý thuyết ra quyết định, tổng quan ví dụ mô phỏng; bàn về bookkeeping và abstraction; phân tích các trường hợp thất bại; tổng hợp 11 nhóm câu hỏi thực hành.

**Dataset, metrics, numeric targets:** Không có dataset bắt buộc, metric định lượng chuẩn, hay bảng kết quả Monte Carlo thuộc chính paper để chạy lại y nguyên. Việc tự xây demo phải ghi là mở rộng mang tính minh họa.

**11 nhóm đánh giá (dịch ý theo Table 1):**
1. Tính toàn vẹn dữ liệu và tránh thiên lệch.
2. Độ chính xác và phạm vi dữ liệu.
3. Giả định phân phối xác suất và tính độc lập.
4. Bất đối xứng mô hình và hành vi tác nhân.
5. Cân bằng và tính động của hệ thống.
6. Giả định về thông tin của các tác nhân.
7. Minh bạch và khả năng tái lập.
8. Mức độ phù hợp của mô hình với bối cảnh.
9. Khả năng cập nhật, thích nghi.
10. Xác minh và kiểm thử mô hình.
11. Điều kiện sẵn sàng triển khai thực tế.

**6 hạn chế/điểm cần kiểm tra trong demo:**
- Không có dữ liệu thực để hiệu chỉnh xác suất tấn công.
- Khó kiểm tra tính độc lập của sự cố/tháng.
- Tổn thất cực hiếm rất lớn có thể bị mô hình đánh giá thấp.
- Tác nhân tấn công được mô phỏng đơn giản, không học hay thích nghi.
- Hiệu quả bảo mật theo tỷ lệ cố định là một giả định mạnh.
- Dễ diễn giải biểu đồ giả lập thành dự báo có giá trị thực nghiệm, dù chưa validation.

**Mapping:** `paper_mapping.csv`. **Trang bài gốc:** https://academic.oup.com/cybersecurity/article/11/1/tyaf003/8011238
