from django.conf import settings
from django.core.validators import FileExtensionValidator
from django.db import models

class Document(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    file = models.FileField(
        upload_to='documents/',
        validators=[FileExtensionValidator(['pdf','docx','pptx','xlsx','csv','txt','md','png','jpg','jpeg','webp'])],
    )
    status = models.CharField(max_length=20, default='uploaded')
    uploaded_at = models.DateTimeField(auto_now_add=True)

class DocumentChunk(models.Model):
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='chunks')
    page = models.PositiveIntegerField(null=True, blank=True)
    text = models.TextField()
    embedding = models.JSONField(null=True, blank=True)

