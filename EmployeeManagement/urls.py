from django.contrib import admin
from django.urls import path,include

import API

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',include("API.urls"))
]
