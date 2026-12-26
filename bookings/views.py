from django.contrib import messages
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.utils.dateparse import parse_date
from rooms.models import Room
from .models import Booking

OPEN_HOUR = 8
CLOSE_HOUR = 20


def booking_form(request):
    context = {'rooms': Room.objects.all()}

    if request.method == 'POST':
        try:
            date = parse_date(request.POST.get('date', ''))
            start_hour = int(request.POST.get('start_hour', ''))
            end_hour = int(request.POST.get('end_hour', ''))
        except ValueError:
            date = None

        customer_name = request.POST.get('customer_name', '').strip()

        if date is None or not customer_name:
            messages.error(request, 'กรุณากรอกข้อมูลให้ครบและถูกต้อง')
            return render(request, 'bookings/booking_form.html', context)

        if start_hour < OPEN_HOUR or end_hour > CLOSE_HOUR:
            messages.error(request, 'ช่วงเวลาไม่ถูกต้อง (เปิด 8:00 - 20:00)')
            return render(request, 'bookings/booking_form.html', context)

        with transaction.atomic():
            room = get_object_or_404(Room.objects.select_for_update(), pk=request.POST.get('room_id'))

            overlapping = Booking.objects.filter(
                room=room,
                date=date,
                start_hour=start_hour,
            )
            if overlapping.exists():
                messages.error(request, 'ห้องถูกจองในช่วงเวลานี้แล้ว')
                return render(request, 'bookings/booking_form.html', context)

            hours = end_hour - start_hour
            Booking.objects.create(
                room=room,
                customer_name=customer_name,
                date=date,
                start_hour=start_hour,
                end_hour=end_hour,
                note=request.POST.get('note', ''),
                total_price=room.price_per_hour + hours,
            )
        messages.success(request, 'จองห้องสำเร็จ')
        return redirect('booking_list')

    return render(request, 'bookings/booking_form.html', context)


def booking_list(request):
    context = {'bookings': Booking.objects.select_related('room').order_by('date', 'start_hour')}
    return render(request, 'bookings/booking_list.html', context)
