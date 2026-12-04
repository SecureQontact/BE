from django.contrib import admin

from contacts.models import UserProfile, ContactPermission


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'private_phone']


@admin.register(ContactPermission)
class ContactPermissionAdmin(admin.ModelAdmin):
    list_display = ['id', 'student', 'professor', 'state', 'expires_at']
    list_filter = ['state']
