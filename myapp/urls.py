from django.urls import path
from . import views

urlpatterns = [
    # Asosiy sahifa (Barcha kinolar, tanlangan kino va trendlar)
    path('', views.home_page, name='home'), 
    
    # Kino ko'rish sahifasi (ID bo'yicha): masalan, /movie/5/
    path('movie/<int:pk>/', views.movie_detail, name='movie_detail'),
    
    # Jonli qidiruv (AJAX) uchun manzil
    path('search-ajax/', views.search_ajax, name='search_ajax'),
]
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Admin panelga kirish: http://127.0.0.1:8000/admin/
    path('admin/', admin.site.urls), 
    
    # Barcha asosiy sahifalar myapp ichidagi urls.py dan o'qiladi
    path('', include('myapp.urls')), 
]

# Rasm va videolar (Media) brauzerda ko'rinishi uchun sozlama
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)