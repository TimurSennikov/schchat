from django.contrib import admin

from .models import *

@admin.register(DM)
class DMAdmin(admin.ModelAdmin):
    list_display = ('id',)
    filter_horizontal = ('members',)

@admin.register(DMMessage)
class DMMessage(admin.ModelAdmin):
    list_display = ('id', 'text')

@admin.register(Group)
class ChatAdmin(admin.ModelAdmin):
    list_display = ('id',)
    filter_horizontal = ('members',)
