from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('apply/', views.apply_leave, name='apply_leave'),
    path('history/', views.leave_history, name='leave_history'),
    path('cancel/<int:pk>/', views.cancel_leave, name='cancel_leave'),
    path('manager/requests/', views.manager_requests, name='manager_requests'),
    path('manager/review/<int:pk>/', views.manager_review, name='manager_review'),
    path('manager/calendar/', views.manager_calendar, name='manager_calendar'),
    path('manager/history/', views.manager_history, name='manager_history'),
    path('manager/dashboard/', views.manager_dashboard, name='manager_dashboard'),
    path('manager/review/<int:pk>/', views.manager_review, name='manager_review'),

]
