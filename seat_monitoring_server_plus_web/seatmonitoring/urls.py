from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from rest_framework import routers
from rest_framework.authtoken.views import obtain_auth_token

from seats.views import RoomViewSet, SeatViewSet, SeatEventViewSet
from blog.views import PostViewSet

router = routers.DefaultRouter()
router.register(r'rooms', RoomViewSet, basename='rooms')
router.register(r'seats', SeatViewSet, basename='seats')
router.register(r'seat-events', SeatEventViewSet, basename='seat-events')
router.register(r'posts', PostViewSet, basename='posts')

urlpatterns = [
    path('', include('pages.urls')),
    path('web/', include('pages.urls')),
    path('accounts/', include('django.contrib.auth.urls')),

    path('admin/', admin.site.urls),

    path('api/auth/token/', obtain_auth_token),
    path('api/', include(router.urls)),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
