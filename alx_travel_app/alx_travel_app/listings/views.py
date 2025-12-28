from rest_framework import viewsets
from .models import Listing
from .serializers import ListingSerializer

class ListingViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows travel listings to be viewed or edited.
    """
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer