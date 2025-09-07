from django.urls import path, re_path

from . import views

urlpatterns = [
    re_path(r'^profile/(?P<pk>[0-9]+)$', views.ProfilePageView.as_view(), name="profile_page"),
    path('register', views.CreateAccountView.as_view(), name="register_view"),
    path('profile/create', views.CreateProfileView.as_view(), name="profile_create_page")
]
