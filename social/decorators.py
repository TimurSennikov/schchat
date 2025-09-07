from functools import wraps

from django.http import HttpResponseRedirect
from django.urls import reverse

def auth_required(function):
    @wraps(function)
    def wrap(request, *args, **kwargs):
        if request.user.is_anonymous:
            return HttpResponseRedirect("/accounts/login")
        return function(request, *args, **kwargs)

    return wrap

class AuthRequiredMixin:
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return HttpResponseRedirect('/')
        return super().dispatch(request, *args, **kwargs)

class NoProfileMixin:
    def dispatch(self, request, *args, **kwargs):
        if not hasattr(request.user, 'profile'):
            return super().dispatch(request, *args, **kwargs)
        else:
            print("profile")
            return HttpResponseRedirect('/')
