from django.urls import path 
from book.views import book_detail_view, books_catalog_view   

urlpatterns = [
    path('catalog/', books_catalog_view, name='books_catalog'),
    path('detail/<int:book_id>/', book_detail_view, name='book_detail'),
]

