from django.contrib.auth import get_user_model
from rest_framework import serializers

from contacts.domain import MotivationText
from contacts.models import ContactPermission

User=get_user_model()

class ProfessorPublicSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name']


class ContactPermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model= ContactPermission
        fields = [
            'id', 'student', 'professor', 'state',
            'motivation', 'rejection_reason', 'expires_at',
            'created_at', 'updated_at',
        ]
        # campi che il client NON può impostare: li decide il backend
        read_only_fields = ['student', 'state', 'rejection_reason', 'expires_at', 'created_at', 'updated_at']


    # this method is automatically called(hook di DRF) when set this fields -> validate_<nomecampo>
    def validate_motivation(self,value):
        try:
           cleared = MotivationText(value) #return cleared and normalized version of value
        except ValueError as e:
            raise serializers.ValidationError({'motivation': e})
        return cleared.value