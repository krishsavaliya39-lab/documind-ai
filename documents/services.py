from pathlib import Path
import pymupdf
from docx import Document as DocxFile
from openpyxl import load_workbook
from pptx import Presentation
from chat.llm import read_image
from .models import DocumentChunk

def extract_pages(path):
    ext = Path(path).suffix.lower()
    if ext == '.pdf':
        with pymupdf.open(path) as pdf:
            return [(i, p.get_text()) for i, p in enumerate(pdf, start=1)]
    if ext == '.docx':
        return [(None, '\n'.join(p.text for p in DocxFile(path).paragraphs))]
    if ext == '.pptx':
        return [(i, '\n'.join(s.text_frame.text for s in slide.shapes if s.has_text_frame))
                for i, slide in enumerate(Presentation(path).slides, start=1)]
    if ext == '.xlsx':
        book = load_workbook(path, read_only=True, data_only=True)
        rows = [' | '.join(str(v) for v in r if v is not None)
                for sheet in book for r in sheet.iter_rows(values_only=True)]
        book.close()
        return [(None, '\n'.join(rows))]
    if ext in ('.png', '.jpg', '.jpeg', '.webp'):
        return [(None, read_image(path))]
    return [(None, Path(path).read_text(encoding='utf-8', errors='ignore'))]

def process_document(document):
    try:
        chunks = []
        for page, text in extract_pages(document.file.path):
            text = ' '.join(text.split())
            for start in range(0, len(text), 800):
                chunks.append(DocumentChunk(document=document, page=page, text=text[start:start + 1000]))
        DocumentChunk.objects.bulk_create(chunks)
        document.status = 'processed' if chunks else 'no text'
    except Exception as error:
        print('Processing error:', error)
        document.status = 'failed'
    document.save()
