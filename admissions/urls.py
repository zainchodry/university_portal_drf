from django.urls import path
from .views import DepartmentListView, ApplyAdmissionView, ReviewApplicationView, MyApplicationView

urlpatterns = [
    path('departments/', DepartmentListView.as_view(), name='departments'),
    path('apply/', ApplyAdmissionView.as_view(), name='apply-admission'),
    path('review/<int:pk>/', ReviewApplicationView.as_view(), name='review-application'),
    path('my-applications/', MyApplicationView.as_view(), name='my-applications'),

]

