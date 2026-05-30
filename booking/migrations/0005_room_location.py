from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('booking', '0004_alter_room_available_days'),
    ]

    operations = [
        migrations.AddField(
            model_name='room',
            name='location',
            field=models.CharField(
                blank=True, default='',
                help_text='Contoh: Lantai 2, Gedung A, Jl. Kampus No.1',
                max_length=200,
                verbose_name='Lokasi'
            ),
        ),
    ]
