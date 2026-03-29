from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

# Create your models here.

class ChaiVariety(models.Model):
    CHAI_TYPE_CHOICE = [
        ('ML' , 'MASALA'),      # here enums are used because for user restriction 
        ('GR' , 'GINGER'),      # enums are used to define fixed choice
        ('KL' , 'KIWI'),
        ('PL' , 'PLAIN'),
        ('EL' , 'ELACHI'),
        ]
    name = models.CharField(max_length = 100)
    image = models.ImageField(upload_to = 'chais/')
    date_added = models.DateTimeField(default = timezone.now)
    type = models.CharField(max_length = 2,choices=CHAI_TYPE_CHOICE )
    description = models.TextField(default='')
    price = models.TextField(default="")

    def __str__(self):
        return self.name   # this method defines how a oject is displayed as a string on web


# one to many 

class Chai_review(models.Model):
     chai = models.ForeignKey(ChaiVariety, on_delete=models.CASCADE, related_name ='reviews')
     user = models.ForeignKey(User , on_delete=models.CASCADE)
     rating = models.IntegerField()
     comment = models.TextField()
     date_added = models.DateTimeField(default=timezone.now)

     def __str__(self):
         return f'{self.user.username} review for {self.chai.name}'


## Many to many 

class Store(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    chai_varieties =models.ManyToManyField(ChaiVariety,related_name='stores')

    def __str__(self):
        return self.name
    

## one to one 

class ChaiCertificate(models.Model):
    chai = models.OneToOneField(ChaiVariety, on_delete=models.CASCADE,related_name='certificate') 
    certificate_number = models.CharField(max_length=100)
    issued_date = models.DateTimeField(default=timezone.now)
    valid_until = models.DateTimeField()   


def __str__(self):
    return f'Certificate for {self.chai.name}'


