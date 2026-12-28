# DocuMind AI
A Django web app that answers questions from your documents and shows the source.

## Features
- Login, upload and delete files (PDF, Word, PowerPoint, Excel, text, images)
- Semantic search with Sentence Transformers
- Answers using the Gemini API, plus an AI chatbot

## Run
1. python -m venv venv
2. venv\Scripts\activate
3. pip install -r requirements.txt
4. Create .env with GEMINI_API_KEY and DJANGO_SECRET_KEY
5. python manage.py migrate
6. python manage.py runserver
