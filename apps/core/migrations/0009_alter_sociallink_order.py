from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0008_footersociallink_freelancerequest_hire_jobrequest_and_more'),
    ]

    operations = [
        migrations.AlterField(
            model_name='sociallink',
            name='order',
            field=models.PositiveIntegerField(default=0, verbose_name='ترتیب نمایش'),
        ),
    ]
