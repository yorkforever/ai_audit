"""persons app 的 URL 配置。"""
from django.urls import path

from . import views

app_name = 'persons'

urlpatterns = [
    path('', views.person_list_view, name='list'),
]
