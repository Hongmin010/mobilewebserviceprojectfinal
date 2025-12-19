from django.core.management.base import BaseCommand
from seats.models import Room, Seat, SeatState

class Command(BaseCommand):
    help = "Create demo data: room + N seats + seat states."

    def add_arguments(self, parser):
        parser.add_argument("--room-id", type=str, default="central-3f")
        parser.add_argument("--room-name", type=str, default="중앙도서관 3층 열람실")
        parser.add_argument("--seats", type=int, default=20)
        parser.add_argument("--prefix", type=str, default="A-")

    def handle(self, *args, **opts):
        room_id = opts["room_id"]
        room_name = opts["room_name"]
        n = opts["seats"]
        prefix = opts["prefix"]

        room, _ = Room.objects.get_or_create(room_id=room_id, defaults={"name": room_name})
        if room.name != room_name:
            room.name = room_name
            room.save()

        created = 0
        for i in range(1, n + 1):
            seat_id = f"{prefix}{i:02d}"
            seat, was_new = Seat.objects.get_or_create(room=room, seat_id=seat_id)
            SeatState.objects.get_or_create(seat=seat)
            if was_new:
                created += 1

        self.stdout.write(self.style.SUCCESS(f"Room={room_id} Seats={n} (new {created})"))
