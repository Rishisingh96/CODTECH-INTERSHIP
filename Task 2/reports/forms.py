from django import forms


class DataFileUploadForm(forms.Form):
    """Form for uploading data files"""
    file = forms.FileField(
        label='Upload Data File',
        help_text='Supported formats: CSV, Excel (.xlsx, .xls)',
        widget=forms.FileInput(attrs={
            'class': 'form-control',
            'accept': '.csv,.xlsx,.xls'
        })
    )
    report_title = forms.CharField(
        max_length=255,
        required=False,
        initial='Data Analysis Report',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter report title (optional)'
        })
    )

