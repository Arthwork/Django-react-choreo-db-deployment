from django.shortcuts import render
# added
from django.contrib.auth.models import User
from rest_framework import generics
from .serializers import UserSerializer, NoteSerializer
from rest_framework.permissions import IsAuthenticated, AllowAny
#
from .models import Note
#
'''
from django.db.models import Count
from rest_framework.decorators import api_view
from rest_framework.response import Response '''

''' views.py we're going to write a simple 
view that allows us to create a new user 
so we have the serializer but
22:45
we still need 
the view or the path to make this user'''

# Create your views here.


'''what we're doing here is we're
24:13
here's a list of all of the different objects that we're going to be looking at 
when we're creating a new one
to make sure we don't create a user that already exists 

CONNECTING OUR AUTH ROUTES:
this is the serializer class which tells this view
what kind of data we need to accept to make a new user 
so in this case a username and a password and then the
permission class specifies who can actually call this in this case we're going to allow anyone even if they're
not authenticated to use this view to create a new user okay'''
# TEST VEIW FOR NOTESERIALIZER
class NoteListCreate(generics.ListCreateAPIView):
    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Note.objects.filter(author=user)

    def perform_create(self, serializer):
        if serializer.is_valid():
            serializer.save(author=self.request.user)
        else:
            print(serializer.errors)

class NoteDelete(generics.DestroyAPIView):
    serializer_class = NoteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Note.objects.filter(author=user)
    


class CreateUserView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]

 
# ----------------
'''
@api_view(["GET"])
def event_analytics(request, event_id):
    event = Event.objects.get(id=event_id)

    rsvp_count = RSVP.objects.filter(event=event).count()
    attended_count = Attendance.objects.filter(event=event).count()

    # Example trend: RSVPs per day
    trend = (RSVP.objects
             .filter(event=event)
             .extra({'day': "date(created_at)"})
             .values('day')
             .annotate(count=Count('id'))
             .order_by('day'))

    return Response({
        "event_id": event.id,
        "title": event.title,
        "rsvp_count": rsvp_count,
        "attended_count": attended_count,
        "trend": trend
    }) '''
