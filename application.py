"""
Program: Module 4 Lab - Python API
Author: Damola Oluniran
Date: April 13, 2026
Description: CRUD API for Book
"""

from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# DATABASE
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
db = SQLAlchemy(app)

# MODEL (THIS IS YOUR BOOK)
class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    book_name = db.Column(db.String(100), nullable=False)
    author = db.Column(db.String(100), nullable=False)
    publisher = db.Column(db.String(100), nullable=False)

# HOME ROUTE
@app.route('/')
def index():
    return "Book API is running!"

# GET ALL BOOKS
@app.route('/books')
def get_books():
    books = Book.query.all()
    output = []

    for book in books:
        book_data = {
            'id': book.id,
            'book_name': book.book_name,
            'author': book.author,
            'publisher': book.publisher
        }
        output.append(book_data)

    return {"books": output}

# GET ONE BOOK
@app.route('/books/<id>')
def get_book(id):
    book = Book.query.get_or_404(id)

    return {
        "id": book.id,
        "book_name": book.book_name,
        "author": book.author,
        "publisher": book.publisher
    }

# ADD BOOK
@app.route('/books', methods=['POST'])
def add_book():
    book = Book(
        book_name=request.json['book_name'],
        author=request.json['author'],
        publisher=request.json['publisher']
    )

    db.session.add(book)
    db.session.commit()

    return {'id': book.id}

# DELETE BOOK
@app.route('/books/<id>', methods=['DELETE'])
def delete_book(id):
    book = Book.query.get(id)

    if book is None:
        return {"error": "not found"}

    db.session.delete(book)
    db.session.commit()

    return {"message": "Book deleted"}

# ⭐⭐⭐ THIS IS THE FIX ⭐⭐⭐
if __name__ == "__main__":
    with app.app_context():
        db.create_all()   # <-- THIS CREATES THE TABLE
    app.run(debug=True)