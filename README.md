# Giữa kỳ: Economic Cybersecurity Simulation (demo minh họa)

**Lưu ý học thuật:** Đây là **mô hình do nhóm tự xây dựng, lấy cảm hứng từ** Kianpour & Franke (2025), *The use of simulations in economic cybersecurity decision-making*, DOI: https://doi.org/10.1093/cybsec/tyaf003. Bài gốc là nghiên cứu khung phương pháp và không công bố thí nghiệm Monte Carlo tương ứng để sao chép. **Không nói đây là code của tác giả hoặc là tái tạo nguyên văn kết quả của bài báo.**

## Mục đích
So sánh hai quyết định: triển khai kiểm soát bảo mật NOW (tháng 0) và DELAY (tháng 12), với thời hạn 24 tháng. Chi phí đầu tư + tổn thất do sự cố đều tính về hiện tại. Trường hợp Low/Medium/High risk đều là **giá trị giả định minh họa**, không phải dự báo thực tế.

## Chạy từ đầu (Windows PowerShell)

```powershell
cd cyber_midterm_demo
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src/prepare_data.py
python src/experiment.py
python -m pytest tests -q
```

Nếu lệnh `py` không tồn tại, thay bằng `python -m venv .venv`. Nếu PowerShell chặn Activate.ps1, dùng `cmd /c .venv\Scripts\python.exe src\experiment.py` hoặc trực tiếp `.venv\Scripts\python.exe` cho các lệnh trên.

## Sản phẩm
- `data/scenarios.csv`: ba cấu hình giả lập; `data/manifest.json`: SHA256, thời gian sinh, nguồn.
- `outputs/config.json`: seed, tham số, thư viện, môi trường.
- `outputs/results.csv`: chi tiết 3 seeds x 3 kịch bản x 3 chính sách.
- `outputs/heldout_raw.csv`: kết quả Monte Carlo ở tập đánh giá độc lập.
- `outputs/summary.csv`: decision quality, expected total cost, expected breach loss, regret, stability.
- `outputs/sensitivity.csv`, `outputs/sensitivity.png`: phân tích nhạy cảm.
- `outputs/policy_comparison.png`: biểu đồ các chính sách.
- `outputs/runtime.json`: thời gian chạy.
- `tests/test_model.py`: unit/negative tests.

## Phương pháp
- Mỗi tháng có xác suất tấn công `1 - (1-p_năm)^(1/12)`, giả định độc lập theo tháng.
- Độ lớn thiệt hại là lognormal, mean nhập qua `mean_impact` và sigma qua `impact_sigma`.
- Nếu kiểm soát đang hoạt động, có xác suất `effectiveness` để chặn mỗi sự cố mô phỏng.
- Discount: `(1+r)^(-tháng/12)` (chuẩn), hoặc `(1+r*tháng/12)^(-1)` (hyperbolic, hành vi).
- Các đường đi NOW/DELAY dùng cùng dòng ngẫu nhiên (common random numbers), giảm nhiễu khi so sánh.
- **Baseline:** luôn trì hoãn. **Biến thể 1:** Monte Carlo minimization với exponential discount. **Biến thể 2/ablation:** quyết định dựa trên hyperbolic discount với tỷ lệ chủ quan 60%/năm (minh họa thiên kiến ưu tiên ngắn hạn), nhưng vẫn đánh giá bằng chuẩn exponential 8%/năm. Con số 60% chỉ là giả định do nhóm chọn.
- Khuyến nghị được chọn trên MC 3.000 samples; sau đó đánh giá tách biệt trên 5.000 samples khác + chuẩn đối chiếu kỳ vọng giải tích (trong thế giới mô hình giả định).
- `decision_quality` = tỷ lệ quyết định trùng phương án chi phí thấp nhất theo kỳ vọng giải tích. Đây **không phải Accuracy của mô hình ML**; không có nhãn thực tế.
- `regret` = chi phí kỳ vọng của quyết định - chi phí kỳ vọng tốt nhất (cùng kịch bản).
- `heldout_mc_ci95_halfwidth` = 1.96*SE mô tả sai số Monte Carlo, không đo bất định của tham số thực tế.

## Hạn chế
- Không có dữ liệu sự cố thật; mọi tham số là giả định.
- Các tháng độc lập; không có sự cố lan truyền, hành vi chiến lược của kẻ tấn công, đổi mới đối thủ hoặc tác động phụ.
- Hiệu quả biện pháp cố định; thời gian triển khai được giả định là ngay tại tháng được chọn.
- Loss lognormal không bao quát toàn bộ đuôi cực trị và kịch bản hệ thống lớn.
- Không thể suy luận hiệu quả thật của đầu tư từ các biểu đồ mô phỏng.

## Trình bày
Slide: bài báo / nghiên cứu, khung lý thuyết, câu hỏi, scenario, pipeline, baseline, biến thể, quyết định, sensitivity, kiểm định, giới hạn. Demo 3 lệnh: chuẩn bị dữ liệu, chạy, test.
