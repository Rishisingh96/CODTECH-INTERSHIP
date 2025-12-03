# Automated Report Generator

A Django-based web application that reads data from files (CSV/Excel), analyzes it, and generates professional PDF reports using ReportLab.

## Features

- 📤 Upload CSV or Excel files (.csv, .xlsx, .xls)
- 📊 Automatic data analysis and statistics generation
- 📄 Professional PDF report generation with ReportLab
- 📈 Statistical summaries for numeric columns
- 🎨 Modern, responsive web interface
- 📋 View and download generated reports
- 📚 Report history tracking

## Technology Stack

- **Backend**: Django 5.2.4
- **PDF Generation**: ReportLab 4.0.7
- **Data Analysis**: Pandas 2.1.3
- **Excel Support**: OpenPyXL 3.1.2

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd "G:\Intrenship\Python\Project\Task 2"
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run database migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create sample Excel file (optional):**
   ```bash
   python create_sample_excel.py
   ```

5. **Create a superuser (optional, for admin access):**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server:**
   ```bash
   python manage.py runserver
   ```

7. **Access the application:**
   - Main application: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Usage

### Generating a Report

#### Using Web Interface:
1. **Navigate to the home page** (http://127.0.0.1:8000/)
2. **Upload a data file:**
   - Click "Choose File" and select a CSV or Excel file
   - Optionally enter a custom report title
   - Click "Generate Report"

3. **View the report:**
   - After generation, you'll be redirected to the report detail page
   - Click "Download PDF Report" to view or download the PDF

#### Using Standalone Script:
You can also generate reports directly from the command line:
```bash
python standalone_report_generator.py sample_data/sample_sales_data.csv "My Custom Report Title"
```
The PDF will be saved in the `media/reports/` directory.

### Sample Data Files

Sample data files are provided in the `sample_data/` directory:
- `sample_sales_data.csv` - Sales data with products, prices, quantities, and regions
- `employee_data.xlsx` - Employee data with departments, salaries, and performance metrics

## Project Structure

```
Task 2/
├── manage.py
├── requirements.txt
├── README.md
├── create_sample_excel.py
├── report_generator/          # Django project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── reports/                   # Main application
│   ├── models.py             # Data models
│   ├── views.py              # View functions
│   ├── forms.py              # Form definitions
│   ├── utils.py              # Data analysis & PDF generation
│   ├── admin.py              # Admin configuration
│   ├── urls.py               # URL routing
│   └── templates/
│       └── reports/          # HTML templates
│           ├── base.html
│           ├── home.html
│           ├── report_detail.html
│           └── report_list.html
├── media/                    # Uploaded files and generated reports
│   ├── data_files/
│   └── reports/
├── sample_data/              # Sample data files
│   ├── sample_sales_data.csv
│   └── employee_data.xlsx
└── db.sqlite3                # SQLite database (created after migrations)
```

## Report Features

The generated PDF reports include:

- **Report Information**: Generation date, source file, dataset dimensions
- **Dataset Overview**: Total records, columns, memory usage
- **Column Information**: Column names, data types, null counts
- **Statistical Summary**: For numeric columns (mean, median, std, min, max, quartiles)
- **Sample Data**: First 10 rows of the dataset

## Supported File Formats

- **CSV** (.csv) - Comma-separated values
- **Excel** (.xlsx, .xls) - Microsoft Excel formats

## API Endpoints

- `/` - Home page with file upload form
- `/reports/` - List all generated reports
- `/reports/<id>/` - View and download a specific report

## Development

### Running Tests
```bash
python manage.py test
```

### Admin Access
Create a superuser and access the admin panel at `/admin/` to:
- View uploaded data files
- Manage generated reports
- Monitor application data

## Requirements

- Python 3.8+
- Django 4.2+
- ReportLab 4.0+
- Pandas 2.0+
- OpenPyXL 3.0+

## License

This project is created for educational purposes.

## Author

Created for Task 2 - Automated Report Generation

