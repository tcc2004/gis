from django.contrib import admin
from .models import QuanHuyen, LoaiTaiNan, VuTaiNan

@admin.register(QuanHuyen)
class QuanHuyenAdmin(admin.ModelAdmin):
    list_display = ('ten_quan_huyen',)
    search_fields = ('ten_quan_huyen',)

@admin.register(LoaiTaiNan)
class LoaiTaiNanAdmin(admin.ModelAdmin):
    list_display = ('ten_loai', 'icon_marker')

@admin.register(VuTaiNan)
class VuTaiNanAdmin(admin.ModelAdmin):
    list_display = ('id', 'thoi_gian', 'lat', 'lng', 'loai_tai_nan', 'muc_do_thiet_hai')
    list_filter = ('muc_do_thiet_hai', 'loai_tai_nan', 'quan_huyen')
    search_fields = ('mo_ta',)
    list_per_page = 20