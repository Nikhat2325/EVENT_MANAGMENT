from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from events.views import EventViewSet, RegistrationViewSet
from events import views

router = DefaultRouter()
router.register('events', EventViewSet)
router.register('registrations', RegistrationViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    
    path('', views.home, name='home'),
    path('create/', views.create_event, name='create_event'),
    path('event/<int:id>/', views.event_detail, name='event_detail'),
    path('my/', views.my_events, name='my_events'),
     path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
]