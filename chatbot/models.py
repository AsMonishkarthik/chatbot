from django.db import models

# Create your models here.

class Chat(models.Model):
    user_message = models.TextField()
    bot_responses = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user_message
