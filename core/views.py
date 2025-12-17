from django.shortcuts import render

# Create your views here.
import google.generativeai as genai
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import ChatMessage
import uuid

genai.configure(api_key=settings.GEMINI_API_KEY)

@api_view(['POST'])
def chat(request):
    message = request.data.get('message')
    session_id = request.data.get('session_id', str(uuid.uuid4()))
    
    if not message:
        return Response(
            {'error': 'Message is required'}, 
            status=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(message)
        
        chat_message = ChatMessage.objects.create(
            session_id=session_id,
            message=message,
            response=response.text
        )
        
        return Response({
            'session_id': session_id,
            'message': message,
            'response': response.text,
            'created_at': chat_message.created_at
        })
    
    except Exception as e:
        return Response(
            {'error': str(e)}, 
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@api_view(['GET'])
def chat_history(request):
    session_id = request.query_params.get('session_id')
    
    if session_id:
        messages = ChatMessage.objects.filter(session_id=session_id)
    else:
        messages = ChatMessage.objects.all()[:50]
    
    data = [{
        'id': msg.id,
        'session_id': msg.session_id,
        'message': msg.message,
        'response': msg.response,
        'created_at': msg.created_at
    } for msg in messages]
    
    return Response(data)