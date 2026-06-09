from django.shortcuts import render, get_object_or_404, redirect
from django.core.exceptions import ValidationError
from django.contrib.admin.views.decorators import staff_member_required
from .models import Room, Booking
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import RoomSerializer


def home(request):
    rooms = Room.objects.all()
    return render(request, 'booking/home.html', {'rooms': rooms})


def about(request):
    return render(request, 'booking/about.html')


def room_list(request):
    rooms = Room.objects.all()
    return render(request, 'booking/room_list.html', {'rooms': rooms})


def book_room(request, room_id):
    room  = get_object_or_404(Room, id=room_id)
    error = None

    if request.method == 'POST':
        user_name  = request.POST.get('user_name', '').strip()
        user_phone = request.POST.get('user_phone', '').strip()
        date       = request.POST.get('date', '').strip()
        start_time = request.POST.get('start_time', '').strip()
        end_time   = request.POST.get('end_time', '').strip()

        if not all([user_name, user_phone, date, start_time, end_time]):
            error = "Semua field wajib diisi."
        else:
            booking = Booking(
                room=room,
                user_name=user_name,
                user_phone=user_phone,
                date=date,
                start_time=start_time,
                end_time=end_time,
                status='PENDING'
            )
            try:
                booking.full_clean()
                booking.save()
                return redirect('booking_success')
            except ValidationError as e:
                error = " ".join(e.messages)

    return render(request, 'booking/book_form.html', {'room': room, 'error': error})


def booking_success(request):
    return render(request, 'booking/success.html')


def cek_booking(request):
    query    = request.GET.get('phone', '').strip()
    bookings = []
    searched = False
    if query:
        searched = True
        bookings = Booking.objects.filter(
            user_phone__icontains=query
        ).select_related('room').order_by('-date', '-start_time')
    return render(request, 'booking/cek_booking.html', {
        'bookings': bookings,
        'query':    query,
        'searched': searched,
    })


@staff_member_required(login_url='/admin/login/')
def admin_dashboard(request):
    status_filter = request.GET.get('status', '').upper()
    bookings = Booking.objects.select_related('room').order_by('-date', '-start_time')
    if status_filter in ('PENDING', 'CONFIRMED', 'CANCELLED'):
        bookings = bookings.filter(status=status_filter)
    return render(request, 'booking/admin_dashboard.html', {
        'bookings':        bookings,
        'current_filter':  status_filter,
        'total_count':     Booking.objects.count(),
        'pending_count':   Booking.objects.filter(status='PENDING').count(),
        'confirmed_count': Booking.objects.filter(status='CONFIRMED').count(),
        'cancelled_count': Booking.objects.filter(status='CANCELLED').count(),
    })


@staff_member_required(login_url='/admin/login/')
def update_booking_status(request, booking_id):
    if request.method == 'POST':
        booking    = get_object_or_404(Booking, id=booking_id)
        new_status = request.POST.get('status', '').upper()
        if new_status in ('CONFIRMED', 'CANCELLED', 'PENDING'):
            booking.status = new_status
            booking.save()
    return redirect('admin_dashboard')

@api_view(['GET', 'POST'])
def room_api_list(request):
    if request.method == 'GET':
        rooms = Room.objects.all()
        serializer = RoomSerializer(rooms, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = RoomSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'DELETE'])
def room_api_detail(request, pk):
    try:
        room = Room.objects.get(pk=pk)
    except Room.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = RoomSerializer(room)
        return Response(serializer.data)

    elif request.method == 'PUT':
        serializer = RoomSerializer(room, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        room.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
