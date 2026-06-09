from rest_framework import viewsets
from .models import Tugas
from .serializers import TugasSerializer

class TugasViewSet(viewsets.ModelViewSet):
    queryset = Tugas.objects.all()
    serializer_class = TugasSerializer