from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Trỏ tất cả các URL khác vào ứng dụng 'map_app'
    path('', include('map_app.urls')), 
]