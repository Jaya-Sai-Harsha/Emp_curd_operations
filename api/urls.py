from django.urls import path
from api import views

urlpatterns = [
    path('e1/',views.Emp_details.as_view()),
    path('e2/<int:pk>/',views.Emp_details_1.as_view())
]