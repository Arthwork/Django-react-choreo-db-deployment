from django.db import models
#
from django.contrib.auth.models import User
#

'''Purpose: 
Creating Custom Models:
33:03
uses an OM an object relational mapping so what I'll do is I'll write out the model definition in Python and then jen
can automatically handle converting this into the correct database code so what we do here inside of models is we Define
the python version of our models which specify the type of fields we want to store on this model or in this data or
table whatever you want to refer to it as and then Jango automatically map it for us and add the corresponding table
rows Etc in our database'''


# Create your models here.

# TEST MODEL
class Note(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="notes")

    def __str__(self):
        return self.title

# example Arthur_User story

'''class Event(models.Model):
    title = models.CharField(max_length=200)
    date = models.DateField()

    def __str__(self):
        return self.title

class RSVP(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="rsvps")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

class Attendance(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="attendances")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    checked_in_at = models.DateTimeField(auto_now_add=True)
    '''