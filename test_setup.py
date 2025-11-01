#!/usr/bin/env python3
"""
Test script to verify the College Event Management System setup
"""

import sys
from app import create_app
from models import db, User, Event, Resource
from datetime import datetime, timedelta

def test_database_setup():
    """Test database initialization and basic operations"""
    print("=" * 60)
    print("College Event Management System - Setup Test")
    print("=" * 60)
    
    try:
        # Create Flask app
        print("\n1. Creating Flask application...")
        app = create_app()
        print("   ✓ Flask app created successfully")
        
        with app.app_context():
            # Check database tables
            print("\n2. Checking database tables...")
            tables = db.engine.table_names()
            expected_tables = ['users', 'events', 'registrations', 'resources', 
                             'event_resources', 'feedbacks']
            
            for table in expected_tables:
                if table in tables:
                    print(f"   ✓ Table '{table}' exists")
                else:
                    print(f"   ✗ Table '{table}' missing")
                    return False
            
            # Check admin user
            print("\n3. Checking default admin user...")
            admin = User.query.filter_by(username='admin').first()
            if admin:
                print(f"   ✓ Admin user exists")
                print(f"     - Username: {admin.username}")
                print(f"     - Email: {admin.email}")
                print(f"     - Role: {admin.role}")
            else:
                print("   ✗ Admin user not found")
                return False
            
            # Create test data
            print("\n4. Creating test data...")
            
            # Create test student
            test_student = User.query.filter_by(username='student1').first()
            if not test_student:
                test_student = User(
                    username='student1',
                    email='student1@mmec.edu',
                    role='student',
                    department='Computer Science'
                )
                test_student.set_password('student123')
                db.session.add(test_student)
                print("   ✓ Test student created (username: student1, password: student123)")
            else:
                print("   ✓ Test student already exists")
            
            # Create test organizer
            test_organizer = User.query.filter_by(username='organizer1').first()
            if not test_organizer:
                test_organizer = User(
                    username='organizer1',
                    email='organizer1@mmec.edu',
                    role='organizer',
                    department='Computer Science'
                )
                test_organizer.set_password('organizer123')
                db.session.add(test_organizer)
                print("   ✓ Test organizer created (username: organizer1, password: organizer123)")
            else:
                print("   ✓ Test organizer already exists")
            
            db.session.commit()
            
            # Get organizer for event creation
            organizer = User.query.filter_by(role='organizer').first()
            
            # Create test event
            test_event = Event.query.filter_by(title='Tech Fest 2025').first()
            if not test_event and organizer:
                test_event = Event(
                    title='Tech Fest 2025',
                    description='Annual technical festival featuring coding competitions, workshops, and tech talks.',
                    event_date=datetime.utcnow() + timedelta(days=30),
                    venue='Main Auditorium',
                    capacity=200,
                    organizer_id=organizer.id,
                    department='Computer Science',
                    status='upcoming'
                )
                db.session.add(test_event)
                print("   ✓ Test event created (Tech Fest 2025)")
            else:
                print("   ✓ Test event already exists or no organizer available")
            
            # Create test resources
            resources_data = [
                {'name': 'Main Auditorium', 'type': 'hall', 'description': 'Large auditorium with 500 seating capacity'},
                {'name': 'Computer Lab 1', 'type': 'lab', 'description': '50 computers with latest software'},
                {'name': 'Projector', 'type': 'equipment', 'description': 'HD projector for presentations'}
            ]
            
            for res_data in resources_data:
                existing = Resource.query.filter_by(name=res_data['name']).first()
                if not existing:
                    resource = Resource(
                        name=res_data['name'],
                        resource_type=res_data['type'],
                        description=res_data['description'],
                        availability=True
                    )
                    db.session.add(resource)
                    print(f"   ✓ Resource created: {res_data['name']}")
            
            db.session.commit()
            
            # Display statistics
            print("\n5. Database Statistics:")
            print(f"   - Total Users: {User.query.count()}")
            print(f"   - Total Events: {Event.query.count()}")
            print(f"   - Total Resources: {Resource.query.count()}")
            
            print("\n" + "=" * 60)
            print("✓ Setup test completed successfully!")
            print("=" * 60)
            
            print("\n6. Test Credentials:")
            print("   Admin:")
            print("     Username: admin")
            print("     Password: admin123")
            print("\n   Student:")
            print("     Username: student1")
            print("     Password: student123")
            print("\n   Organizer:")
            print("     Username: organizer1")
            print("     Password: organizer123")
            
            print("\n7. Next Steps:")
            print("   - Run: python app.py")
            print("   - Open browser: http://localhost:5000")
            print("   - Login with any of the test credentials above")
            print("=" * 60)
            
            return True
            
    except Exception as e:
        print(f"\n✗ Error during setup test: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = test_database_setup()
    sys.exit(0 if success else 1)
