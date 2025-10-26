from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("catalog/", admin.site.urls),
    path("", views.home),
    path("contacts/", views.contacts),

]
