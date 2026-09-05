from django.db import migrations, models


def set_initial_positions(apps, schema_editor):
    BookImage = apps.get_model('library', 'BookImage')
    for book_id in BookImage.objects.values_list('book_id', flat=True).distinct():
        images = BookImage.objects.filter(book_id=book_id).order_by('created_at', 'id')
        for position, image in enumerate(images):
            image.position = position
            image.save(update_fields=['position'])


class Migration(migrations.Migration):

    dependencies = [
        ('library', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='bookimage',
            name='position',
            field=models.PositiveIntegerField(default=0),
        ),
        migrations.RunPython(set_initial_positions, migrations.RunPython.noop),
    ]