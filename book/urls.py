from book import views
from django.urls import path

urlpatterns = [
    path('book/new/', views.book_create,name='book-create'),
    path('book/<int:pk>', views.book_detail,name='book-detail'),
    path('', views.book_list,name='book_list'),
    path('book/<int:pk>/edit/', views.book_update,name='book-update'),
    path('book/<int:pk>/delete/', views.book_delete,name='book_delete'),
]
