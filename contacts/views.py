
from rest_framework import generics, status
from django.contrib.auth import get_user_model
from rest_framework.generics import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from contacts.serializers import ApproveSerializer
from contacts.models import ContactPermission
from contacts.serializers import ProfessorPublicSerializer, ContactPermissionSerializer , RejectSerializer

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



class ApproveRequestView(APIView):
    permission_classes = [IsAuthenticated] # must be logged

    def post(self, request: Request, pk: int):
        cp = get_object_or_404(ContactPermission, pk=pk)

        if cp.professor != request.user: # from viene dalla SESSIONE/AUTENTICAZIONE
            return Response(
                {'detail': 'Only the receiving professor can approve this request.'},
                status=status.HTTP_403_FORBIDDEN,
            )
        serializer = ApproveSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        cp.approve(serializer.validated_data['hours'])
        cp.save()

        return Response(
            {'id': cp.id, 'state': cp.state, 'expires_at': cp.expires_at},
            status=status.HTTP_200_OK,
        )


class RejectRequestView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request: Request, pk: int):
        cp = get_object_or_404(ContactPermission, pk=pk)

        # object-level permission: only the professor THIS request was sent to can reject it
        if cp.professor != request.user:
            return Response(
                {'detail': 'Only the receiving professor can reject this request.'},
                status=status.HTTP_403_FORBIDDEN,
            )

        serializer = RejectSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        cp.reject(serializer.validated_data['reason'])
        cp.save()

        return Response(
            {'id': cp.id, 'state': cp.state, 'rejection_reason': cp.rejection_reason},
            status=status.HTTP_200_OK,
        )


class RevokeRequestView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request: Request, pk: int):
        cp = get_object_or_404(ContactPermission, pk=pk)

        if cp.professor != request.user:
            return Response(
                {'detail': 'Only the receiving professor can revoke this request.'},
                status=status.HTTP_403_FORBIDDEN,
            )

        cp.revoke()
        cp.save()

        return Response(
            {'id': cp.id, 'state': cp.state},
            status=status.HTTP_200_OK,
        )
