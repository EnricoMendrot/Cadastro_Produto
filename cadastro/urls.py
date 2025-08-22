#SERVE PARA CRIAR  AS ROTAS - PATHS

from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]
