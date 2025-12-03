"""
Standalone script for automated report generation
This script can be run independently to generate PDF reports from data files
"""
import sys
import os
from pathlib import Path

# Add the project directory to Python path
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'report_generator.settings')

import django
django.setup()

from reports.utils import analyze_data, generate_pdf_report


def generate_report_from_file(file_path, report_title="Data Analysis Report"):
    """
    Generate a PDF report from a data file
    
    Args:
        file_path (str): Path to the data file (CSV or Excel)
        report_title (str): Title for the report
    
    Returns:
        str: Path to the generated PDF file
    """
    try:
        # Check if file exists
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
        
        print(f"Analyzing data from: {file_path}")
        
        # Analyze the data
        analysis_results = analyze_data(file_path)
        
        print(f"Analysis complete. Found {analysis_results['total_records']} records and {analysis_results['total_columns']} columns.")
        print(f"Generating PDF report...")
        
        # Generate PDF report
        filename = os.path.basename(file_path)
        pdf_relative_path = generate_pdf_report(analysis_results, report_title, filename)
        
        # Get absolute path
        from django.conf import settings
        pdf_absolute_path = os.path.join(settings.MEDIA_ROOT, pdf_relative_path)
        
        print(f"✓ Report generated successfully!")
        print(f"  PDF location: {pdf_absolute_path}")
        
        return pdf_absolute_path
        
    except Exception as e:
        print(f"Error: {str(e)}")
        return None


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python standalone_report_generator.py <file_path> [report_title]")
        print("\nExample:")
        print("  python standalone_report_generator.py sample_data/sample_sales_data.csv")
        print("  python standalone_report_generator.py sample_data/sample_sales_data.csv 'Sales Report 2025'")
        sys.exit(1)
    
    file_path = sys.argv[1]
    report_title = sys.argv[2] if len(sys.argv) > 2 else "Data Analysis Report"
    
    generate_report_from_file(file_path, report_title)

