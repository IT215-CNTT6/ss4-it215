from fastapi import FastAPI, HTTPException, status
from typing import Optional

app = FastAPI()

# Danh sách dữ liệu sản phẩm gốc
products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_products(keyword: Optional[str] = None, max_price: Optional[float] = None):
    # 1. Xử lý bẫy dữ liệu: Kiểm tra giá tối đa không được âm
    if max_price is not None and max_price < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="max_price không được âm"
        )
    
    # Khởi tạo danh sách kết quả bằng toàn bộ sản phẩm ban đầu
    filtered_products = products

    # 2. Kiểm tra và lọc theo từ khóa keyword (Không phân biệt chữ hoa, chữ thường)
    if keyword is not None:
        filtered_products = [
            p for p in filtered_products 
            if keyword.lower() in p["name"].lower()
        ]

    # 3. Kiểm tra và lọc theo mức giá tối đa max_price
    if max_price is not None:
        filtered_products = [
            p for p in filtered_products 
            if p["price"] <= max_price
        ]

    # 4. Trả về kết quả cuối cùng sau khi lọc
    return filtered_products