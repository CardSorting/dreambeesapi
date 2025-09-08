#!/usr/bin/env python3
"""
PostgreSQL setup script for DreamBees API
"""
import os
import sys
import psycopg2
from psycopg2 import sql
import django
from django.conf import settings

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dreambees_api.settings')
django.setup()

def test_postgres_connection():
    """Test PostgreSQL connection"""
    print("Testing PostgreSQL connection...")
    
    try:
        # Try to connect to PostgreSQL server
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            user='postgres',
            password='63dc28340a274244a92ed6c148498adb',
            database='postgres'  # Connect to default database first
        )
        conn.close()
        print("✅ PostgreSQL server connection successful")
        return True
    except psycopg2.OperationalError as e:
        print(f"❌ PostgreSQL connection failed: {e}")
        print("\nPlease ensure PostgreSQL is installed and running:")
        print("1. Install PostgreSQL with administrator rights")
        print("2. Start the PostgreSQL service")
        print("3. Verify the connection details")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def create_database():
    """Create the dreambees database"""
    print("\nCreating dreambees database...")
    
    try:
        # Connect to PostgreSQL server
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            user='postgres',
            password='63dc28340a274244a92ed6c148498adb',
            database='postgres'
        )
        conn.autocommit = True
        cursor = conn.cursor()
        
        # Check if database exists
        cursor.execute(
            "SELECT 1 FROM pg_database WHERE datname = %s",
            ('dreambees',)
        )
        
        if cursor.fetchone():
            print("✅ Database 'dreambees' already exists")
        else:
            # Create database
            cursor.execute(
                sql.SQL("CREATE DATABASE {}").format(
                    sql.Identifier('dreambees')
                )
            )
            print("✅ Database 'dreambees' created successfully")
        
        cursor.close()
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Error creating database: {e}")
        return False

def test_database_connection():
    """Test connection to the dreambees database"""
    print("\nTesting dreambees database connection...")
    
    try:
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            user='postgres',
            password='63dc28340a274244a92ed6c148498adb',
            database='dreambees'
        )
        
        cursor = conn.cursor()
        cursor.execute("SELECT version();")
        version = cursor.fetchone()[0]
        print(f"✅ Connected to PostgreSQL: {version}")
        
        cursor.close()
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Error connecting to dreambees database: {e}")
        return False

def update_django_settings():
    """Update Django settings for PostgreSQL"""
    print("\nUpdating Django settings for PostgreSQL...")
    
    settings_file = 'dreambees_api/settings.py'
    
    try:
        # Read current settings
        with open(settings_file, 'r') as f:
            content = f.read()
        
        # Replace SQLite configuration with PostgreSQL
        old_db_config = '''# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}'''
        
        new_db_config = '''# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'dreambees',
        'USER': 'postgres',
        'PASSWORD': 'dreambees123',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}'''
        
        if old_db_config in content:
            content = content.replace(old_db_config, new_db_config)
            
            # Write updated settings
            with open(settings_file, 'w') as f:
                f.write(content)
            
            print("✅ Django settings updated for PostgreSQL")
            return True
        else:
            print("⚠️  Database configuration not found in settings.py")
            print("Please manually update the DATABASES setting")
            return False
            
    except Exception as e:
        print(f"❌ Error updating Django settings: {e}")
        return False

def run_migrations():
    """Run Django migrations"""
    print("\nRunning Django migrations...")
    
    try:
        from django.core.management import execute_from_command_line
        
        # Run migrations
        execute_from_command_line(['manage.py', 'migrate'])
        print("✅ Django migrations completed successfully")
        return True
        
    except Exception as e:
        print(f"❌ Error running migrations: {e}")
        return False

def test_django_connection():
    """Test Django database connection"""
    print("\nTesting Django database connection...")
    
    try:
        from django.db import connection
        
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            result = cursor.fetchone()
            if result[0] == 1:
                print("✅ Django database connection successful")
                return True
            else:
                print("❌ Django database connection failed")
                return False
                
    except Exception as e:
        print(f"❌ Django database connection error: {e}")
        return False

def main():
    """Main setup function"""
    print("DreamBees API - PostgreSQL Setup")
    print("=" * 40)
    
    steps = [
        ("Test PostgreSQL Connection", test_postgres_connection),
        ("Create Database", create_database),
        ("Test Database Connection", test_database_connection),
        ("Update Django Settings", update_django_settings),
        ("Run Migrations", run_migrations),
        ("Test Django Connection", test_django_connection),
    ]
    
    results = []
    for step_name, step_func in steps:
        try:
            result = step_func()
            results.append((step_name, result))
            if not result:
                print(f"\n❌ Setup failed at: {step_name}")
                print("Please fix the issue and run the script again.")
                break
        except Exception as e:
            print(f"❌ {step_name} failed with exception: {e}")
            results.append((step_name, False))
            break
    
    # Summary
    print("\n" + "=" * 40)
    print("SETUP SUMMARY")
    print("=" * 40)
    
    passed = 0
    for step_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{step_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nPassed: {passed}/{len(results)} steps")
    
    if passed == len(results):
        print("\n🎉 PostgreSQL setup completed successfully!")
        print("\nYour DreamBees API is now using PostgreSQL!")
        print("You can start the API with: python manage.py runserver")
    else:
        print(f"\n⚠️  {len(results) - passed} step(s) failed.")
        print("Please check the error messages above and try again.")

if __name__ == "__main__":
    main()
