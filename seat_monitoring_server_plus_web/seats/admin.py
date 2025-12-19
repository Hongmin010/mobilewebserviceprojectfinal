from django.contrib import admin
from .models import Room, Seat, SeatState, SeatEvent

@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display=("room_id","name")
    search_fields=("room_id","name")

@admin.register(Seat)
class SeatAdmin(admin.ModelAdmin):
    list_display=("room","seat_id")
    list_filter=("room",)
    search_fields=("seat_id","room__room_id")

@admin.register(SeatState)
class SeatStateAdmin(admin.ModelAdmin):
    list_display=("seat","state","last_changed","last_seen_person_ts")
    list_filter=("state","seat__room")
    search_fields=("seat__seat_id","seat__room__room_id")

@admin.register(SeatEvent)
class SeatEventAdmin(admin.ModelAdmin):
    list_display=("seat","prev_state","new_state","confidence","ts")
    list_filter=("new_state","seat__room")
    search_fields=("seat__seat_id","seat__room__room_id")
