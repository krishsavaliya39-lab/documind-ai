import mimetypes
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv(override=True)

def ask_gemini(contents):
    client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))
    model = os.getenv('GEMINI_MODEL', 'gemini-3.5-flash-lite')
    return client.models.generate_content(model=model, contents=contents).text

def read_image(path):
    with open(path, 'rb') as f:
        image = types.Part.from_bytes(data=f.read(), mime_type=mimetypes.guess_type(path)[0] or 'image/png')
    return ask_gemini([image, 'Write all text in this image, then describe the image.'])

def generate_answer(question, chunks, history):
    context = '\n\n'.join(f'[Page {c.page}] {c.text}' for c in chunks)
    past = '\n'.join(f"User: {h['q']}\nBot: {h['a']}" for h in history[-3:])
    answer = ask_gemini(
        'You are a helpful chatbot. If the context answers the question, answer from it. '
        'If it does not, start your reply with OUTSIDE: and answer from general knowledge. '
        'Use plain text.\n\n'
        f'Context:\n{context}\n\nEarlier chat:\n{past}\n\nQuestion: {question}')
    outside = answer.strip().startswith('OUTSIDE:')
    return answer.strip().removeprefix('OUTSIDE:').strip(), outside
