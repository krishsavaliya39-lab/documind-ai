from django.contrib.auth.decorators import login_required
from django.http import FileResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.clickjacking import xframe_options_sameorigin
from documents.models import Document
from .llm import ask_gemini
from .services import search

def answer_question(user, question, selected):
    chunks = search(user, question, selected)
    context = '\n\n'.join(f'[{c.document.file.name[10:]}, page {c.page}] {c.text}' for c in chunks)
    reply = ask_gemini(
        'Reply in plain text in two parts separated by a line with only =====\n'
        'Part 1: answer using only the context and mention page numbers. '
        'If the context does not answer it, write only NOT_FOUND.\n'
        'Part 2: answer from your general knowledge.\n\n'
        f'Context:\n{context}\n\nQuestion: {question}')
    doc, _, general = reply.partition('=====')
    found = 'NOT_FOUND' not in doc
    pages = sorted({c.document.file.name[10:] + (f' p.{c.page}' if c.page else '') for c in chunks[:3]})
    return {'q': question, 'doc': doc.strip() if found else '',
            'pages': pages if found else [], 'general': general.strip()}

@login_required
def ask(request):
    documents = Document.objects.filter(owner=request.user)
    pk = request.GET.get('doc', '')
    selected = get_object_or_404(documents, pk=pk) if pk.isdigit() else None
    key, side_key = f'qa_{request.user.pk}_{pk}', f'gem_{request.user.pk}'
    history = request.session.get(key, [])
    side = request.session.get(side_key, [])
    error = ''
    hist_key = f'qhist_{request.user.pk}'
    if request.method == 'POST':
        question = request.POST.get('question', '').strip()
        try:
            if 'clear_history' in request.POST:
                request.session[hist_key] = []
            elif 'clear' in request.POST:
                request.session[key] = []
                request.session[side_key] = []
            elif question and request.POST.get('mode') == 'gemini':
                past = '\n'.join(f"User: {h['q']}\nBot: {h['a']}" for h in side[-3:])
                reply = ask_gemini(f'Reply in plain text.\n{past}\nUser: {question}')
                request.session[side_key] = side + [{'q': question, 'a': reply}]
            elif question:
                request.session[key] = [answer_question(request.user, question, selected)] + history
                request.session[hist_key] = [question] + request.session.get(hist_key, [])[:29]
            return redirect(request.get_full_path())
        except Exception as e:
            print('Chat error:', e)
            error = f'Could not get an answer: {str(e)[:200]}'
    toggle = request.GET.copy()
    if not toggle.pop('gemini', None):
        toggle['gemini'] = '1'
    return render(request, 'chat/ask.html', {
        'qhist': request.session.get(hist_key, []), 'documents': documents, 'selected': selected, 'history': history, 'side': side,
        'open': 'gemini' in request.GET, 'toggle': toggle.urlencode(), 'error': error})

@login_required
@xframe_options_sameorigin
def document_file(request, pk):
    document = get_object_or_404(Document, pk=pk, owner=request.user)
    return FileResponse(document.file.open('rb'), filename=document.file.name[10:])

