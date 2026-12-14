from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("social", "0002_studybuddyactivity")]

    operations = [
        migrations.CreateModel(
            name="StudyBuddyVisit",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("viewed_at", models.DateTimeField(auto_now=True)),
                ("user", models.OneToOneField(on_delete=models.deletion.CASCADE, related_name="study_buddy_visit", to=settings.AUTH_USER_MODEL)),
            ],
        ),
    ]
