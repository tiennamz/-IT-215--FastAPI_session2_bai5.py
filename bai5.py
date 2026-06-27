from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def menu():
    return {'message': 'Hệ thống quản lý sách'}

@app.get('/books')
def render_books():
    return {'Message': 'Danh sách sách'}

@app.get('/books/detail')
def render_books_detail():
    return {'Mesage': 'Chi tiết sách'}

@app.post('/books')
def add_books():
    return {'Message': 'Thêm mới sách'}

@app.put('/books/update')
def update_books():
    return {'Message': 'Cập nhật sách'}

@app.delete('/books/delete')
def deleta_books():
    return {'Message': 'Xóa sách'}

@app.get('/books/statistics')
def deleta_books():
    return {'Message': 'Thống kê sách'}

@app.get('/books/newest')
def deleta_books():
    return {'Message': 'Sách mới nhất'}

@app.get('/books/popular')
def deleta_books():
    return {'Message': 'Sách thịnh hành nhất'}


    
