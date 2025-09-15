from django.urls import path
from .views import BetaUsersListView

urlpatterns = [
    path('beta-users/', BetaUsersListView.as_view(), name='beta-users-list'),
]