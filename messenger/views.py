from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView, CreateView

from messenger.forms import MessageForm
from messenger.models import Message


class HomeView(LoginRequiredMixin, TemplateView):
    template_name = "messenger/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["num_messages"] = Message.objects.count()

        if last_viewed_message_id := self.request.session.get("last_viewed_message_id"):
            last_viewed_message = Message.objects.filter(pk=last_viewed_message_id).first()
            if last_viewed_message:
                context["last_viewed_message"] = last_viewed_message
            else:
                del self.request.session["last_viewed_message_id"]

        return context


class MessageListView(ListView):
    model = Message


class MessageDetailView(DetailView):
    model = Message

    def get_object(self, queryset=None):
        message = super().get_object(queryset=queryset)
        self.request.session["last_viewed_message_id"] = message.id

        return message

class MessageCreateView(CreateView):
    model = Message
    form_class = MessageForm
    success_url = reverse_lazy("messenger:message-list")
