from rest_framework import serializers
from .models import Room, Seat, SeatState, SeatEvent

class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ["id","room_id","name"]

class SeatStateSerializer(serializers.ModelSerializer):
    class Meta:
        model = SeatState
        fields = ["state","last_changed","last_seen_person_ts"]

class SeatSerializer(serializers.ModelSerializer):
    room_id = serializers.CharField(source="room.room_id", read_only=True)
    room_name = serializers.CharField(source="room.name", read_only=True)
    state = SeatStateSerializer(read_only=True)
    class Meta:
        model = Seat
        fields = ["id","room_id","room_name","seat_id","state"]

class SeatEventSerializer(serializers.ModelSerializer):
    room_id = serializers.CharField(source="seat.room.room_id", read_only=True)
    seat_id = serializers.CharField(source="seat.seat_id", read_only=True)
    seat_pk = serializers.IntegerField(write_only=True)
    class Meta:
        model = SeatEvent
        fields = ["id","room_id","seat_id","seat_pk","prev_state","new_state","confidence","ts"]
        read_only_fields = ["id","room_id","seat_id","prev_state","ts"]
