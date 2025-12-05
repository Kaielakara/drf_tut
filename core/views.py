from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Create your views here.
@api_view()
def index(request):
    people = {
        'Amanda' : {
            'age' : '24',
            'gender' : 'female'
    },
        'Timi' : {
            'age' : '25',
            'gender' : 'male'
        }
    }
        
    return Response(people)