from django.urls import path
from .views import (
    index, UserListView, ToggleUserActiveView, ToggleMailingBlockView,
    MailingListView, MailingCreateView, MailingUpdateView, MailingDeleteView,
    MessageListView, MessageCreateView, MessageUpdateView, MessageDeleteView,  # Обновили тут
    RecipientListView, RecipientCreateView, RecipientUpdateView, RecipientDeleteView  # Обновили тут
)

app_name = 'mailing'

urlpatterns = [
    # Главная
    path('', index, name='index'),

    # Рассылки
    path('mailings/', MailingListView.as_view(), name='mailing_list'),
    path('mailings/create/', MailingCreateView.as_view(), name='mailing_create'),
    path('mailings/<int:pk>/update/', MailingUpdateView.as_view(), name='mailing_update'),  # Новый путь
    path('mailings/<int:pk>/delete/', MailingDeleteView.as_view(), name='mailing_delete'),  # Новый путь

    # Сообщения
    path('messages/', MessageListView.as_view(), name='message_list'),
    path('messages/create/', MessageCreateView.as_view(), name='message_create'),
    path('messages/<int:pk>/update/', MessageUpdateView.as_view(), name='message_update'),  # Новый путь
    path('messages/<int:pk>/delete/', MessageDeleteView.as_view(), name='message_delete'),

    # Получатели
    path('recipients/', RecipientListView.as_view(), name='recipient_list'),
    path('recipients/create/', RecipientCreateView.as_view(), name='recipient_create'),
    path('recipients/<int:pk>/update/', RecipientUpdateView.as_view(), name='recipient_update'),  # Новый путь
    path('recipients/<int:pk>/delete/', RecipientDeleteView.as_view(), name='recipient_delete'),  # Новый путь

    # Менеджмент
    path('users/', UserListView.as_view(), name='user_list'),
    path('users/<int:pk>/toggle-active/', ToggleUserActiveView.as_view(), name='toggle_user_active'),
    path('mailing/<int:pk>/toggle-block/', ToggleMailingBlockView.as_view(), name='toggle_mailing_block'),
]
