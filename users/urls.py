
from django.contrib import admin
from django.urls import include, path
from django.http import JsonResponse

urlpatterns = [
    path('health', lambda request: JsonResponse({"status": "ok"})),
    path('admin/', admin.site.urls),
    path('api/auth/' , include('users_app.urls')),
    path('', include('django_prometheus.urls')),
]
