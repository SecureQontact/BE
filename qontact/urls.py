"""URL configuration for the Qontact project."""
from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

urlpatterns = [
    # API (contacts app) — da agganciare al prossimo passo:
    # path('api/v1/', include('contacts.urls')),

    path('nimda/', admin.site.urls),

    # OpenAPI schema + human-readable docs
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    path('swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
