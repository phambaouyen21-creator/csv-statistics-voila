# Ứng dụng phân tích thống kê dữ liệu CSV

Ứng dụng web tương tác xây dựng bằng `ipywidgets`, `pandas`, `matplotlib` và đóng gói bằng `Voilà` để triển khai trên Render.

## Tính năng chính
- Tải tệp CSV trực tiếp trên trình duyệt (hỗ trợ tự động nhận diện dấu phân cách và bảng mã UTF-8/CP1258).
- Xem trước bảng dữ liệu và chọn cột cần phân tích.
- Tính các chỉ số thống kê mô tả (`count`, `missing`, `mean`, `std`, `min`, `Q1`, `median`, `Q3`, `max`, `nunique`).
- Vẽ 5 loại biểu đồ: Histogram, Boxplot, Scatter, Đường (Line) và Cột (Bar).