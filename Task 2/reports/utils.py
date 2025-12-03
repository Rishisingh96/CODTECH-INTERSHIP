import pandas as pd
import os
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from django.conf import settings
from datetime import datetime


def analyze_data(file_path):
    """
    Analyze data from uploaded file
    Returns dictionary with analysis results
    """
    try:
        # Read file based on extension
        file_ext = os.path.splitext(file_path)[1].lower()
        
        if file_ext == '.csv':
            df = pd.read_csv(file_path)
        elif file_ext in ['.xlsx', '.xls']:
            df = pd.read_excel(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_ext}")
        
        # Basic statistics
        analysis = {
            'file_path': file_path,
            'filename': os.path.basename(file_path),
            'shape': df.shape,
            'columns': df.columns.tolist(),
            'dtypes': df.dtypes.to_dict(),
            'null_counts': df.isnull().sum().to_dict(),
            'numeric_summary': {},
            'sample_data': df.head(10).to_dict('records') if len(df) > 0 else [],
        }
        
        # Get summary statistics for numeric columns
        numeric_cols = df.select_dtypes(include=['number']).columns
        if len(numeric_cols) > 0:
            analysis['numeric_summary'] = df[numeric_cols].describe().to_dict()
        
        # Additional insights
        analysis['total_records'] = len(df)
        analysis['total_columns'] = len(df.columns)
        analysis['memory_usage'] = f"{df.memory_usage(deep=True).sum() / 1024:.2f} KB"
        
        return analysis
        
    except Exception as e:
        raise Exception(f"Error analyzing data: {str(e)}")


def generate_pdf_report(analysis, report_title, filename):
    """
    Generate PDF report from analysis results using ReportLab
    """
    # Create reports directory if it doesn't exist
    reports_dir = os.path.join(settings.MEDIA_ROOT, 'reports')
    os.makedirs(reports_dir, exist_ok=True)
    
    # Generate PDF filename
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    pdf_filename = f"report_{timestamp}.pdf"
    pdf_path = os.path.join(reports_dir, pdf_filename)
    
    # Create PDF document
    doc = SimpleDocTemplate(pdf_path, pagesize=A4)
    story = []
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#34495e'),
        spaceAfter=12,
        spaceBefore=12
    )
    
    normal_style = styles['Normal']
    
    # Title
    story.append(Paragraph(report_title, title_style))
    story.append(Spacer(1, 0.2*inch))
    
    # Report Information
    story.append(Paragraph("Report Information", heading_style))
    info_data = [
        ['Generated Date:', datetime.now().strftime('%Y-%m-%d %H:%M:%S')],
        ['Source File:', filename],
        ['Total Records:', str(analysis['total_records'])],
        ['Total Columns:', str(analysis['total_columns'])],
        ['Memory Usage:', analysis['memory_usage']],
    ]
    
    info_table = Table(info_data, colWidths=[2*inch, 4*inch])
    info_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#ecf0f1')),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
        ('TOPPADDING', (0, 0), (-1, -1), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
    ]))
    story.append(info_table)
    story.append(Spacer(1, 0.3*inch))
    
    # Dataset Overview
    story.append(Paragraph("Dataset Overview", heading_style))
    story.append(Paragraph(f"<b>Dimensions:</b> {analysis['shape'][0]} rows × {analysis['shape'][1]} columns", normal_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Column Information
    story.append(Paragraph("Column Information", heading_style))
    column_data = [['Column Name', 'Data Type', 'Null Count']]
    for col in analysis['columns']:
        dtype = str(analysis['dtypes'].get(col, 'Unknown'))
        null_count = analysis['null_counts'].get(col, 0)
        column_data.append([col, dtype, str(null_count)])
    
    col_table = Table(column_data, colWidths=[2.5*inch, 2*inch, 1.5*inch])
    col_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498db')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
    ]))
    story.append(col_table)
    story.append(Spacer(1, 0.3*inch))
    
    # Statistical Summary (if numeric columns exist)
    if analysis['numeric_summary']:
        story.append(Paragraph("Statistical Summary", heading_style))
        
        for col_name, stats in analysis['numeric_summary'].items():
            story.append(Paragraph(f"<b>{col_name}</b>", normal_style))
            stats_data = [['Statistic', 'Value']]
            for stat_name, stat_value in stats.items():
                if pd.notna(stat_value):
                    stats_data.append([stat_name.capitalize(), f"{stat_value:.2f}"])
            
            stats_table = Table(stats_data, colWidths=[2*inch, 2*inch])
            stats_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#27ae60')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 11),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
                ('BACKGROUND', (0, 1), (-1, -1), colors.white),
                ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ]))
            story.append(stats_table)
            story.append(Spacer(1, 0.2*inch))
    
    # Sample Data
    if analysis['sample_data']:
        story.append(PageBreak())
        story.append(Paragraph("Sample Data (First 10 Rows)", heading_style))
        
        # Prepare table data
        sample_cols = analysis['columns'][:10]  # Limit columns for display
        sample_data = [sample_cols]  # Header row
        
        for row in analysis['sample_data'][:10]:
            sample_row = []
            for col in sample_cols:
                value = row.get(col, '')
                # Convert to string and truncate if too long
                str_value = str(value)
                if len(str_value) > 30:
                    str_value = str_value[:27] + '...'
                sample_row.append(str_value)
            sample_data.append(sample_row)
        
        sample_table = Table(sample_data, colWidths=[1.2*inch] * len(sample_cols))
        sample_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#e74c3c')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 9),
            ('FONTSIZE', (0, 1), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 10),
            ('BACKGROUND', (0, 1), (-1, -1), colors.white),
            ('GRID', (0, 0), (-1, -1), 1, colors.grey),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f8f9fa')]),
        ]))
        story.append(sample_table)
    
    # Footer
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph("--- End of Report ---", ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        alignment=TA_CENTER,
        textColor=colors.grey
    )))
    
    # Build PDF
    doc.build(story)
    
    # Return relative path for saving in model (relative to MEDIA_ROOT)
    return f"reports/{pdf_filename}"

