from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from apps.catalogs.views import CategoryViewSet, TariffViewSet
from apps.subscriptions.views import SubscriptionViewSet
from apps.payments.views import PaymentViewSet
from apps.notifications.views import NotificationViewSet

router = DefaultRouter()
router.register('tariffs', TariffViewSet, basename='tariff')
router.register('categories', CategoryViewSet, basename='category')
router.register('subscriptions', SubscriptionViewSet, basename='subscription')
router.register('payments', PaymentViewSet, basename='payment')
router.register('notifications', NotificationViewSet, basename='notification')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/v1/auth/', include('apps.accounts.urls')),
    path('api/v1/', include(router.urls)),
]
