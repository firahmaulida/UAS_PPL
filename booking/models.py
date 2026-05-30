from django.db import models
from django.core.exceptions import ValidationError
from decimal import Decimal
import datetime


class Room(models.Model):
    name           = models.CharField(max_length=100)
    description    = models.TextField()
    capacity       = models.IntegerField()
    price_per_hour = models.DecimalField(max_digits=10, decimal_places=2)
    image          = models.ImageField(upload_to='room_images/', blank=True, null=True)
    location       = models.CharField(max_length=200, default='', blank=True, verbose_name='Lokasi', help_text='Contoh: Lantai 2, Gedung A, Jl. Kampus No.1')
    open_time      = models.TimeField(default=datetime.time(8, 0),  verbose_name='Jam Buka')
    close_time     = models.TimeField(default=datetime.time(21, 0), verbose_name='Jam Tutup')
    available_days = models.CharField(
        max_length=100,
        default='Senin,Selasa,Rabu,Kamis,Jumat,Sabtu',
        verbose_name='Hari Tersedia',
        help_text='Pisahkan dengan koma. Contoh: Senin,Selasa,Rabu,Kamis,Jumat,Sabtu'
    )

    def get_available_days_list(self):
        return [d.strip() for d in self.available_days.split(',')]

    def __str__(self):
        return self.name


class Booking(models.Model):
    STATUS_CHOICES = [
        ('PENDING',   'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('CANCELLED', 'Cancelled'),
    ]

    room        = models.ForeignKey(Room, on_delete=models.CASCADE)
    user_name   = models.CharField(max_length=100)
    user_phone  = models.CharField(max_length=20)
    date        = models.DateField()
    start_time  = models.TimeField()
    end_time    = models.TimeField()
    status      = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
    total_price = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def calculate_total(self):
        if self.start_time and self.end_time:
            start_dt = datetime.datetime.combine(datetime.date.today(), self.start_time)
            end_dt   = datetime.datetime.combine(datetime.date.today(), self.end_time)
            duration = Decimal(str((end_dt - start_dt).seconds / 3600))
            return (duration * self.room.price_per_hour).quantize(Decimal('0.01'))
        return Decimal('0')

    def clean(self):
        if self.start_time and self.end_time:
            if self.start_time >= self.end_time:
                raise ValidationError("Waktu mulai harus lebih awal dari waktu selesai.")

            if self.start_time < self.room.open_time:
                raise ValidationError(
                    f"Ruangan baru buka pukul {self.room.open_time.strftime('%H:%M')}. "
                    f"Silakan pilih jam mulai yang sesuai."
                )
            if self.end_time > self.room.close_time:
                raise ValidationError(
                    f"Ruangan tutup pukul {self.room.close_time.strftime('%H:%M')}. "
                    f"Silakan sesuaikan jam selesai."
                )

            HARI_ID = ['Senin','Selasa','Rabu','Kamis','Jumat','Sabtu','Minggu']
            day_name = HARI_ID[self.date.weekday()]
            if day_name not in self.room.get_available_days_list():
                tersedia = ', '.join(self.room.get_available_days_list())
                raise ValidationError(
                    f"Ruangan tidak tersedia pada hari {day_name}. "
                    f"Hari tersedia: {tersedia}."
                )

            overlap = Booking.objects.filter(
                room=self.room,
                date=self.date,
                start_time__lt=self.end_time,
                end_time__gt=self.start_time
            ).exclude(pk=self.pk).exclude(status='CANCELLED')

            if overlap.exists():
                raise ValidationError("Maaf, ruangan sudah dipesan pada jam tersebut. Silakan pilih waktu lain.")

    def save(self, *args, **kwargs):
        self.total_price = self.calculate_total()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user_name} - {self.room.name} ({self.date} | {self.status})"
