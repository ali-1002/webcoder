from django.urls import path
from .views import Emails, EmailsDPD
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('emails', Emails.as_view(), name='emails-post-get'),
    path('emails/<int:pk>', EmailsDPD.as_view(), name='emails-get-patch-delete'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)