from django.urls import path
from configapp.views import SignUpView

urlpatterns = [
    path('signup/', SignUpView.as_view()),
]