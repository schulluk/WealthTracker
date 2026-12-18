"""
URL configuration for wealth project.
"""
from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from rest_framework_simplejwt.views import TokenRefreshView

from accounts.views import LoginView

urlpatterns = [
    # JWT Auth - custom login supporting both legacy and KEK-based auth
    path('api/auth/login/', LoginView.as_view(), name='token_obtain_pair'),
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # App URLs
    path('api/', include('accounts.urls')),
    path('api/', include('brokers.urls')),
    path('api/', include('portfolio.urls')),
    path('api/', include('exchange_rates.urls')),
]

if settings.ADMIN_URL:
    urlpatterns.insert(0, path(settings.ADMIN_URL, admin.site.urls))
