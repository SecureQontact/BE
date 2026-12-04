
from rest_framework import generics
from django.contrib.auth import get_user_model
from rest_framework.permissions import IsAuthenticated

from contacts.serializers import ProfessorPublicSerializer, ContactPermissionSerializer

User = get_user_model()

# Create your views here.

class ProfessorListView(generics.ListAPIView):
    serializer_class = ProfessorPublicSerializer
    queryset = User.objects.all()



class ContactRequestCreateView(generics.CreateAPIView):
    serializer_class = ContactPermissionSerializer
    permission_classes = [IsAuthenticated] # must be logged

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)  #usr from auth self.request.user