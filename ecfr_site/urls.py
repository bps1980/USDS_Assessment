from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('regulations.urls')),       # dashboard and frontend
    path('api/', include('regulations.api_urls'))  # api routes go here (we'll make this file)
]