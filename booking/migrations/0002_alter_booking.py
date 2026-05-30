from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ('booking', '0001_initial'),
    ]

    operations = [
        # Hapus field lama user (ForeignKey ke User)
        migrations.RemoveField(
            model_name='booking',
            name='user',
        ),
        # Tambah user_name
        migrations.AddField(
            model_name='booking',
            name='user_name',
            field=models.CharField(default='Tamu', max_length=100),
            preserve_default=False,
        ),
        # Tambah user_phone
        migrations.AddField(
            model_name='booking',
            name='user_phone',
            field=models.CharField(default='-', max_length=20),
            preserve_default=False,
        ),
    ]
