from django.contrib import admin
from .models import DataFile, GeneratedReport


@admin.register(DataFile)
class DataFileAdmin(admin.ModelAdmin):
    list_display = ['filename', 'file_type', 'uploaded_at']
    list_filter = ['file_type', 'uploaded_at']
    search_fields = ['filename']


@admin.register(GeneratedReport)
class GeneratedReportAdmin(admin.ModelAdmin):
    list_display = ['report_title', 'data_file', 'generated_at']
    list_filter = ['generated_at']
    search_fields = ['report_title', 'data_file__filename']
    readonly_fields = ['generated_at']
