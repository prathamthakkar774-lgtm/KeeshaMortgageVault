from django.urls import path
from core.views import Home,payment_history

urlpatterns = [
    path('',Home,name='Home'),
    path('payment-history/', payment_history, name='payment_history'),
]