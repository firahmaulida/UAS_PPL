from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from booking import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('rooms/', views.room_list, name='room_list'),
    path('book/<int:room_id>/', views.book_room, name='book_room'),
    path('booking/success/', views.booking_success, name='booking_success'),
    path('cek-booking/', views.cek_booking, name='cek_booking'),

    path('api/rooms/', views.room_api_list),
    path('api/rooms/<int:pk>/', views.room_api_detail),


    # Admin Dashboard Custom
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('dashboard/update/<int:booking_id>/', views.update_booking_status, name='update_booking_status'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
