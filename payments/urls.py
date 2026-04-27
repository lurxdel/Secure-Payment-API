from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('payment/', views.submit_payment, name='submit_payment'),
]
