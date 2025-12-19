from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from blog.models import Post
from seats.models import Room, Seat
from .forms import PostForm

def dashboard(request):
    posts = Post.objects.select_related("author").order_by("-created_at")[:12]
    room_id = request.GET.get("room_id", "central-3f")
    seats = Seat.objects.select_related("room").prefetch_related("state").filter(room__room_id=room_id).order_by("seat_id")[:80]
    rooms = Room.objects.all().order_by("name")
    return render(request, "pages/dashboard.html", {"posts": posts, "seats": seats, "rooms": rooms, "room_id": room_id})

def posts_list(request):
    posts = Post.objects.select_related("author").order_by("-created_at")
    return render(request, "pages/posts.html", {"posts": posts})

def seats_list(request):
    room_id = request.GET.get("room_id", "central-3f")
    seats = Seat.objects.select_related("room").prefetch_related("state").filter(room__room_id=room_id).order_by("seat_id")
    rooms = Room.objects.all().order_by("name")
    return render(request, "pages/seats.html", {"seats": seats, "rooms": rooms, "room_id": room_id})

@login_required
def upload_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            p = form.save(commit=False)
            p.author = request.user
            p.save()
            return redirect("pages:posts")
    else:
        form = PostForm()
    return render(request, "pages/upload.html", {"form": form})
