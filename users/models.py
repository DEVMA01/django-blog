
from django.db import models
from django.contrib.auth.models import User
from django.core.files.base import ContentFile
from io import BytesIO
from PIL import Image


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(default='default.jpg', upload_to='profile_pics')

    def __str__(self):
        return f'{self.user.username} Profile'

    def save(self, *args, **kwargs):
        if self.image and not self.image._committed:
            img = Image.open(self.image)

            if img.height > 300 or img.width > 300:
                output_size = (300, 300)
                img.thumbnail(output_size)

                image_format = img.format or 'JPEG'

                if image_format == 'JPEG':
                    img = img.convert('RGB')

                buffer = BytesIO()
                img.save(buffer, format=image_format)

                self.image.save(
                    self.image.name,
                    ContentFile(buffer.getvalue()),
                    save=False
                )

        super().save(*args, **kwargs)
