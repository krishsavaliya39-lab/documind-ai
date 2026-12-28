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

## Screenshots

### Ask your documents
<img width="600" alt="127 0 0 1_8000_ask__from=docs gemini=1" src="https://github.com/user-attachments/assets/2f479883-8a06-4cd1-afb4-c79a404743ae" />
### Documents
<img width="600" alt="127 0 0 1_8000_documents_" src="https://github.com/user-attachments/assets/570b70d3-2be7-4336-89d4-50617df9afcd" />
### Home
<img width="600" alt="127 0 0 1_8000_" src="https://github.com/user-attachments/assets/01e5f6f4-a673-4c04-a0b3-dde595336763" />
