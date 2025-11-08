from rest_framework import serializers
from .models import VuTaiNan, LoaiTaiNan, QuanHuyen

class LoaiTaiNanSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoaiTaiNan
        fields = ['id', 'ten_loai', 'icon_marker']

class VuTaiNanSerializer(serializers.ModelSerializer):
    loai_tai_nan = LoaiTaiNanSerializer(read_only=True)
    quan_huyen = serializers.PrimaryKeyRelatedField(
        queryset=QuanHuyen.objects.all(), allow_null=True, required=False
    )

    class Meta:
        model = VuTaiNan
        fields = [
            'id', 'lat', 'lng', 'thoi_gian', 'muc_do_thiet_hai', 
            'mo_ta', 'loai_tai_nan', 'quan_huyen'
        ]
        extra_kwargs = {
            'loai_tai_nan': {'required': True}
        }

class QuanHuyenThongKeSerializer(serializers.ModelSerializer):
    so_vu_tai_nan = serializers.IntegerField(read_only=True)

    class Meta:
        model = QuanHuyen
        fields = ['id', 'ten_quan_huyen', 'vung_ranh_gioi', 'so_vu_tai_nan']