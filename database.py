"""
Database initialization and utility functions

This file handles database connection and initialization.
"""

import os
from flask import Flask
from models import db


def init_db(app: Flask):
    """
    Initialize the database connection
    
    Args:
        app: Flask application instance
    """
    # Get database URL from environment variable or construct it
    database_url = os.environ.get('DATABASE_URL')
    
    if not database_url:
        # Construct database URL from individual environment variables
        db_user = os.environ.get('DB_USER', 'flaskuser')
        db_password = os.environ.get('DB_PASSWORD', 'flaskpass123')
        db_host = os.environ.get('DB_HOST', 'db')  # 'db' is the service name in docker-compose
        db_port = os.environ.get('DB_PORT', '5432')
        db_name = os.environ.get('DB_NAME', 'tasksdb')
        
        # PostgreSQL connection string format:
        # postgresql://username:password@host:port/database_name
        database_url = f'postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}'
    
    # Configure Flask SQLAlchemy
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # Reduces overhead
    
    # Initialize database connection
    db.init_app(app)
    
    # Create tables if they don't exist
    with app.app_context():
        db.create_all()
        print("✅ Database tables created/verified successfully!")
        
        # Optional: Create sample data if database is empty
        # Import Task here to avoid circular import
        from models import Task
        if Task.query.count() == 0:
            sample_tasks = [
                Task(title="Learn Docker", completed=False),
                Task(title="Learn PostgreSQL", completed=False),
                Task(title="Build Flask App with Database", completed=False)
            ]
            db.session.add_all(sample_tasks)
            db.session.commit()
            print("✅ Sample tasks created!")


def get_db_connection_info(app: Flask):
    """
    Get database connection information for debugging
    
    Returns:
        dict: Database connection details
    """
    return {
        'database_uri': app.config.get('SQLALCHEMY_DATABASE_URI', 'Not set'),
        'engine': str(db.engine.url) if db.engine else 'Not initialized'
    }

