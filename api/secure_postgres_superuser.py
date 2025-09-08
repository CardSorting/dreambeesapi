#!/usr/bin/env python3
"""
Secure the PostgreSQL superuser (postgres) password
"""
import os
import sys
import secrets
import string
import psycopg2
from psycopg2 import sql

def generate_secure_password(length=32):
    """Generate a cryptographically secure password"""
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    return password

def change_postgres_password():
    """Change the postgres superuser password"""
    print("Securing PostgreSQL superuser password...")
    
    # Generate new secure password
    new_password = generate_secure_password()
    
    print(f"Generated new postgres password: {new_password}")
    print("⚠️  IMPORTANT: Save this password securely!")
    
    try:
        # Connect with current password
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            user='postgres',
            password='63dc28340a274244a92ed6c148498adb',
            database='postgres'
        )
        conn.autocommit = True
        cursor = conn.cursor()
        
        # Change password
        cursor.execute(
            sql.SQL("ALTER USER postgres WITH PASSWORD %s"),
            (new_password,)
        )
        
        print("✅ PostgreSQL superuser password changed successfully")
        
        cursor.close()
        conn.close()
        
        return new_password
        
    except Exception as e:
        print(f"❌ Error changing postgres password: {e}")
        return None

def test_new_password(password):
    """Test the new password"""
    print("\nTesting new postgres password...")
    
    try:
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            user='postgres',
            password=password,
            database='postgres'
        )
        
        cursor = conn.cursor()
        cursor.execute("SELECT current_user;")
        result = cursor.fetchone()[0]
        
        print(f"✅ New password works! Connected as: {result}")
        
        cursor.close()
        conn.close()
        
        return True
        
    except Exception as e:
        print(f"❌ New password test failed: {e}")
        return False

def main():
    """Main function"""
    print("PostgreSQL Superuser Security Enhancement")
    print("=" * 40)
    
    # Change password
    new_password = change_postgres_password()
    if not new_password:
        print("❌ Failed to change postgres password")
        return
    
    # Test new password
    if not test_new_password(new_password):
        print("❌ New password test failed")
        return
    
    print("\n" + "=" * 40)
    print("SUPERUSER SECURITY ENHANCED!")
    print("=" * 40)
    
    print(f"\n✅ New postgres password: {new_password}")
    print(f"\n⚠️  IMPORTANT:")
    print(f"   1. Save this password securely")
    print(f"   2. Update any scripts that use the old password")
    print(f"   3. Consider disabling remote access to postgres user")
    print(f"   4. Use the dedicated API user for application connections")

if __name__ == "__main__":
    main()
