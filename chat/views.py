import time

from django.shortcuts import render
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.db.models import Q

from .models import *
from social.decorators import *

@login_required
def index(request):
    g = Group.objects.all().filter(members__id=request.user.id)
    return render(request, 'index.html', {'groups': g})

@login_required
def soc_dm(request, username):
    if request.user.username == username:
        return HttpResponseRedirect('/')

    target = get_object_or_404(User, username=username)
    try:
        dm = DM.objects.filter(members__in=[request.user, target]).distinct()[0]
    except Exception as e:
        print(e)
        print("This exception is NOT CRITICAL and is displayed because I forgot to remove debug. To hide it delete lines 27 and 28 of file chat/views.py")

        dm = DM()
        dm.save()
        dm.members.set([request.user, target])

    if request.method == 'POST':
        text = request.POST.get('text')

        msg = DMMessage(dm=dm, from_user=request.user, text=text)
        print(msg)
        msg.save()

    return render(request, 'chat/dm.html', {'dm': dm, 'target': target})

@login_required
def add_user_to_chat(request, chat_id):
    chat = get_object_or_404(Group, id=chat_id)
    if not request.user == chat.owner:
        return HttpResponseRedirect('/')

    if request.method == 'POST':
        username = request.POST.get('username')
        chat.members.add(get_object_or_404(User, username=username))
    return render(request, 'chat/add_user.html', {'chat': chat, 'everyone': User.objects.all()})

@login_required
def del_user_from_chat(request, chat_id):
    chat = get_object_or_404(Group, id=chat_id)
    if not request.user == chat.owner:
        return HttpResponseRedirect('/')

    if request.method == 'POST':
        username = request.POST.get('username')
        chat.members.remove(get_object_or_404(User, username=username))
    return render(request, 'chat/add_user.html', {'chat': chat, 'everyone': User.objects.all()})
class ChatCreateView(AuthRequiredMixin, CreateView):
    model = Group
    fields = ['id', 'name', 'pic', 'members']
    redirect_url = '/chat/'

    def get_absolute_url(self):
        return self.redirect_url

    def form_valid(self, form):
        self.object = form.save()

        try:
            _ = self.object.members.get(id=self.request.user.id)
        except Exception as e:
            print(e)
            self.object.members.add(self.request.user)

        self.object.owner = self.request.user
        self.object.save()

        return HttpResponseRedirect(self.get_absolute_url())

class GroupListView(AuthRequiredMixin, ListView):
    model = Group

class GroupDetailView(AuthRequiredMixin, DetailView):
    model = Group

    def get_queryset(self):
        q = super().get_queryset()
        q = q.filter(members__id=self.request.user.id)
        return q

    def post(self, request, *args, **kwargs):
        pk = self.kwargs['pk']
        group = self.get_queryset().filter(members__id=request.user.id).get(id=pk)

        text = request.POST.get("text")

        nm = Message(group=group, from_user=request.user, text=text)
        nm.save()

        return HttpResponseRedirect(request.path_info)


