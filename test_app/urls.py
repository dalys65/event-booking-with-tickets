from django.urls import path
from . import views
from .forms import *

urlpatterns = [
   path('', views.index, name="index"),
   path('signup/', views.UserSignupView.as_view(), name='signup'),
   path('login/',views.LoginView.as_view(template_name="login.html", authentication_form=UserLoginForm), name='login'),
   path('logout/', views.logout_user, name="logout"),

   path('member_dashboard/', views.index, name='member-dashboard'),
   path('organiser_dashboard/', views.index, name='organiser-dashboard'),

   
   path('create_event/', views.create_event, name='create-event'),
   path('organiser_events_view/', views.organiser_event_view, name="organiser_event_view"),
   path('organiser_events_view/<int:aid>/', views.individual_event, name="individual-event"),
   path('organiser_events_view/<int:pk>/edit/', views.edit_events, name='edit-event'),

   path('member_event_booking/', views.event_booking, name="event-booking"),
   path('my_events/', views.my_events, name="my_events"),

   path('my_event_bookings/', views.my_event_bookings, name="my_event_bookings"),



] 
