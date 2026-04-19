"""
clients app 的 URL 配置。

阶段 1 第 2 段：仅一个占位列表页。
阶段 1 第 3 段：补充 CRUD 路由（new/edit/delete/import/export）。
"""
from django.urls import path

from . import views

app_name = 'clients'

urlpatterns = [
    path('', views.client_list_view, name='list'),
]
