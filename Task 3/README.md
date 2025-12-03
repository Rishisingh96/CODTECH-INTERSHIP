# Django Chatbot Project

A modern, interactive chatbot application built with Django, NLTK, and scikit-learn.

## Features

- 🤖 Intelligent chatbot using NLTK and scikit-learn for natural language processing
- 💬 Real-time chat interface with beautiful UI
- 💾 Conversation history stored in database
- 🎨 Modern, responsive design
- 🔒 Secure with CSRF protection

## Installation

1. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a superuser** (optional, for admin access):
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

6. **Access the application**:
   - Chat interface: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Project Structure

```
Task 3/
├── chatbot/              # Main chatbot app
│   ├── models.py        # Database models (Conversation, Message)
│   ├── views.py         # View functions
│   ├── urls.py          # URL routing
│   ├── admin.py         # Admin configuration
│   ├── chatbot_logic.py # Chatbot AI logic
│   └── templates/       # HTML templates
├── chatbot_project/     # Django project settings
│   ├── settings.py      # Project settings
│   └── urls.py          # Main URL configuration
├── static/              # Static files (CSS, JS)
├── manage.py            # Django management script
└── requirements.txt     # Python dependencies
```

## Usage

1. Start the server and navigate to the homepage
2. Type your message in the input field
3. Press Enter or click Send
4. The chatbot will respond based on its knowledge base and NLP algorithms

## Chatbot Capabilities

The chatbot can:
- Respond to greetings and farewells
- Answer questions from its knowledge base
- Use TF-IDF and cosine similarity for intelligent matching
- Handle various topics including Python, Django, and general questions

## Technologies Used

- **Django 4.2.7**: Web framework
- **NLTK 3.8.1**: Natural language processing
- **scikit-learn 1.3.2**: Machine learning for text similarity
- **NumPy 1.24.3**: Numerical computing

## Database Models

- **Conversation**: Stores chat sessions with unique session IDs
- **Message**: Stores individual messages (user and bot) linked to conversations

## Development

To extend the chatbot's knowledge base, edit the `KNOWLEDGE_BASE` dictionary in `chatbot/chatbot_logic.py`.

## License

This project is for educational purposes.

