"""
PHÂN TÍCH LỖI:
1. Sau khi chạy dòng lệnh delivery_orders.insert(0, "GE000"):
- Danh sách delivery_orders thêm 1 phần tử "GE000" vào đầu danh sách

2. Lý do dòng delivery_orders[1] = "GE002-UPDATED" sửa sai đơn hàng cần cập nhật và sau khi chèn "GE000" vào đầu danh sách, "GE002" đang nằm ở index nào?:
- Vì cập nhật sau khi insert "GE000" nên index thực tế của "GE002" bị đẩy lên thành 2 thay vì 1
=> delivery_orders[1] = "GE002-UPDATED" phải là delivery_orders[2] = "GE002-UPDATED"

3. Dòng delivery_orders.remove(3) gây lỗi vì:
- remove() là xóa theo value chứ không phải index

4. Phương thức remove() xóa phần tử theo giá trị hay theo vị trí?
- remove() xóa theo giá trị

5. Muốn xóa đơn hàng "GE003-CANCEL", cần viết lệnh như thế nào?
- delivery_orders.remove("GE003-CANCEL")

6. Phương thức pop() có tác dụng gì?
- Xóa phần tử theo index

7. Vì sao chương trình báo lỗi khi in biến transferred_order?
- Vì biến chưa được khởi tạo trước khi sử dụng

8. Muốn lưu lại đơn hàng vừa lấy ra bằng pop(), cần viết lệnh như thế nào?
- transferred_order = delivery_orders.pop()
"""

# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Cập nhật mã đơn hàng
delivery_orders[2] = "GE002-UPDATED"

# Xóa đơn hàng bị hủy
delivery_orders.remove("GE003-CANCEL")

# Lấy đơn hàng cuối cùng để bàn giao
transferred_order = delivery_orders.pop()

# Hiển thị kết quả
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)
