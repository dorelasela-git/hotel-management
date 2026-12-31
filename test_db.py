#!/usr/bin/env python3
"""
Quick Database Connection Test
Test TiDB Cloud connection without starting the full Flask server
"""

import sys
import os

# Add api folder to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'api'))

try:
    import mysql.connector
    from dotenv import load_dotenv
    
    # Load env from api folder
    env_path = os.path.join(os.path.dirname(__file__), 'api', '.env')
    load_dotenv(env_path)
    
    db_config = {
        'host': os.getenv('DB_HOST'),
        'port': int(os.getenv('DB_PORT', 4000)),
        'user': os.getenv('DB_USER'),
        'password': os.getenv('DB_PASSWORD'),
        'connection_timeout': 5,
    }
    
    print("🧪 Testing TiDB Cloud Connection...")
    print(f"   Host: {db_config['host']}")
    print(f"   User: {db_config['user']}")
    print()
    
    # Test connection
    print("⏳ Connecting to database...", end=" ", flush=True)
    conn = mysql.connector.connect(**db_config)
    print("✅ Connected!")
    
    cursor = conn.cursor()
    
    # Test each database
    databases = ['booking_db', 'billing_db', 'maintenance_db']
    print("\n📊 Database Status:")
    
    for db_name in databases:
        try:
            cursor.execute(f"USE {db_name}")
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            table_count = len(tables)
            print(f"   ✅ {db_name}: {table_count} tables")
        except Exception as e:
            print(f"   ❌ {db_name}: {str(e)}")
    
    cursor.close()
    conn.close()
    
    print("\n✨ Connection test successful!")
    print("\nYou can now start the backend:")
    print("   cd api && source venv/bin/activate && python3 app.py")
    
except ImportError as e:
    print(f"❌ Missing dependency: {e}")
    print("Install with: pip install mysql-connector-python python-dotenv")
    sys.exit(1)
except Exception as e:
    print(f"❌ Connection failed: {e}")
    print("\nTroubleshooting:")
    print("  1. Check if your IP is whitelisted in TiDB Cloud")
    print("  2. Verify credentials in api/.env")
    print("  3. Check network connectivity")
    sys.exit(1)
