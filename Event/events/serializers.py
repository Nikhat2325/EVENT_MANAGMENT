from rest_framework import serializers
from .models import Event, EventRegistration

class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = '__all__'
        read_only_fields = ['created_by', 'status']


class RegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = EventRegistration
        fields = '__all__'

    def validate(self, data):
        event = data['event']

        if EventRegistration.objects.filter(event=event).count() >= event.capacity:
            raise serializers.ValidationError("Event is full")

        return data