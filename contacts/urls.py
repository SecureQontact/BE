from contacts.views import (
    ProfessorListView,
    ContactRequestCreateView,
    ApproveRequestView,
    RejectRequestView, RevokeRequestView, RegisterView, MyRequestsListView, InitiateCallView,
)
from django.urls import path

urlpatterns = [
    path('professor/', ProfessorListView.as_view(), name='professor-list'),

    path('requests/', ContactRequestCreateView.as_view(), name='request-create'),
    path('requests/mine/', MyRequestsListView.as_view(), name='my-requests'),
    path('requests/<int:pk>/approve/', ApproveRequestView.as_view(), name='request-approve'),
    path('requests/<int:pk>/reject/', RejectRequestView.as_view(), name='request-reject'),
    path('requests/<int:pk>/revoke/', RevokeRequestView.as_view(), name='request-revoke'),

    path('register/', RegisterView.as_view(), name='register'),

path('calls/<int:pk>/initiate/', InitiateCallView.as_view(), name='call-initiate')

]
