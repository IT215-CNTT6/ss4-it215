from fastapi import FastAPI


app = FastAPI()


products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

# SỬA LỖI: Sử dụng {product_id} để FastAPI nhận diện đây là Path Parameter
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    """
    Hàm xử lý lấy thông tin chi tiết của một sản phẩm dựa vào product_id truyền từ URL.
    Tham số product_id được ép kiểu dữ liệu 'int' để tự động kiểm tra tính hợp lệ.
    """

    for product in products:
        if product["id"] == product_id:
            return product  
    return {
        "message": "Không tìm thấy sản phẩm"
    }