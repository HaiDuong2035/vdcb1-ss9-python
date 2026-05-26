# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[1] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
delivery_orders.remove(3)

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)

# Sau khi chạy delivery_orders.insert(0, "GE000"), danh sách delivery_orders sẽ thêm phần tử "GE000" vào đầu danh sách và đẩy tất cả phần tử có sẵn lên 1 index
# Dòng delivery_orders[1] = "GE002-UPDATED" không sửa đơn hàng "GE002" vì trước đó đã thêm đơn hàng "GE000" vào vị trí đầu danh sách nên index của "GE002" không còn là 1 nữa
# Sau khi chèn "GE000" vào đầu danh sách, "GE002" đang nằm ở index = 2
# delivery_orders.remove(3) gây lỗi vì remove là xóa theo giá trị và trong list không có giá trị 3 nên gây lỗi
# Phương thức remove() xóa phần tử theo giá trị
# Muốn xóa đơn hàng "GE003-CANCEL", cần viết lệnh delivery_orders.pop(3)
# Phương thức pop() có tác dụng xóa theo index
# Chương trình báo lỗi khi in biến transferred_order vì biến chưa được khai báo
# Muốn lưu lại đơn hàng vừa lấy ra bằng pop(), cần viết lệnh transferred_order = delivery_orders.pop(index)

# Sửa code
# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED"

# Xóa đơn hàng bị khách hủy
delivery_orders.pop(3)

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)