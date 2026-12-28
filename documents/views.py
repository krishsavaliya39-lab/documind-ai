from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render, redirect
from django.views.decorators.http import require_POST
from .forms import DocumentForm
from .models import Document
from .services import process_document

@login_required
def upload(request):
    form = DocumentForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        document = form.save(commit=False)
        document.owner = request.user
        document.save()
        process_document(document)
        return redirect('upload')
    documents = Document.objects.filter(owner=request.user)
    return render(request, 'documents/upload.html',
                  {'form': form, 'documents': documents})

@login_required
@require_POST
def delete(request, pk):
    document = get_object_or_404(Document, pk=pk, owner=request.user)
    document.file.delete(save=False)
    document.delete()
    return redirect('upload')
