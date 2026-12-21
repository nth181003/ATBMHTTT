# DT141: Khung mô phỏng Monte Carlo thích ứng và nhận thức rủi ro đuôi trong ra quyết định kinh tế an ninh mạng

*(Adaptive and Tail-Risk-Aware Monte Carlo Simulation Framework for Cybersecurity Economics Decision-Making)*

**Môn học:** An toàn và Bảo mật Hệ thống thông tin  
**Sinh viên thực hiện:** Nguyễn Tấn Hưng  
**MSSV:** 1150080018  
**Lớp:** 11_ĐH_CNPM1  
**Giảng viên hướng dẫn:** ThS. Phạm Trọng Huynh  
**Repository:** https://github.com/nth181003/ATBMHTTT

---

## 1. Giới thiệu đề tài

Đề tài xây dựng khung mô phỏng định lượng dựa trên bài báo nền tảng của Kianpour & Franke (2025) để hỗ trợ doanh nghiệp phân bổ ngân sách phòng thủ an ninh mạng tối ưu trong điều kiện ngân sách hữu hạn (**$150.000$ USD / 24 tháng**).

Ba cải tiến cốt lõi so với mô hình cơ sở (*Baseline*):
- **Chiết khấu thời gian thực nghiệm:** Tích hợp song song mô hình chiết khấu hàm mũ (*Exponential*, $r = 10\%$/năm) và chiết khấu hành vi (*Hyperbolic*, $k = 0{,}25$) để đánh giá thiên kiến hiện tại (*Present Bias*).
- **Tối ưu hóa nhận thức rủi ro đuôi (Mean-CVaR):** Bổ sung trọng số ngại rủi ro $\lambda = 0{,}4$ tại phân vị $\alpha = 95\%$ nhằm kiểm soát 5% kịch bản thiệt hại cực đoan.
- **Chiến lược giải ngân thích ứng (*Adaptive Staged*):** So sánh công bằng 3 phương án đầu tư (*Deploy Now*, *Delay 12m*, *Adaptive Staged*) trên dữ liệu sự cố thực tế từ **VCDB** (336 sự cố USD, tách độc lập Train/Test 70/30, khóa toàn vẹn bằng mã băm SHA-256).

---

## 2. Cấu trúc thư mục

```text
ATBMHTTT/
├── data/
│   ├── loss_usd.csv              # Tập dữ liệu thiệt hại USD lọc từ VCDB
│   ├── manifest.json             # Lưu seed và mã băm SHA-256 kiểm tra toàn vẹn
│   └── scenarios.csv             # Định nghĩa các kịch bản môi trường mô phỏng
├── outputs/
│   ├── config.json               # Cấu hình tham số khóa cố định
│   ├── runtime.json              # Thông tin thời gian thực thi mô phỏng
│   ├── results.csv               # Kết quả mô phỏng chi tiết
│   ├── summary.csv               # Bảng tổng hợp các chỉ số Mean, CVaR_95%
│   ├── sensitivity.csv           # Kết quả phân tích độ nhạy
│   ├── heldout_raw.csv           # Kết quả kiểm chứng trên tập Test độc lập
│   ├── monte_carlo_comparison.png
│   ├── policy_comparison.png
│   ├── sensitivity.png
│   └── missing_values.png
├── src/
│   ├── check_vcdb.py             # Kiểm tra cú pháp tệp JSON gốc VCDB
│   ├── prepare_data.py           # Làm sạch dữ liệu VCDB
│   ├── prepare_loss.py           # Lọc mẫu thiệt hại USD và chia tập
│   ├── eda_vcdb.py               # Phân tích khám phá dữ liệu (EDA)
│   ├── model.py                  # Mô hình chiết khấu & tối ưu Mean-CVaR
│   ├── monte_carlo_vcdb.py       # Lõi mô phỏng Monte Carlo trên dữ liệu VCDB
│   ├── experiment.py             # Chạy thực nghiệm so sánh 3 chiến lược
│   └── sensitivity_analysis.py   # Phân tích độ nhạy tham số
├── tests/
│   └── test_model.py             # Bộ kiểm thử tự động bằng pytest
├── HUONG_DAN_GIUA_KY.md          # Ghi chú giai đoạn giữa kỳ
├── paper_mapping.csv             # Ánh xạ yêu cầu từ bài báo gốc
├── paper_review.md               # Tóm tắt đánh giá bài báo nền tảng
├── requirements.txt              # Danh sách thư viện Python cần thiết
├── .gitignore
└── README.md
