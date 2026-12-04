from rest_framework.views import APIView

from contacts.views import ProfessorListView, ContactRequestCreateView
from django.urls import path

urlpatterns = [

    path('professor/',ProfessorListView.as_view(),name='professor-list'),
    path('requests/',ContactRequestCreateView.as_view(),name='request-create')

]