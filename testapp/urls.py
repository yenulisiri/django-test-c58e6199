from django.urls import path
from . import views

urlpatterns = [
    path('calculate/', views.CalculationAPIView.as_view(), name='calculate'),
    path('calculations/', views.CalculationAPIView.as_view(), name='calculation-list'),
    path('calculations/<int:pk>/', views.CalculationDetailAPIView.as_view(), name='calculation-detail'),
]