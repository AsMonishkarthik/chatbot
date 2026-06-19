from django.shortcuts import render

# Create your views here.

from django.http import JsonResponse
from .chatbot_logic import get_response
from .models import Chat
import json

def home(request):
    return render(request,"chatbot/index.html")

def chat(request):

    if request.method == "POST":
        data = json.loads(request.body)
        user_msg = data["message"]
        bot_reply = get_response(user_msg)

        Chat.objects.create(
            user_message = user_msg,
            bot_responses = bot_reply
        )

        return JsonResponse({
            "reply":bot_reply
        })