#!/usr/bin/env python3
"""
Test TiDB Cloud Connection
This script helps you test your database connection and discover the proper credentials.
"""

import mysql.connector
import sys

def test_connection(host, port, user, password, database=None):
    """Test database connection"""
    try:
        config = {
            'host': host,
            'port': port,
            'user': user,
            'password': password,
        }
        if database:
            config['database'] = database
        
        conn = mysql.connector.connect(**config)
        cursor = conn.cursor()
        
        # Test connection
        cursor.execute("SELECT 1")
        cursor.fetchone()
        
        # If database not specified, show available databases
        if not database:
            cursor.execute("SHOW DATABASES")
            databases = cursor.fetchall()
            print(f"✓ Connection successful!")
            print(f"Available databases:")
            for db in databases:
                print(f"  - {db[0]}")
        else:
            # Show tables in the database
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            print(f"✓ Connected to {database}")
            print(f"Tables:")
            for table in tables:
                print(f"  - {table[0]}")
        
        cursor.close()
        conn.close()
        return True
    except mysql.connector.Error as err:
        print(f"✗ Connection failed: {err}")
        return False

if __name__ == '__main__':
    print("TiDB Cloud Connection Tester")
    print("=" * 50)
    print("\nPlease update the credentials below:")
    print("Go to TiDB Cloud Console > Connect > copy the full username")
    print()
    
    HOST = "gateway01.eu-central-1.prod.aws.tidbcloud.com"
    PORT = 4000
    USER = input("Enter username (from TiDB Console): ").strip()
    PASSWORD = input("Enter password: ").strip()
    
    print("\nTesting connection...")
    test_connection(HOST, PORT, USER, PASSWORD)
