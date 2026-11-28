# 04 - Phân tích Tương quan Tăng trưởng GDP và Lạm phát (1996 – 2024)

Ứng dụng phân tích dữ liệu kinh tế vĩ mô và trực quan hóa mối quan hệ giữa tốc độ tăng trưởng GDP và tỷ lệ lạm phát giai đoạn **1996 – 2024**, được đóng gói thành dịch vụ web tương tác bằng **FastAPI** và triển khai trên **Render**.

## 1. Mục tiêu dự án
- Thu thập, làm sạch và tổng hợp chuỗi dữ liệu kinh tế vĩ mô (GDP growth và Inflation) giai đoạn 1996 – 2024.
- Tính toán các chỉ số thống kê mô tả (trung bình, độ lệch chuẩn, min, max, trung vị) và hệ số tương quan.
- Trực quan hóa xu hướng biến động theo thời gian và biểu đồ phân tán thể hiện mối quan hệ giữa tăng trưởng GDP và lạm phát.
- Cung cấp giao diện web trực quan để tra cứu bảng số liệu và biểu đồ trực tuyến.

## 2. Cấu trúc thư mục
```text
04_gdp_inflation/
├── data/
│   └── gdp_inflation.csv                  # Dữ liệu đầu vào chuẩn hóa (1996–2024)
├── notebooks/
│   └── macro_analysis.ipynb               # Notebook khám phá và thử nghiệm phân tích
├── outputs/
│   ├── images/
│   │   ├── gdp_inflation_trends.png       # Biểu đồ xu hướng GDP & Lạm phát qua các năm
│   │   └── gdp_inflation_relationship.png # Biểu đồ tương quan GDP vs Lạm phát
│   └── tables/
│       ├── gdp_inflation_1996_2024.csv    # Bảng chuỗi dữ liệu đã xử lý
│       └── macro_summary_stats.csv        # Bảng thống kê mô tả tổng hợp
├── src/
│   ├── __init__.py
│   ├── analysis.py                        # Xử lý dữ liệu và tính toán thống kê
│   └── charts.py                          # Sinh biểu đồ trực quan bằng Matplotlib
├── app.py                                 # Web server FastAPI phục vụ API & giao diện
├── index.html                             # Giao diện Dashboard hiển thị kết quả
├── main.py                                # Script chạy pipeline phân tích độc lập
├── requirements.txt                       # Danh sách thư viện Python phụ thuộc
└── README.md                              # Tài liệu hướng dẫn dự án