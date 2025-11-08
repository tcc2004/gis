from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Router cho ViewSets
router = DefaultRouter()
router.register(r'api/tai-nan', views.VuTaiNanViewSet, basename='vutainan')
router.register(r'api/loai-tai-nan', views.LoaiTaiNanViewSet, basename='loaitainan')
router.register(r'api/thong-ke-quan', views.QuanHuyenThongKeViewSet, basename='thongkequan')

urlpatterns = [
    # Trang bản đồ
    path('', views.map_view, name='map-view'),
    
    # API từ router
    path('', include(router.urls)),
    
    # PATH MỚI: Load GeoJSON VN 2025 (sửa lỗi 404)
    path('api/load-vn-geojson/', views.load_vn_geojson, name='load-vn-geojson'),
]