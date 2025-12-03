import uuid
import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import ensure_csrf_cookie
from .models import Conversation, Message
from .chatbot_logic import chatbot


@ensure_csrf_cookie
def chat_view(request):
    """Render the main chat interface"""
    # Generate or get session ID
    session_id = request.session.get('session_id')
    if not session_id:
        session_id = str(uuid.uuid4())
        request.session['session_id'] = session_id
        
        # Create conversation in database
        Conversation.objects.get_or_create(session_id=session_id)
    
    return render(request, 'chatbot/chat.html')


@require_http_methods(["POST"])
def chat_api(request):
    """API endpoint for chat messages"""
    try:
        data = json.loads(request.body)
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return JsonResponse({
                'error': 'Message cannot be empty'
            }, status=400)
        
        # Get or create session
        session_id = request.session.get('session_id')
        if not session_id:
            session_id = str(uuid.uuid4())
            request.session['session_id'] = session_id
        
        # Get or create conversation
        conversation, created = Conversation.objects.get_or_create(session_id=session_id)
        
        # Save user message
        user_msg = Message.objects.create(
            conversation=conversation,
            text=user_message,
            is_user=True
        )
        
        # Get bot response
        bot_response = chatbot.get_response(user_message)
        
        # Save bot response
        bot_msg = Message.objects.create(
            conversation=conversation,
            text=bot_response,
            is_user=False
        )
        
        return JsonResponse({
            'response': bot_response,
            'user_message': user_message,
            'timestamp': user_msg.timestamp.isoformat()
        })
        
    except json.JSONDecodeError:
        return JsonResponse({
            'error': 'Invalid JSON format'
        }, status=400)
    except Exception as e:
        return JsonResponse({
            'error': f'An error occurred: {str(e)}'
        }, status=500)

