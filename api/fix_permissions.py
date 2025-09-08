#!/usr/bin/env python3
"""
Fix permissions for the dreambees_api user
"""
import psycopg2
from psycopg2 import sql

def fix_permissions():
    """Fix permissions for the API user"""
    print("Fixing permissions for dreambees_api user...")
    
    try:
        # Connect as postgres superuser
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            user='postgres',
            password='63dc28340a274244a92ed6c148498adb',
            database='dreambees'
        )
        conn.autocommit = True
        cursor = conn.cursor()
        
        # Grant permissions on all existing tables
        cursor.execute(
            sql.SQL("GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO {}").format(
                sql.Identifier('dreambees_api')
            )
        )
        
        # Grant permissions on all sequences
        cursor.execute(
            sql.SQL("GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO {}").format(
                sql.Identifier('dreambees_api')
            )
        )
        
        # Grant permissions on all functions
        cursor.execute(
            sql.SQL("GRANT ALL PRIVILEGES ON ALL FUNCTIONS IN SCHEMA public TO {}").format(
                sql.Identifier('dreambees_api')
            )
        )
        
        # Set default privileges for future objects
        cursor.execute(
            sql.SQL("ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO {}").format(
                sql.Identifier('dreambees_api')
            )
        )
        
        cursor.execute(
            sql.SQL("ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO {}").format(
                sql.Identifier('dreambees_api')
            )
        )
        
        cursor.execute(
            sql.SQL("ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON FUNCTIONS TO {}").format(
                sql.Identifier('dreambees_api')
            )
        )
        
        print("✅ Permissions fixed for dreambees_api user")
        
        cursor.close()
        conn.close()
        
        return True
        
    except Exception as e:
        print(f"❌ Error fixing permissions: {e}")
        return False

def test_permissions():
    """Test the fixed permissions"""
    print("\nTesting permissions...")
    
    try:
        # Connect as dreambees_api user
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            user='dreambees_api',
            password='SmUPvv!TgQ6zj3*dKcp0N48sbwGBRUp5',
            database='dreambees'
        )
        
        cursor = conn.cursor()
        
        # Test access to auth_user table
        cursor.execute("SELECT COUNT(*) FROM auth_user;")
        user_count = cursor.fetchone()[0]
        print(f"✅ Can access auth_user table: {user_count} users")
        
        # Test access to image_generation tables
        cursor.execute("SELECT COUNT(*) FROM image_generation_generationrequest;")
        request_count = cursor.fetchone()[0]
        print(f"✅ Can access generation requests table: {request_count} requests")
        
        cursor.close()
        conn.close()
        
        return True
        
    except Exception as e:
        print(f"❌ Permission test failed: {e}")
        return False

if __name__ == "__main__":
    print("PostgreSQL Permissions Fix")
    print("=" * 30)
    
    if fix_permissions():
        if test_permissions():
            print("\n🎉 Permissions fixed successfully!")
        else:
            print("\n❌ Permission test failed")
    else:
        print("\n❌ Failed to fix permissions")
