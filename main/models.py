from django.db import models
from django.utils import timezone
# Create your models here.

class Indexform(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    subject = models.CharField(max_length=100)
    message = models.TextField()
    contacted_at = models.DateTimeField(default=timezone.localtime)

    def __str__(self):
        return 'Indexform'
    
class Indeximage(models.Model):
    img1 = models.ImageField(upload_to='Indeximages/')
    img2 = models.ImageField(upload_to='Indeximages/')
    img3 = models.ImageField(upload_to='Indeximages/')
    img4 = models.ImageField(upload_to='Indeximages/')
    img5 = models.ImageField(upload_to='Indeximages/')
    img6 = models.ImageField(upload_to='Indeximages/')
    img7 = models.ImageField(upload_to='Indeximages/')
    img8 = models.ImageField(upload_to='Indeximages/')
    img9 = models.ImageField(upload_to='Indeximages/')
    img10 = models.ImageField(upload_to='Indeximages/')
    img11 = models.ImageField(upload_to='Indeximages/')
    img12 = models.ImageField(upload_to='Indeximages/')
    img13 = models.ImageField(upload_to='Indeximages/')
    img14 = models.ImageField(upload_to='Indeximages/')
    img15 = models.ImageField(upload_to='Indeximages/')
    img16 = models.ImageField(upload_to='Indeximages/')
    img17 = models.ImageField(upload_to='Indeximages/')
    img18 = models.ImageField(upload_to='Indeximages/')
    img19 = models.ImageField(upload_to='Indeximages/')
    img20 = models.ImageField(upload_to='Indeximages/')
    img21 = models.ImageField(upload_to='Indeximages/')
    img21 = models.ImageField(upload_to='Indeximages/')
    img23 = models.ImageField(upload_to='Indeximages/')
    img24 = models.ImageField(upload_to='Indeximages/')
    img25 = models.ImageField(upload_to='Indeximages/')
    img26 = models.ImageField(upload_to='Indeximages/')
    img27 = models.ImageField(upload_to='Indeximages/')

    def __str__(self):
        return 'Indeximages'