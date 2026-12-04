from datetime import timedelta
from django.utils import timezone
from django.conf import settings
from django.db import models

from contacts.domain import RejectionReason


class UserProfile (models.Model):
    """ Extend User Django in order to add teacher phone number """

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile',   # allow to use-> user.profile (in order to get profile from usr)
    )
    private_phone= models.CharField(max_length=20, blank=True)

    def __str__(self) -> str:
        return f'Profile of {self.user.username}'



class ContactPermission(models.Model):

    class State(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        APPROVED = 'APPROVED', 'Approved'
        REJECTED = 'REJECTED', 'Rejected'
        EXPIRED = 'EXPIRED', 'Expired'
        REVOKED = 'REVOKED', 'Revoked'

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='requests_sent',  # le richieste che lo studente ha inviato
    )
    professor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='requests_received',  # le richieste che il docente ha ricevuto
    )


    #choices=State.choices limite field at specific value declared in enum
    state=models.CharField(max_length=20, choices=State.choices, default=State.PENDING)
    motivation=models.TextField(max_length=500)
    rejection_reason=models.TextField(max_length= 100,blank=True) #present only if reject request (if not present the value is "")
    expires_at = models.DateTimeField(null=True, blank=True)  # null for db - blank for validation
    created_at = models.DateTimeField(auto_now_add=True) #triggered only one time in creation
    updated_at = models.DateTimeField(auto_now=True) #auto_now triggered only on save


    def approve(self,hours:int):

       if not isinstance(hours,int):
            raise TypeError('hours must be int')

       if hours <= 0:
           raise ValueError('hours must be positive')

       if self.state != ContactPermission.State.PENDING:
           raise ValueError(" Only Contact_Permission in Pending state can be approved")

       self.state = ContactPermission.State.APPROVED
       self.expires_at= timezone.now() + timedelta(hours=hours)


    def revoke(self):

        if self.state != ContactPermission.State.APPROVED:
            raise ValueError("Only Contact_permission with APPROVED state can be revoke")

        self.state = ContactPermission.State.REVOKED


    def reject(self, reason:str):

        if self.state != ContactPermission.State.PENDING:
            raise ValueError("Only a ContactPermission in PENDING state can be rejected")

        rejection_reason=RejectionReason(reason)
        self.rejection_reason=rejection_reason.value
        self.state = ContactPermission.State.REJECTED


    def is_active(self) -> bool:
        return (
                self.state == ContactPermission.State.APPROVED
                and self.expires_at is not None
                and timezone.now() < self.expires_at
                )