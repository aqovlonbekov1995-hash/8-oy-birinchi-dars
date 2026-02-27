from django.urls import path

from .views import *

urlpatterns =[
    path('cars/' ,CarListAPIView.as_view()),
    path('cars/<int:pk>/' ,CarDetailUpdateDeleteAPIView.as_view()),
]