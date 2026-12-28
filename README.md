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

<img width="600" alt="127 0 0 1_8000_ask__from=docs gemini=1 (1)" src="https://github.com/user-attachments/assets/50cd0d21-0745-49da-98e1-23d8fcf82c67" />

### Documents

<img width="600" alt="127 0 0 1_8000_documents_ (1)" src="https://github.com/user-attachments/assets/12254b53-1d7f-4376-99cd-0bdad6a7fbb1" />

### Home

<img width="600" alt="Home page" src="https://github.com/user-attachments/assets/01e5f6f4-a673-4c04-a0b3-dde595336763" />
