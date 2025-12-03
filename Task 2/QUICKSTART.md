# Quick Start Guide

## 1. Install Dependencies

```bash
pip install -r requirements.txt
```

## 2. Set Up Database

Run the setup script:
```bash
python setup.py
```

Or manually:
```bash
python manage.py makemigrations
python manage.py migrate
```

## 3. Create Media Directories (if not created by setup)

```bash
mkdir media\data_files
mkdir media\reports
```

## 4. Run the Server

```bash
python manage.py runserver
```

Open your browser and go to: **http://127.0.0.1:8000/**

## 5. Generate Your First Report

### Option A: Using Web Interface
1. Go to http://127.0.0.1:8000/
2. Click "Choose File" and select `sample_data/sample_sales_data.csv`
3. Click "Generate Report"
4. Download the generated PDF

### Option B: Using Standalone Script
```bash
python standalone_report_generator.py sample_data/sample_sales_data.csv
```

The PDF will be saved in `media/reports/` directory.

## Sample Data Files

- `sample_data/sample_sales_data.csv` - Sales data with 15 records
- `sample_data/employee_data.xlsx` - Employee data with 15 records

## Troubleshooting

### Module not found errors
```bash
pip install -r requirements.txt
```

### Database errors
```bash
python manage.py migrate
```

### Permission errors
Make sure the `media` directory has write permissions.

