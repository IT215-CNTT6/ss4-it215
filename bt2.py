from fastapi import FastAPI

app = FastAPI()


orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    # Bước 1: Kiểm tra xem trạng thái truyền vào có hợp lệ không
    valid_statuses = ["pending", "paid", "cancelled"]
    if status not in valid_statuses:
        return {
            "message": "Trạng thái đơn hàng không hợp lệ"
        }
        
    # Bước 2: Tạo một danh sách rỗng để chứa các đơn hàng thỏa mãn điều kiện
    filtered_orders = []
    
    # Bước 3: Duyệt qua từng đơn hàng và lọc
    for order in orders:
        if order["status"] == status:
            filtered_orders.append(order) # Thêm đơn hàng trùng khớp vào danh sách kết quả
            
    # Bước 4: Trả về danh sách đã lọc
    return filtered_orders