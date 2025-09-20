from django.urls import path
from .views import BetaUsersListView, UserRegistrationView

urlpatterns = [
    path('beta-users/', BetaUsersListView.as_view(), name='beta-users-list'),
    path('auth/register/', UserRegistrationView.as_view(), name='user-register'),
]