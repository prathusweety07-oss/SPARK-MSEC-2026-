#!/usr/bin/env python3
"""
PostgreSQL Setup Script for SPARK
This script helps set up the database and user for the SPARK application.
"""

import psycopg2
import sys

def setup_postgresql():
    print("=== SPARK PostgreSQL Setup ===")
    print("This script will help you set up PostgreSQL for the SPARK application.\n")
    
    # Try to connect with common passwords
    print("Attempting to connect to PostgreSQL...")
    
    # Common PostgreSQL connection attempts with various passwords
    connection_attempts = [
        {
            "host": "localhost",
            "port": 5432,
            "user": "postgres", 
            "password": "student123",
            "database": "postgres"
        },
        {
            "host": "localhost",
            "port": 5432,
            "user": "postgres", 
            "password": "msec@123",
            "database": "postgres"
        },
        {
            "host": "localhost",
            "port": 5432,
            "user": "postgres", 
            "password": "postgres",
            "database": "postgres"
        },
        {
            "host": "localhost",
            "port": 5432,
            "user": "postgres", 
            "password": "",
            "database": "postgres"
        },
        {
            "host": "localhost",
            "port": 5433,
            "user": "postgres", 
            "password": "student123",
            "database": "postgres"
        }
    ]
    
    connection = None
    used_credentials = None
    
    for attempt in connection_attempts:
        try:
            print(f"Trying: host={attempt['host']}, port={attempt['port']}, user={attempt['user']}, password={'*' * len(attempt['password']) if attempt['password'] else 'empty'}")
            connection = psycopg2.connect(
                host=attempt['host'],
                port=attempt['port'],
                user=attempt['user'],
                password=attempt['password'],
                database=attempt['database']
            )
            used_credentials = attempt
            print("Connected successfully!")
            break
        except psycopg2.OperationalError as e:
            print(f"Failed: {str(e)[:100]}")
            continue
        except Exception as e:
            print(f"Failed: {str(e)[:100]}")
            continue
    
    if not connection:
        print("\nCould not connect to PostgreSQL with any common credentials.")
        print("PostgreSQL appears to be running on port 5432 but requires the correct password.")
        print("Please check your PostgreSQL installation and reset the postgres user password.")
        return False
    
    # Set up the database
    try:
        connection.autocommit = True
        cursor = connection.cursor()
        
        # Create database if it doesn't exist
        print("\nCreating database 'mywebsite'...")
        cursor.execute("SELECT 1 FROM pg_database WHERE datname = 'mywebsite'")
        if not cursor.fetchone():
            cursor.execute("CREATE DATABASE mywebsite")
            print("Database 'mywebsite' created")
        else:
            print("Database 'mywebsite' already exists")
        
        # Set password for postgres user to student123
        print("\nSetting password for postgres user to 'student123'...")
        new_password = "student123"
        cursor.execute(f"ALTER USER postgres WITH PASSWORD '{new_password}'")
        print(f"Password set to '{new_password}'")
        
        cursor.close()
        connection.close()
        
        print("\n=== Setup Complete ===")
        print("Your PostgreSQL is now configured for SPARK!")
        print(f"Database: mywebsite")
        print(f"User: postgres")
        print(f"Password: {new_password}")
        print(f"Port: {used_credentials['port']}")
        
        print("\nUpdate your .env file with:")
        print(f"DB_HOST=localhost")
        print(f"DB_PORT={used_credentials['port']}")
        print(f"DB_NAME=mywebsite")
        print(f"DB_USER=postgres")
        print(f"DB_PASSWORD={new_password}")
        print(f"DATABASE_URL=postgresql://postgres:{new_password}@localhost:{used_credentials['port']}/mywebsite")
        
        return True
        
    except Exception as e:
        print(f"Error during setup: {e}")
        if connection:
            connection.close()
        return False

if __name__ == "__main__":
    success = setup_postgresql()
    sys.exit(0 if success else 1)