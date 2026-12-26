from django.db import migrations

ROOMS = [('ห้องกล้วยไม้', 200), ('ห้องราชพฤกษ์', 350), ('ห้องบัวหลวง', 500)]


def seed(apps, schema_editor):
    Room = apps.get_model('rooms', 'Room')
    for name, price in ROOMS:
        Room.objects.get_or_create(name=name, defaults={'price_per_hour': price})


class Migration(migrations.Migration):
    dependencies = [('rooms', '0001_initial')]
    operations = [migrations.RunPython(seed, migrations.RunPython.noop)]
