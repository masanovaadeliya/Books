from django.contrib import admin
from book.models import Author, Genre, Tag, Book

admin.site.register(Author)
admin.site.register(Genre)
admin.site.register(Tag)
admin.site.register(Book)
