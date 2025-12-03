from django.db import models
from django.utils import timezone


class DataFile(models.Model):
    """Model to store uploaded data files"""
    file = models.FileField(upload_to='data_files/')
    filename = models.CharField(max_length=255)
    uploaded_at = models.DateTimeField(default=timezone.now)
    file_type = models.CharField(max_length=50, blank=True)
    
    class Meta:
        ordering = ['-uploaded_at']
    
    def __str__(self):
        return self.filename


class GeneratedReport(models.Model):
    """Model to store generated PDF reports"""
    data_file = models.ForeignKey(DataFile, on_delete=models.CASCADE, related_name='reports')
    pdf_file = models.FileField(upload_to='reports/')
    generated_at = models.DateTimeField(default=timezone.now)
    report_title = models.CharField(max_length=255, default='Data Analysis Report')
    
    class Meta:
        ordering = ['-generated_at']
    
    def __str__(self):
        return f"{self.report_title} - {self.generated_at.strftime('%Y-%m-%d %H:%M')}"
