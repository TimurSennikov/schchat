from django.db import models
from django.contrib.auth.models import User

class Group(models.Model):
    id = models.CharField(primary_key=True, help_text="Юз группы (@)", max_length=32)

    name = models.CharField(help_text="Имя группы", max_length=32)

    members = models.ManyToManyField(User, related_name="chat_members", help_text="Клик по юзеру с зажатым Shift чтоб добавить/удалить из списка")

    pic = models.ImageField(null=True, blank=True, upload_to="photo/group")
    dm = models.BooleanField(default=False)

    owner = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name="chat_owner")

    def last_message(self):
        q = self.message_set.all().order_by("-creation")
        return q[0] if len(q) > 0 else None

class Message(models.Model):
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    from_user = models.ForeignKey(User, on_delete=models.CASCADE)

    creation = models.DateTimeField(auto_now=True)

    text = models.TextField()

class DM(models.Model):
    members = models.ManyToManyField(User)

class DMMessage(models.Model):
    dm = models.ForeignKey(DM, on_delete=models.CASCADE)
    from_user = models.ForeignKey(User, on_delete=models.CASCADE)

    text = models.TextField()
