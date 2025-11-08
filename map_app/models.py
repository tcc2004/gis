from django.db import models

class QuanHuyen(models.Model):
    """
    Quận/Huyện Việt Nam 2025 (708 đơn vị cấp 2).
    vung_ranh_gioi: GeoJSON từ API OSM/HDX.
    """
    ten_quan_huyen = models.CharField(max_length=255, unique=True)
    vung_ranh_gioi = models.TextField(blank=True, null=True, help_text="GeoJSON từ API VN 2025")

    def __str__(self):
        return self.ten_quan_huyen

class LoaiTaiNan(models.Model):
    """
    Phân loại tai nạn.
    """
    ten_loai = models.CharField(max_length=255)
    icon_marker = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return self.ten_loai

class VuTaiNan(models.Model):
    """
    Vụ tai nạn giao thông.
    """
    lat = models.FloatField(verbose_name="Vĩ độ")
    lng = models.FloatField(verbose_name="Kinh độ")
    thoi_gian = models.DateTimeField(verbose_name="Thời gian xảy ra")
    
    MUC_DO_CHOICES = (
        (1, 'Nhẹ'),
        (2, 'Trung bình'),
        (3, 'Nghiêm trọng'),
    )
    muc_do_thiet_hai = models.IntegerField(choices=MUC_DO_CHOICES, default=1)
    mo_ta = models.TextField(blank=True, null=True, verbose_name="Mô tả")

    loai_tai_nan = models.ForeignKey(LoaiTaiNan, on_delete=models.SET_NULL, null=True, related_name="tai_nan_list")
    quan_huyen = models.ForeignKey(QuanHuyen, on_delete=models.SET_NULL, null=True, related_name="tai_nan_list")

    class Meta:
        ordering = ['-thoi_gian']

    def __str__(self):
        return f"Tai nạn tại {self.lat}, {self.lng} lúc {self.thoi_gian.strftime('%H:%M %d-%m-%Y')}"