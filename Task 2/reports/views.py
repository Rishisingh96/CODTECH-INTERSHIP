from django.shortcuts import render, redirect, get_object_or_404
from django.http import FileResponse, HttpResponse, Http404
from django.contrib import messages
from django.conf import settings
from .forms import DataFileUploadForm
from .models import DataFile, GeneratedReport
from .utils import analyze_data, generate_pdf_report
import os


def home(request):
    """Home page with file upload form"""
    if request.method == 'POST':
        form = DataFileUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = request.FILES['file']
            report_title = form.cleaned_data.get('report_title', 'Data Analysis Report')
            
            # Save uploaded file
            data_file = DataFile.objects.create(
                file=uploaded_file,
                filename=uploaded_file.name,
                file_type=uploaded_file.name.split('.')[-1].lower()
            )
            
            try:
                # Analyze the data
                analysis_results = analyze_data(data_file.file.path)
                
                # Generate PDF report
                pdf_path = generate_pdf_report(analysis_results, report_title, data_file.filename)
                
                # Save report to database
                report = GeneratedReport.objects.create(
                    data_file=data_file,
                    pdf_file=pdf_path,
                    report_title=report_title
                )
                
                messages.success(request, f'Report generated successfully!')
                return redirect('report_detail', report_id=report.id)
                
            except Exception as e:
                messages.error(request, f'Error processing file: {str(e)}')
                data_file.delete()  # Clean up on error
                return redirect('home')
    else:
        form = DataFileUploadForm()
    
    # Get recent reports
    recent_reports = GeneratedReport.objects.all()[:5]
    
    return render(request, 'reports/home.html', {
        'form': form,
        'reports': recent_reports
    })


def report_detail(request, report_id):
    """View to display and download generated report"""
    report = get_object_or_404(GeneratedReport, id=report_id)
    
    if request.method == 'POST' and 'download' in request.POST:
        # Return PDF file for download
        pdf_path = report.pdf_file.path
        if os.path.exists(pdf_path):
            return FileResponse(
                open(pdf_path, 'rb'),
                as_attachment=True,
                filename=os.path.basename(pdf_path)
            )
        else:
            raise Http404("Report file not found")
    
    return render(request, 'reports/report_detail.html', {
        'report': report
    })


def report_list(request):
    """List all generated reports"""
    reports = GeneratedReport.objects.all()
    return render(request, 'reports/report_list.html', {
        'reports': reports
    })
