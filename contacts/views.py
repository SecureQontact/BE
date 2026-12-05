
from rest_framework import generics, status
from django.contrib.auth import get_user_model
from rest_framework.exceptions import PermissionDenied
from rest_framework.generics import get_object_or_404
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from contacts.serializers import ApproveSerializer, RegisterSerializer
from contacts.models import ContactPermission
from contacts.serializers import ProfessorPublicSerializer, ContactPermissionSerializer , RejectSerializer

User = get_user_model()

# Create your views here.

class ProfessorListView(generics.ListAPIView):
    serializer_class = ProfessorPublicSerializer
    queryset = User.objects.filter(groups__name='Professor')



class ContactRequestCreateView(generics.CreateAPIView):
    serializer_class = ContactPermissionSerializer
    permission_classes = [IsAuthenticated] # must be logged

    #take user from request and put it inside model
    #override perform_create -> default call only serializer.save
    def perform_create(self, serializer):
        if not self.request.user.groups.filter(name='Student').exists():
            raise PermissionDenied("Only students can create contact requests.")
        serializer.save(student=self.request.user)  #usr from auth self.request.user


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class MyRequestsListView(generics.ListAPIView):
    serializer_class = ContactPermissionSerializer
    permission_classes = [IsAuthenticated]

    # override get_queryset default just call self.queryset
    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name='Professor').exists():
            return ContactPermission.objects.filter(professor=user)
        if user.groups.filter(name='Student').exists():
            return ContactPermission.objects.filter(student=user)
        return ContactPermission.objects.none()



class InitiateCallView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        cp = get_object_or_404(ContactPermission, pk=pk)

        # object-level check: solo lo studente proprietario di questa richiesta
        if cp.student != request.user:
            return Response(
                {"detail": "You can only initiate calls for your own requests."},
                status=status.HTTP_403_FORBIDDEN
            )

        # qui succede la magia: un solo metodo di dominio decide tutto
        if not cp.is_active():
            return Response(
                {"detail": "This contact permission is not active."},
                status=status.HTTP_403_FORBIDDEN
            )

        # simulazione: niente vera integrazione telefonica, solo mock
        return Response(
            {"status": "call connected", "message": "Call successfully routed (simulated)."},
            status=status.HTTP_200_OK
        )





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
