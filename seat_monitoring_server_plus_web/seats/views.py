from django.utils import timezone
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Room, Seat, SeatState, SeatEvent
from .serializers import RoomSerializer, SeatSerializer, SeatEventSerializer
from .permissions import HasSecurityKey

class RoomViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Room.objects.all().order_by("id")
    serializer_class = RoomSerializer
    permission_classes = [permissions.IsAuthenticated]

class SeatViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = SeatSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = Seat.objects.select_related("room").prefetch_related("state").all()
        room_id = self.request.query_params.get("room_id")
        if room_id:
            qs = qs.filter(room__room_id=room_id)
        return qs.order_by("seat_id")

    @action(detail=True, methods=["get"])
    def events(self, request, pk=None):
        seat = self.get_object()
        events = seat.events.order_by("-ts")[:50]
        return Response(SeatEventSerializer(events, many=True, context={"request": request}).data)

class SeatEventViewSet(viewsets.ModelViewSet):
    serializer_class = SeatEventSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [permissions.IsAuthenticated(), HasSecurityKey()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        qs = SeatEvent.objects.select_related("seat","seat__room").all().order_by("-ts")
        room_id = self.request.query_params.get("room_id")
        seat_id = self.request.query_params.get("seat_id")
        if room_id:
            qs = qs.filter(seat__room__room_id=room_id)
        if seat_id:
            qs = qs.filter(seat__seat_id=seat_id)
        return qs

    def perform_create(self, serializer):
        seat_pk = serializer.validated_data.pop("seat_pk")
        seat = Seat.objects.get(pk=seat_pk)

        st, _ = SeatState.objects.get_or_create(seat=seat)
        prev = st.state

        new_state = serializer.validated_data.get("new_state")
        serializer.save(seat=seat, prev_state=prev)

        st.state = new_state
        if new_state == SeatState.OCCUPIED:
            st.last_seen_person_ts = timezone.now()
        st.save()
