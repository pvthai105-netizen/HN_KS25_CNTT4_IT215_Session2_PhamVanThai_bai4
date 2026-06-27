# Phần 1: Phân tích Input/Output
# Input của bài toán là gì?
# input bài toán là danh sách sẵn có trong code là books

# Output mong muốn là gì?
# output mong muốn là những sách có số lượng <= 5 
# tức sách có số lượng sắp hết hàng

# Điều kiện để xác định sách sắp hết hàng là gì?
# điều kiện để xác định là những sách có quantity <= 5

# Đề xuất 2 giải pháp để duyệt danh sách và lọc sách
# giải pháp thứ nhất là tạo mảng rỗng sau đó duyệt qua mảng 
# nếu thỏa mãn điều kiện thì append vào mảng này những giá trị muốn
# không thì thỏa mãn thì không append và báo mảng rỗng

# giải pháp thứ 2 là dùng List Comprehenshion
# viết hết điều kiện và vòng lặp trong mảng đã tạo

# So sánh
# Độ dễ hiểu: code bằng vòng lặp cơ bản và tạo mảng rỗng thì dễ hiểu hơn 
# vì rõ ràng từng bước còn List Comprehension thì khó hiểu hơn chút vì phải thực hiện nhiều chức năng trong 1 đoạn code 
# Độ ngắn gọn: độ ngắn gọn thì code bình thường sẽ dài hơn và không ngắn bằng List Comprehenshion
# Dễ xử lý bẫy dữ liệu: code bình thường có thể viết từng điều kiện một và kiểm tra chi tiết hơn so với list comprehenshion
# Dễ bảo trì: code bình thường thì dễ bảo trì hơn khi điều kiện nhiều và phức tạp còn List Comprehenshion thì sẽ dễ bảo trì hơn 
# khi có ít điều kiện trong bài này thì List Comprehenshion dễ bảo trì hơn
# về hiệu suất thì list comprehenshion nhanh hơn vì không phải kiểm tra một số bước trung gian

from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get("/books/low-stock")
def get_books_low_stock():
    low_stock_books = [book for book in books if "quantity" in book and 0 <= book["quantity"] <= 5]
    if len(low_stock_books) == 0:
        return{
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
    return{
            "message": "Danh sách sách sắp hết hàng",
            "data": low_stock_books
    }