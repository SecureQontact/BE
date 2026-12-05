"""URL configuration for the Qontact project."""
from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [

    path('api/v1/', include('contacts.urls')),
    path('api-auth/', include('rest_framework.urls')),  # login/logout per la browsable API
    path('api-token-auth/', obtain_auth_token, name='api-token-auth'),  # login -> ritorna un token


    path('nimda/', admin.site.urls),


    # OpenAPI schema + human-readable docs
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    path('swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
