from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Room',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('room_id', models.CharField(max_length=64, unique=True)),
                ('name', models.CharField(max_length=128)),
            ],
        ),
        migrations.CreateModel(
            name='Seat',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('seat_id', models.CharField(max_length=64)),
                ('roi_json', models.TextField(blank=True, default='')),
                ('room', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='seats', to='seats.room')),
            ],
            options={'unique_together': {('room', 'seat_id')}},
        ),
        migrations.CreateModel(
            name='SeatState',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('state', models.CharField(choices=[('EMPTY', 'EMPTY'), ('OCCUPIED', 'OCCUPIED'), ('SUSPECT', 'SUSPECT')], default='EMPTY', max_length=16)),
                ('last_changed', models.DateTimeField(auto_now=True)),
                ('last_seen_person_ts', models.DateTimeField(blank=True, null=True)),
                ('seat', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='state', to='seats.seat')),
            ],
        ),
        migrations.CreateModel(
            name='SeatEvent',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('prev_state', models.CharField(blank=True, default='', max_length=16)),
                ('new_state', models.CharField(max_length=16)),
                ('confidence', models.FloatField(default=0.0)),
                ('ts', models.DateTimeField(auto_now_add=True)),
                ('seat', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='events', to='seats.seat')),
            ],
            options={'indexes': [models.Index(fields=['ts'], name='seats_seatev_ts_idx')]},
        ),
    ]
