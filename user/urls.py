from django.urls import path
from .views import UserView, UserDPD
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('users', UserView.as_view(), name='users-post-get'),
    path('users/<int:pk>', UserDPD.as_view(), name='users-get-patch-delete'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)