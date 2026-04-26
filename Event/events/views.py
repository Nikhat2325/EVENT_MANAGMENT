from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import render

from .models import Event, EventRegistration
from .serializers import EventSerializer, RegistrationSerializer


# =========================
# EVENT VIEWSET
# =========================
class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer

    def get_queryset(self):
        queryset = Event.objects.filter(status='approved')

        date = self.request.query_params.get('date')
        location = self.request.query_params.get('location')

        if date:
            queryset = queryset.filter(date=date)
        if location:
            queryset = queryset.filter(location__icontains=location)

        return queryset

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    # Admin approve event
    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        if request.user.role != 'admin':
            return Response({"error": "Not allowed"}, status=403)

        event = self.get_object()
        event.status = 'approved'
        event.save()
        return Response({"message": "Event approved"})


# =========================
# REGISTRATION VIEWSET
# =========================
class RegistrationViewSet(viewsets.ModelViewSet):
    queryset = EventRegistration.objects.all()
    serializer_class = RegistrationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    # Cancel registration
    @action(detail=True, methods=['delete'])
    def cancel(self, request, pk=None):
        registration = self.get_object()

        if registration.user != request.user:
            return Response({"error": "Not allowed"}, status=403)

        registration.delete()
        return Response({"message": "Registration cancelled"})
    
    from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

from django.shortcuts import render

from django.shortcuts import render, redirect
from .models import Event

def create_event(request):
    if request.method == "POST":
        title = request.POST.get('title')
        description = request.POST.get('description')
        date = request.POST.get('date')
        time = request.POST.get('time')
        location = request.POST.get('location')
        capacity = request.POST.get('capacity')

        Event.objects.create(
            title=title,
            description=description,
            date=date,
            time=time,
            location=location,
            capacity=capacity,
            created_by=request.user
        )

        return redirect('home')   # save ke baad home page

    return render(request, 'create_event.html')

def event_detail(request, id):
    return render(request, 'event_detail.html', {'id': id})

def my_events(request):
    return render(request, 'my_events.html')
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User


# REGISTER
from django.contrib.auth.models import User
from django.contrib.auth import get_user_model
from django.shortcuts import render, redirect

User = get_user_model()

def register_view(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            return render(request, 'register.html', {'error': 'Passwords do not match'})

        if User.objects.filter(username=username).exists():
            return render(request, 'register.html', {'error': 'Username already exists'})

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('register')

    return render(request, 'register1.html')

# LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect('/')   # home page
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'register.html')


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect('login')