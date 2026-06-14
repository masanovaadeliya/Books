from django.shortcuts import render
from book.models import Book, Author, Genre, Tag

def books_catalog_view(request):
    books = Book.objects.all()
    return render(request, 'books.html', {'books': books})


def book_detail_view(request, book_id):
    book = Book.objects.get(id=book_id)
    return render(request, 'book_detail.html', {'book': book})
