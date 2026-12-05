from contacts.views import (
    ProfessorListView,
    ContactRequestCreateView,
    ApproveRequestView,
    RejectRequestView, RevokeRequestView,
)
from django.urls import path

urlpatterns = [
    path('professor/', ProfessorListView.as_view(), name='professor-list'),
    path('requests/', ContactRequestCreateView.as_view(), name='request-create'),
    path('requests/<int:pk>/approve/', ApproveRequestView.as_view(), name='request-approve'),
    path('requests/<int:pk>/reject/', RejectRequestView.as_view(), name='request-reject'),
    path('requests/<int:pk>/revoke/', RevokeRequestView.as_view(), name='request-revoke'),

]
