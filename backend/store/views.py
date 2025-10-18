from rest_framework import viewsets
from .models import Phone
from .serializers import PhoneSerializer

class PhoneViewSet(viewsets.ModelViewSet):
    """
    Provides full CRUD:
    - GET (list/retrieve)
    - POST (create)
    - PUT/PATCH (update)
    - DELETE (destroy)
    """
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer
