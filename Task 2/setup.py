"""
Quick setup script to initialize the Django project
Run this script to set up the database and create necessary directories
"""
import os
import sys
import subprocess

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"\n{'='*60}")
    print(f"Step: {description}")
    print(f"Command: {command}")
    print(f"{'='*60}\n")
    
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
        return False
    else:
        print(result.stdout)
        return True

def main():
    print("="*60)
    print("Django Automated Report Generator - Setup")
    print("="*60)
    
    # Step 1: Create media directories
    print("\n1. Creating media directories...")
    os.makedirs("media/data_files", exist_ok=True)
    os.makedirs("media/reports", exist_ok=True)
    print("✓ Media directories created")
    
    # Step 2: Create migrations
    if not run_command("python manage.py makemigrations", "Creating database migrations"):
        print("Warning: Migration creation failed. You may need to run this manually.")
    
    # Step 3: Apply migrations
    if not run_command("python manage.py migrate", "Applying database migrations"):
        print("Error: Migration failed. Please check the error messages above.")
        return False
    
    print("\n" + "="*60)
    print("Setup completed successfully!")
    print("="*60)
    print("\nNext steps:")
    print("1. Create a superuser (optional): python manage.py createsuperuser")
    print("2. Run the server: python manage.py runserver")
    print("3. Open http://127.0.0.1:8000/ in your browser")
    print("\nTo generate a sample report:")
    print("  python standalone_report_generator.py sample_data/sample_sales_data.csv")
    print("="*60)
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)

