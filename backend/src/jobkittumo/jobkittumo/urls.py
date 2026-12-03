from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from jobkittumo.views import health_check

urlpatterns = [
    path("admin/", admin.site.urls),
    path("health/", name="health_check", view=health_check),
]

handler404 = "jobkittumo.views.custom_404"

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
