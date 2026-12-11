from rest_framework import viewsets
from .models import Admission
from .serializers import AdmissionSerializer


class AdmissionViewSet(viewsets.ModelViewSet):
    """
    Endpoint único de Admisión de Urgencias.
    POST → crea Admisión + Triaje + Signos Vitales de forma atómica.
    GET  → lista o detalle de admisiones.
    """
    queryset = Admission.objects.all().select_related('triage').prefetch_related('vital_signs')
    serializer_class = AdmissionSerializer
    http_method_names = ['get', 'post', 'head', 'options']  # Solo lectura + creación