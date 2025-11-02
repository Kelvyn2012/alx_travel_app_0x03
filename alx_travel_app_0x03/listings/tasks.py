from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings


@shared_task
def send_payment_confirmation_email(user_email):
    send_mail(
        'Payment Confirmation',
        'Your payment has been successfully completed.',
        'from@example.com',
        [user_email],
        fail_silently=False,
    )
@shared_task
def send_booking_confirmation_email(user_email, booking_details):
    subject = 'Booking Confirmation'
    message = f'Thank you for your booking!\n\nDetails:\n{booking_details}'
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [user_email],
        fail_silently=False,
    )