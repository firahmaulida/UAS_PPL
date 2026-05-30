from django.db import migrations, models
import datetime


class Migration(migrations.Migration):

    dependencies = [
        ('booking', '0002_alter_booking'),
    ]

    operations = [
        migrations.AddField(
            model_name='room',
            name='open_time',
            field=models.TimeField(default=datetime.time(8, 0), verbose_name='Jam Buka'),
        ),
        migrations.AddField(
            model_name='room',
            name='close_time',
            field=models.TimeField(default=datetime.time(21, 0), verbose_name='Jam Tutup'),
        ),
        migrations.AddField(
            model_name='room',
            name='available_days',
            field=models.CharField(
                default='Senin,Selasa,Rabu,Kamis,Jumat,Sabtu',
                max_length=100,
                verbose_name='Hari Tersedia',
                help_text='Pisahkan dengan koma.'
            ),
        ),
        migrations.AddField(
            model_name='booking',
            name='total_price',
            field=models.DecimalField(decimal_places=2, default=0, max_digits=12),
        ),
    ]
