from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "author": "Nguyen A", "quantity": 12, "price": 150000},
    {"id": 2, "title": "FastAPI Beginner", "author": "Tran B", "quantity": 3, "price": 200000},
    {"id": 3, "title": "Clean Code", "author": "Nguyen A", "quantity": 5, "price": 250000},
    {"id": 4, "title": "Database Design", "author": "Le C", "quantity": 0, "price": 180000},
    {"id": 5, "title": "Web API Design", "author": "Tran B", "quantity": 20, "price": 300000},
]
@app.get("/books")
def get_all_books():
    return {"message":"Danh sách sách","data":books}

@app.get_details("/books/detail")
def get_details():
    return {"message":"Chi tiết sách","data":books[0]}
@app.add_books("/books/add")
def add_books():
    new_book = {"id": 6, "title": "New Book", "author": "New Author", "quantity": 10, "price": 100000}
    books.append(new_book)
    return {"message": "Thêm sách thành công", "data": new_book}
@app.update_books("/books/update")
def update_books():
    books[0]["title"] = "Python Advanced"
    return {"message": "Cập nhật thành công", "data": books[0]}
@app.delete("/books/delete")
def delete_book():
    deleted = books.pop()
    return {"message": "Xóa thành công", "data": deleted}
@app.get("/books/statistics")
def get_statistics():
    total_books=len(books)
    total_quantity=sum(books["quantity"] for books in books)
    out_of_stock=len([book for book in books if book['quantity']==0])
    return {
        "message": "Thống kê sách",
        "data": {
            "total_books": total_books,
            "total_quantity": total_quantity,
            "out_of_stock": out_of_stock
        }
    }

@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock = [book for book in books if book["quantity"] <= 5]
    if not low_stock:
        return {"message": "Không có sách nào sắp hết hàng", "data": []}
    return {"message": "Sách sắp hết hàng", "data": low_stock}

@app.get("/books/newest")
def get_newest_book():
    return {"message": "Sách mới nhất", "data": books[-1]}
