from rest_framework import viewsets, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from .models import VuTaiNan, LoaiTaiNan, QuanHuyen
from .serializers import VuTaiNanSerializer, LoaiTaiNanSerializer, QuanHuyenThongKeSerializer
from django.db.models import Count
from django.utils.dateparse import parse_datetime
from django.utils import timezone
from django.shortcuts import render
import requests  # Để fetch GeoJSON từ GitHub HDX
import json

class LoaiTaiNanViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = LoaiTaiNan.objects.all()
    serializer_class = LoaiTaiNanSerializer
    permission_classes = [permissions.AllowAny]

class VuTaiNanViewSet(viewsets.ModelViewSet):
    serializer_class = VuTaiNanSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = VuTaiNan.objects.select_related('loai_tai_nan', 'quan_huyen')
        
        start_time = self.request.query_params.get('start_time')
        end_time = self.request.query_params.get('end_time')

        if start_time and end_time:
            try:
                start_dt = parse_datetime(start_time)
                end_dt = parse_datetime(end_time)
                if start_dt and end_dt:
                    if timezone.is_naive(start_dt):
                        start_dt = timezone.make_aware(start_dt)
                    if timezone.is_naive(end_dt):
                        end_dt = timezone.make_aware(end_dt)
                    queryset = queryset.filter(thoi_gian__range=(start_dt, end_dt))
            except (ValueError, TypeError):
                pass
        
        return queryset

class QuanHuyenThongKeViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = QuanHuyenThongKeSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        return QuanHuyen.objects.annotate(
            so_vu_tai_nan=Count('tai_nan_list')
        ).order_by('-so_vu_tai_nan')

def map_view(request):
    return render(request, 'index.html')

# API: Load GeoJSON VN từ HDX GitHub (sửa URL đúng)
@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def load_vn_geojson(request):
    """Load & lưu GeoJSON 63 tỉnh VN (cập nhật 2025) từ HDX GitHub."""
    try:
        # URL ĐÚNG: GitHub raw từ HDX (63 tỉnh ADM1, cập nhật 2024-2025)
        url = 'https://github.com/wmgeolab/geoBoundaries/raw/9469f09/releaseData/gbOpen/VNM/ADM1/geoBoundaries-VNM-ADM1.geojson'
        response = requests.get(url)
        response.raise_for_status()
        geojson_data = response.json()
        
        # Lưu vào DB (giới hạn 34 để test sáp nhập 2025; bỏ [:34] nếu muốn full 63)
        saved_count = 0
        for feature in geojson_data['features'][:34]:  # Giới hạn 34 tỉnh mẫu
            props = feature['properties']
            name = props.get('shapeName', f'Unknown_{saved_count}')  # Tên tỉnh (tiếng Anh/Việt)
            geo_str = json.dumps(feature)  # Lưu GeoJSON as text
            
            quan, created = QuanHuyen.objects.get_or_create(
                ten_quan_huyen=name,
                defaults={'vung_ranh_gioi': geo_str}
            )
            if created:
                saved_count += 1
        
        return Response({
            'status': 'success',
            'saved_count': saved_count,
            'total_features': len(geojson_data['features']),
            'message': 'Loaded 63 tỉnh VN từ HDX (giới hạn 34 để test). Dữ liệu chưa cập nhật sáp nhập 2025 đầy đủ.',
            'sample_name': geojson_data['features'][0]['properties']['shapeName'] if geojson_data['features'] else None,
            'source': 'HDX geoBoundaries (CC-BY 4.0) - https://data.humdata.org/dataset/geoboundaries-admin-boundaries-for-viet-nam'
        })
    except Exception as e:
        return Response({'error': f'Lỗi tải GeoJSON: {str(e)}. Thử tải thủ công từ https://data.humdata.org/dataset/geoboundaries-admin-boundaries-for-viet-nam.'}, status=500)