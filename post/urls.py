from django.urls import path
from .views import Posts, Categories, LatestPosts, CategoryDPD, PostDPD
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('categories', Categories.as_view(), name='Categories-post-get'),
    path('categories/<int:pk>', CategoryDPD.as_view(), name='Categories-get-patch-delete'),
    path('posts', Posts.as_view(), name='posts-post-get'),
    path('posts/<int:pk>', PostDPD.as_view(), name='Post-get-patch-delete'),
    path('latest', LatestPosts.as_view(), name='latest-post-get'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)