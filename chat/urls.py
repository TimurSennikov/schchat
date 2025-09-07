from django.conf.urls.static import static
from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path

from . import views

urlpatterns = [
    path('', views.index, name="home_page"),
    path('groups/', views.GroupListView.as_view(), name="group_list"),
    path('new/', views.ChatCreateView.as_view(), name="group_list"),
    re_path(r'^dm/(?P<username>\w+)$', views.soc_dm, name="soc_dm_view"),
    re_path(r'^groups/(?P<pk>\w+)$', views.GroupDetailView.as_view(), name="group_detail"),
    re_path(r'^groups/(?P<chat_id>\w+)/add_user$', views.add_user_to_chat, name="add_user_to_chat"),
    re_path(r'^groups/(?P<chat_id>\w+)/del_user$', views.del_user_from_chat, name="def_user_from_chat")
]
