"""engagements app 的 URL 配置。"""
from django.urls import path

from . import views

app_name = 'engagements'

urlpatterns = [
    path('', views.engagement_list_view, name='list'),
]
