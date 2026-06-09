from django.db import models

# Create your models here.
class Category(models.Model):
    title=models.CharField(max_length=300)


    def __str__(self):
        return self.title

class GenderChoise(models.TextChoices):
    MALE=('Male','male')
    FEMALE=('Female','female')

class Animal(models.Model):
    cat_id=models.ForeignKey(Category,on_delete=models.SET_NULL,related_name='animals',blank=True,null=True)
    title=models.CharField(max_length=300)
    age=models.IntegerField()
    gender=models.CharField(max_length=10,choices=GenderChoise,default=GenderChoise.MALE)


