# Hướng dẫn giữa kỳ — chủ đề mô phỏng quyết định đầu tư an ninh mạng

## I. Tên đề tài trình bày
Mô phỏng quyết định triển khai ngay hoặc trì hoãn biện pháp bảo mật và đánh giá tổn thất kinh tế kỳ vọng.

Bài gốc: Kianpour, M. & Franke, U. (2025). *The use of simulations in economic cybersecurity decision-making.* Journal of Cybersecurity, 11(1), tyaf003. https://doi.org/10.1093/cybsec/tyaf003

**Lưu ý:** Bài báo gốc tập trung vào các vấn đề phương pháp luận và 11 nhóm câu hỏi đánh giá mô phỏng, không phải một bài ML có dataset/train/test và score để sao chép. Đây là demo tự xây dựng có ghi nguồn bài báo cảm hứng.

## II. 7 bước thực hiện cụ thể

1. Đọc paper và ghi phiếu: mục tiêu (mô phỏng hỗ trợ đánh giá xác suất/hậu quả), kiến thức nền (rủi ro/bất định), cơ chế (bookkeeping/abstraction), nguy cơ mô phỏng sai, 11 nhóm câu hỏi.
2. Dịch ý chính (tự diễn đạt tiếng Việt) các phần: Abstract, Introduction, Promise and peril, New knowledge from simulations, How abstraction/bookkeeping can fail, Framework, Discussion.
3. Chuẩn bị máy: Python phiên bản tương thích (đã kiểm tra demo bằng 3.11+), VS Code, cài requirements.txt trong venv.
4. Sinh 3 kịch bản giả định và checksum `python src/prepare_data.py`.
5. Chạy chương trình `python src/experiment.py` rồi đọc các bảng `outputs/summary.csv`, `outputs/results.csv`.
6. Chạy kiểm thử `python -m pytest tests -q`; chụp ảnh terminal và biểu đồ.
7. Làm 10–12 slide, tập demo 2–3 phút và chuẩn bị trả lời câu hỏi.

## III. Số liệu nghiên cứu giả định của nhóm (không thuộc paper)

- Số tháng: 24. Lựa chọn: triển khai ngay (tháng 0) hoặc trì hoãn 12 tháng.
- Xác suất có >=1 cuộc tấn công trong một năm: mức thấp 0.5%, trung bình 3%, cao 25%.
- Trung bình tổn thất khi sự cố xảy ra: 100,000 USD; mức thiệt hại biến động lognormal sigma=0.8.
- Biện pháp bảo mật có hiệu quả ngăn sự cố giả định 70% sau khi triển khai.
- Chi phí triển khai: 15,000 USD; lãi suất chiết khấu 8%/năm.
- Thử 3 seed 11,22,33; 3,000 đường đi mô phỏng cho lựa chọn quyết định; 5,000 đường đi đánh giá độc lập.

## IV. Slide đề xuất

1. Trang bìa (tên đề tài, mã số, giảng viên, học phần).
2. Bài báo gốc (DOI, tác giả, năm; phân loại là nghiên cứu phương pháp).
3. Dịch/tóm tắt vấn đề nghiên cứu (mô phỏng khi thiếu dữ liệu thực).
4. Nền tảng lý thuyết (risk vs uncertainty; bookkeeping vs abstraction).
5. Hạn chế bài báo và điều nhóm chọn tái lập theo ý tưởng.
6. Câu hỏi, H1-H3, mục tiêu đánh giá.
7. Dataset: không bắt buộc, synthetic 3 kịch bản, manifest + chống trùng.
8. Pipeline: scenario -> simulate actors -> action NOW/DELAY -> chiết khấu -> expected cost.
9. Công thức, giả định, baseline và Monte Carlo.
10. Kết quả so sánh (policy_comparison.png; ghi rõ số liệu giả định).
11. Phân tích nhạy cảm và ablation hành vi (sensitivity.png), lỗi/độ ổn định/chi phí chạy.
12. Giới hạn, đóng góp riêng, kết luận và hướng phát triển.

## V. Hỏi đáp demo

- **Có dataset bài báo không?** Bài này là paper phương pháp, đề bài ghi không bắt buộc dataset. Chúng em sử dụng synthetic scenarios và công khai assumptions + checksum; không giả nhận là dữ liệu của tác giả.
- **Baseline là gì?** Chính sách ngây thơ luôn trì hoãn 12 tháng; so với quyết định chọn kỳ vọng tổn thất thấp hơn bằng mô phỏng Monte Carlo.
- **Đâu là biến thể?** Bộ ra quyết định bằng Monte Carlo tối thiểu hóa chi phí kỳ vọng chiết khấu; thêm mô hình hành vi chiết khấu hyperbolic để so sánh.
- **Accuracy ở đâu?** Đây không phải bài phân loại; chỉ số chính là decision quality (trùng quyết định oracle nội bộ), expected total cost, breach loss, regret, sensitivity.
- **Vì sao có thể sai?** Do xác suất tấn công, tổn thất, hiệu quả bảo mật, tính độc lập và mô hình hành vi đều là giả định; mô phỏng không chứng minh hiệu quả thật.
- **Sao 3 lần chạy?** Ba seed độc lập cho lựa chọn; dữ liệu đánh giá dùng RNG tách riêng; không chọn seed đẹp nhất.
- **Có vượt bài báo chưa?** Không. Chỉ là demo ứng dụng ý tưởng từ khung lý thuyết và chưa có kiểm chứng thực tế.
- **Có tấn công mạng thật?** Không, chỉ phát sinh các sự kiện và tổn thất giả lập trên máy cá nhân.

## VI. Chứng cứ nên chụp ảnh nộp

- Terminal sau lệnh `python src/prepare_data.py`.
- Terminal sau lệnh `python src/experiment.py` (thấy bảng tóm tắt).
- Terminal sau `python -m pytest tests -q`.
- `outputs/policy_comparison.png` và `outputs/sensitivity.png`.
- File manifest SHA256 và `outputs/config.json`.

## VII. Phân biệt công việc giữa kỳ với cuối kỳ

- Giữa kỳ: ưu tiên slide + demo chạy được + giải thích nguồn và giới hạn.
- Cuối kỳ: mở rộng app/GUI, thí nghiệm nhiều tham số, báo cáo dài và kiểm chứng tốt hơn.
