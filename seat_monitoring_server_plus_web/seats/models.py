from django.db import models

class Room(models.Model):
    room_id = models.CharField(max_length=64, unique=True)
    name = models.CharField(max_length=128)
    def __str__(self): return f"{self.name} ({self.room_id})"

class Seat(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name="seats")
    seat_id = models.CharField(max_length=64)
    roi_json = models.TextField(blank=True, default="")
    class Meta:
        unique_together = ("room", "seat_id")
    def __str__(self): return f"{self.room.room_id}:{self.seat_id}"

class SeatState(models.Model):
    EMPTY="EMPTY"; OCCUPIED="OCCUPIED"; SUSPECT="SUSPECT"
    STATE_CHOICES=[(EMPTY,"EMPTY"),(OCCUPIED,"OCCUPIED"),(SUSPECT,"SUSPECT")]
    seat = models.OneToOneField(Seat, on_delete=models.CASCADE, related_name="state")
    state = models.CharField(max_length=16, choices=STATE_CHOICES, default=EMPTY)
    last_changed = models.DateTimeField(auto_now=True)
    last_seen_person_ts = models.DateTimeField(null=True, blank=True)
    def __str__(self): return f"{self.seat} -> {self.state}"

class SeatEvent(models.Model):
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE, related_name="events")
    prev_state = models.CharField(max_length=16, blank=True, default="")
    new_state = models.CharField(max_length=16)
    confidence = models.FloatField(default=0.0)
    ts = models.DateTimeField(auto_now_add=True)
    class Meta:
        indexes=[models.Index(fields=["ts"])]
    def __str__(self): return f"{self.seat} {self.prev_state}->{self.new_state} @{self.ts}"
