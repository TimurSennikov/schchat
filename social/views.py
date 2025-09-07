from django.shortcuts import render
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView
from django.contrib.auth.forms import UserCreationForm

from .models import *
from .decorators import *

class CreateAccountView(CreateView):
    form_class = UserCreationForm
    success_url = '/'
    template_name = 'registration/signup.html'

class CreateProfileView(AuthRequiredMixin, NoProfileMixin, CreateView):
    model = Profile
    template_name = "accounts/create_profile.html"
    fields = ['profile_pic', 'bio']

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super(CreateProfileView, self).form_valid(form)

    success_url = '/'

class ProfilePageView(DetailView):
    model = Profile
    template_name = "accounts/profile.html"
