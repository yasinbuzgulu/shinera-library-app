from django.urls import path
from . import views

app_name = 'library'

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('search/', views.search, name='search'),
    path('search-results/', views.search_results, name='search_results'),
    path('profile/', views.profile, name='profile'),
    path('add-book/', views.add_book, name='add_book'),
    path('edit-book/<int:book_id>/', views.edit_book, name='edit_book'),
    path('fetch-isbn/', views.fetch_isbn, name='fetch_isbn'),
]

