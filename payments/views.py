from django.contrib import messages
from django.db import transaction
from django.shortcuts import redirect
from django.views.generic import DetailView
from bookings.models import Booking
from .models import Payment


class BookingPayView(DetailView):
    model = Booking
    template_name = 'payments/pay.html'
    context_object_name = 'booking'

    def post(self, request, *args, **kwargs):
        with transaction.atomic():
            booking = Booking.objects.select_for_update().get(pk=kwargs['pk'])

            if booking.is_paid:
                return redirect('booking_list')

            booking.is_paid = True
            booking.save()

            Payment.objects.create(
                booking=booking,
                amount=request.POST.get('amount'),
            )
        messages.success(request, 'ชำระเงินสำเร็จ')
        return redirect('booking_list')
