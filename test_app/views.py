from django.http import HttpResponse
from django.shortcuts import render
from django.views.generic import CreateView
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from .forms import * 
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect

def index(request):
       user = request.user
       if user.is_anonymous:
           #if user isnt logged in 
           return render(request, 'index.html')
      
       elif user.is_superuser:
           return render(request, 'organiser_dashboard.html')
      
       elif user.user_type == 'member':
               # user is student
           return render(request, 'customer_dashboard.html')
      
       elif user.user_type == 'organiser':
           # user is teacher
           return render(request, 'organiser_dashboard.html')
       else:
           # not logged in at all
           # either show generic landing page
           # or redirect to login
           return render(request, 'index.html')


class UserSignupView(CreateView):
    model = User
    form_class = UserSignupForm
    template_name = 'user_signup.html'

    def get_context_data(self, **kwargs):
        return super().get_context_data(**kwargs)

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect('/')

class UserLoginView(LoginView):
    template_name='login.html'


def logout_user(request):
    logout(request)
    return redirect("/")


@login_required
def create_event(request):
    if request.user.user_type != 'organiser':
        return redirect('member-dashboard')

    if request.method == 'POST':
        form = EventCreation(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.organiser = request.user
            event.save()
            return redirect('organiser_event_view')
    else:
        form = EventCreation()

    return render(request, 'create_new_events.html', {'form': form})

@login_required
def edit_events(request, pk):
    event = Event.objects.get(pk=pk)

    if event.organiser != request.user:
        return redirect('organiser_events_view')

    if request.method == 'POST':
        form = EventCreation(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect('organiser_event_view')
    else:
        form = EventCreation(instance=event)

    return render(request, 'edit_event.html', {'form': form})


@login_required
def organiser_event_view(request):
    user = request.user
    if user.user_type == 'organiser':
        event = Event.objects.filter(organiser=user).order_by('date')
        return render(request, 'organiser_events_view.html', {'event':event})
    
    else:
        return render(request, 'member_dashboard.html')
    

@login_required
def individual_event(request, aid):
    event = Event.objects.get(id=aid)
    return render(request, 'individual_event.html', {'event': event})


# Book an activity (member only)
@login_required
def event_booking(request):
    
    if request.method == 'POST':
        form = EventBooking(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.customer = request.user
            ticket.total_price = ticket.quantity * ticket.event.price
            ticket.save()
            return redirect('my_events')
    else:
        form = EventBooking()

    return render(request, 'member_event_booking.html', {'form': form})


@login_required
def my_events(request):
    user = request.user

    # If user is an organiser → show activities they created
    if user.user_type == 'member':
        ticket = Ticket.objects.filter(customer=user).order_by('date_ordered')


    return render(request, 'member_timetable_event_view.html', {'ticket': ticket})


@login_required
def my_event_bookings(request):
    events = Event.objects.filter(organiser=request.user)
    tickets = Ticket.objects.filter(event__in=events)

    return render(request, 'my_event_bookings.html', {
        'events': events,
        'tickets': tickets
    })
