#!/usr/bin/env python3
"""
PostgreSQL Security Enhancement Script for DreamBees API
"""
import os
import sys
import secrets
import string
import psycopg2
from psycopg2 import sql
import django
from django.conf import settings

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dreambees_api.settings')
django.setup()

def generate_secure_password(length=32):
    """Generate a cryptographically secure password"""
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    return password

def create_secure_user():
    """Create a dedicated database user for the API"""
    print("Creating secure database user...")
    
    # Generate secure credentials
    api_username = 'dreambees_api'
    api_password = generate_secure_password()
    db_name = 'dreambees'
    
    print(f"Generated credentials:")
    print(f"  Username: {api_username}")
    print(f"  Password: {api_password}")
    print(f"  Database: {db_name}")
    
    try:
        # Connect as postgres superuser
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            user='postgres',
            password='63dc28340a274244a92ed6c148498adb',
            database='postgres'
        )
        conn.autocommit = True
        cursor = conn.cursor()
        
        # Check if user already exists
        cursor.execute(
            "SELECT 1 FROM pg_roles WHERE rolname = %s",
            (api_username,)
        )
        
        if cursor.fetchone():
            print(f"✅ User '{api_username}' already exists")
            # Update password
            cursor.execute(
                sql.SQL("ALTER USER {} WITH PASSWORD %s").format(
                    sql.Identifier(api_username)
                ),
                (api_password,)
            )
            print(f"✅ Password updated for user '{api_username}'")
        else:
            # Create new user
            cursor.execute(
                sql.SQL("CREATE USER {} WITH PASSWORD %s").format(
                    sql.Identifier(api_username)
                ),
                (api_password,)
            )
            print(f"✅ User '{api_username}' created successfully")
        
        # Grant necessary permissions
        cursor.execute(
            sql.SQL("GRANT CONNECT ON DATABASE {} TO {}").format(
                sql.Identifier(db_name),
                sql.Identifier(api_username)
            )
        )
        
        cursor.execute(
            sql.SQL("GRANT USAGE ON SCHEMA public TO {}").format(
                sql.Identifier(api_username)
            )
        )
        
        cursor.execute(
            sql.SQL("GRANT CREATE ON SCHEMA public TO {}").format(
                sql.Identifier(api_username)
            )
        )
        
        # Grant permissions on existing tables
        cursor.execute(
            sql.SQL("GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO {}").format(
                sql.Identifier(api_username)
            )
        )
        
        # Grant permissions on sequences
        cursor.execute(
            sql.SQL("GRANT USAGE, SELECT ON ALL SEQUENCES IN SCHEMA public TO {}").format(
                sql.Identifier(api_username)
            )
        )
        
        # Set default privileges for future tables
        cursor.execute(
            sql.SQL("ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO {}").format(
                sql.Identifier(api_username)
            )
        )
        
        cursor.execute(
            sql.SQL("ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT USAGE, SELECT ON SEQUENCES TO {}").format(
                sql.Identifier(api_username)
            )
        )
        
        print(f"✅ Permissions granted to user '{api_username}'")
        
        cursor.close()
        conn.close()
        
        return api_username, api_password, db_name
        
    except Exception as e:
        print(f"❌ Error creating secure user: {e}")
        return None, None, None

def test_secure_connection(username, password, database):
    """Test connection with the new secure credentials"""
    print(f"\nTesting secure connection...")
    
    try:
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            user=username,
            password=password,
            database=database
        )
        
        cursor = conn.cursor()
        cursor.execute("SELECT current_user, current_database();")
        result = cursor.fetchone()
        
        print(f"✅ Secure connection successful")
        print(f"   Connected as: {result[0]}")
        print(f"   Database: {result[1]}")
        
        # Test basic operations
        cursor.execute("SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = 'public';")
        table_count = cursor.fetchone()[0]
        print(f"   Tables accessible: {table_count}")
        
        cursor.close()
        conn.close()
        
        return True
        
    except Exception as e:
        print(f"❌ Secure connection test failed: {e}")
        return False

def update_django_settings(username, password, database):
    """Update Django settings with secure credentials"""
    print(f"\nUpdating Django settings...")
    
    settings_file = 'dreambees_api/settings.py'
    
    try:
        # Read current settings
        with open(settings_file, 'r') as f:
            content = f.read()
        
        # Update database configuration
        old_config = f"""'NAME': config('DB_NAME', default='{database}'),
        'USER': config('DB_USER', default='postgres'),
        'PASSWORD': config('DB_PASSWORD', default='63dc28340a274244a92ed6c148498adb'),"""
        
        new_config = f"""'NAME': config('DB_NAME', default='{database}'),
        'USER': config('DB_USER', default='{username}'),
        'PASSWORD': config('DB_PASSWORD', default='{password}'),"""
        
        if old_config in content:
            content = content.replace(old_config, new_config)
            
            # Write updated settings
            with open(settings_file, 'w') as f:
                f.write(content)
            
            print("✅ Django settings updated with secure credentials")
            return True
        else:
            print("⚠️  Could not find database configuration to update")
            return False
            
    except Exception as e:
        print(f"❌ Error updating Django settings: {e}")
        return False

def create_env_file(username, password, database):
    """Create a secure .env file with the new credentials"""
    print(f"\nCreating secure .env file...")
    
    env_content = f"""# DreamBees API - Secure Configuration
# Generated automatically - Keep this file secure!

# Django Settings
SECRET_KEY={generate_secure_password(50)}
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1

# Database Configuration (PostgreSQL) - SECURE
DB_NAME={database}
DB_USER={username}
DB_PASSWORD={password}
DB_HOST=localhost
DB_PORT=5432

# Redis Configuration (for Celery)
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0

# Model paths
MODEL_PATH=../models/GALGen_pruned.safetensors
DIFFUSER_SCRIPT_PATH=../dreambees-diffuser/src/final_working_diffuser.py

# Image generation settings
MAX_IMAGE_SIZE=1024
MIN_IMAGE_SIZE=256
DEFAULT_IMAGE_SIZE=512
MAX_PROMPT_LENGTH=500
MAX_NEGATIVE_PROMPT_LENGTH=500
"""
    
    try:
        with open('.env', 'w') as f:
            f.write(env_content)
        
        print("✅ Secure .env file created")
        print("⚠️  IMPORTANT: Add .env to your .gitignore file!")
        return True
        
    except Exception as e:
        print(f"❌ Error creating .env file: {e}")
        return False

def test_django_connection():
    """Test Django connection with new credentials"""
    print(f"\nTesting Django connection...")
    
    try:
        from django.db import connection
        
        with connection.cursor() as cursor:
            cursor.execute("SELECT current_user, current_database();")
            result = cursor.fetchone()
            
            print(f"✅ Django connection successful")
            print(f"   Connected as: {result[0]}")
            print(f"   Database: {result[1]}")
            
            # Test model access
            cursor.execute("SELECT COUNT(*) FROM auth_user;")
            user_count = cursor.fetchone()[0]
            print(f"   Users in database: {user_count}")
            
        return True
        
    except Exception as e:
        print(f"❌ Django connection test failed: {e}")
        return False

def main():
    """Main security enhancement function"""
    print("DreamBees API - PostgreSQL Security Enhancement")
    print("=" * 50)
    
    # Step 1: Create secure user
    username, password, database = create_secure_user()
    if not username:
        print("❌ Failed to create secure user")
        return
    
    # Step 2: Test secure connection
    if not test_secure_connection(username, password, database):
        print("❌ Secure connection test failed")
        return
    
    # Step 3: Update Django settings
    if not update_django_settings(username, password, database):
        print("❌ Failed to update Django settings")
        return
    
    # Step 4: Create .env file
    if not create_env_file(username, password, database):
        print("❌ Failed to create .env file")
        return
    
    # Step 5: Test Django connection
    if not test_django_connection():
        print("❌ Django connection test failed")
        return
    
    # Summary
    print("\n" + "=" * 50)
    print("SECURITY ENHANCEMENT COMPLETE!")
    print("=" * 50)
    
    print(f"\n✅ Secure credentials created:")
    print(f"   Username: {username}")
    print(f"   Password: {password}")
    print(f"   Database: {database}")
    
    print(f"\n🔒 Security improvements:")
    print(f"   ✅ Dedicated API user created")
    print(f"   ✅ Strong password generated")
    print(f"   ✅ Minimal permissions granted")
    print(f"   ✅ Django settings updated")
    print(f"   ✅ .env file created")
    
    print(f"\n⚠️  IMPORTANT SECURITY NOTES:")
    print(f"   1. Keep the .env file secure and never commit it to version control")
    print(f"   2. Add .env to your .gitignore file")
    print(f"   3. The postgres superuser password should be changed")
    print(f"   4. Consider setting up SSL/TLS for production")
    print(f"   5. Regularly rotate the API user password")
    
    print(f"\n🚀 Your DreamBees API is now more secure!")

if __name__ == "__main__":
    main()
