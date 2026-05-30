from django.contrib import admin
from .models import Room, Booking


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'capacity', 'price_per_hour', 'open_time', 'close_time', 'available_days')
    fieldsets = (
        ('Informasi Ruangan', {
            'fields': ('name', 'description', 'capacity', 'price_per_hour', 'image', 'location')
        }),
        ('Jam Operasional & Ketersediaan', {
            'fields': ('open_time', 'close_time', 'available_days'),
            'description': 'Hari Tersedia: pisahkan dengan koma tanpa spasi. Contoh: Senin,Selasa,Rabu,Kamis,Jumat,Sabtu'
        }),
    )


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display    = ('user_name', 'user_phone', 'room', 'date', 'start_time', 'end_time', 'status', 'total_price')
    list_editable   = ('status',)
    list_filter     = ('status', 'date', 'room')
    search_fields   = ('user_name', 'user_phone')
    ordering        = ('-date', '-start_time')
    readonly_fields = ('total_price',)
