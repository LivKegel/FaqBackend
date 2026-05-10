from django.urls import path
from .views import CreateUserView, LoginView  # Ersetze 'your_app' mit dem Namen deiner App

urlpatterns = [
    path('api/create_user/', CreateUserView.as_view(), name='create_user'),
    path('api/login/', LoginView.as_view(), name='api_login'),
]
