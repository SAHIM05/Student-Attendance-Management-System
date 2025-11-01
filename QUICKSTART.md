# Quick Start Guide - College Event Management System

## Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Web browser (Chrome, Firefox, Safari, or Edge)

## Installation Methods

### Method 1: Automated Setup (Recommended)

```bash
# Make the setup script executable (if not already)
chmod +x setup.sh

# Run the setup script
./setup.sh
```

### Method 2: Manual Setup

```bash
# 1. Create virtual environment
python3 -m venv venv

# 2. Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Initialize database and create test data
python3 test_setup.py

# 5. Run the application
python app.py
```

## Accessing the Application

1. Open your web browser
2. Navigate to: `http://localhost:5000`
3. You should see the College Event Management System home page

## Test Credentials

### Admin Account
- **Username**: `admin`
- **Password**: `admin123`
- **Access**: Full system control, user management, reports

### Student Account
- **Username**: `student1`
- **Password**: `student123`
- **Access**: View events, register, submit feedback

### Organizer Account
- **Username**: `organizer1`
- **Password**: `organizer123`
- **Access**: Create events, manage participants, book resources

## First Steps

### As a Student:
1. Login with student credentials
2. Go to "Events" to see available events
3. Click "Register Now" to register for an event
4. View your registrations in "My Registrations"

### As an Organizer:
1. Login with organizer credentials
2. Click "Create Event" to add a new event
3. Fill in event details (title, date, venue, capacity)
4. View participants and mark attendance

### As an Admin:
1. Login with admin credentials
2. View dashboard for system statistics
3. Manage users in "Users" section
4. View reports for insights

## Common Tasks

### Creating a New Event (Organizer)
1. Login as organizer
2. Navigate to "Create Event"
3. Fill in:
   - Event Title
   - Description
   - Date & Time
   - Venue
   - Capacity
   - Department (optional)
4. Click "Create Event"

### Registering for an Event (Student)
1. Login as student
2. Go to "Events"
3. Browse available events
4. Click "Register Now" on desired event
5. Confirmation will appear

### Managing Users (Admin)
1. Login as admin
2. Go to "Users"
3. Click "Create New User" to add users
4. Or click "Edit" to modify existing users

### Generating Reports (Admin)
1. Login as admin
2. Navigate to "Reports"
3. View:
   - Event-wise participation
   - Department-wise statistics
   - Feedback summaries

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, edit `app.py` and change:
```python
app.run(debug=True, host='0.0.0.0', port=5000)
```
to a different port, e.g., `port=5001`

### Database Issues
If you encounter database errors:
```bash
# Delete the database file
rm college_events.db

# Re-run the test setup
python3 test_setup.py
```

### Module Not Found Errors
Ensure you've activated the virtual environment:
```bash
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

Then reinstall dependencies:
```bash
pip install -r requirements.txt
```

## Project Structure Overview

```
├── app.py                 # Main application file
├── models.py              # Database models
├── forms.py               # Form definitions
├── config.py              # Configuration
├── routes/                # Route handlers
│   ├── auth.py           # Authentication
│   ├── student.py        # Student module
│   ├── organizer.py      # Organizer module
│   └── admin.py          # Admin module
├── templates/             # HTML templates
│   ├── auth/
│   ├── student/
│   ├── organizer/
│   └── admin/
└── static/                # CSS and JavaScript
    ├── css/
    └── js/
```

## Features Overview

### Student Features
✓ View all upcoming events  
✓ Register for events  
✓ View registration history  
✓ Submit event feedback  
✓ Unregister from events  

### Organizer Features
✓ Create and manage events  
✓ View participant lists  
✓ Mark attendance  
✓ View available resources  
✓ Event statistics dashboard  

### Admin Features
✓ User management (CRUD)  
✓ System-wide event monitoring  
✓ Resource management  
✓ Comprehensive reports  
✓ System statistics  

## Support

For issues or questions:
1. Check the main README.md file
2. Review error messages in the terminal
3. Ensure all dependencies are installed
4. Verify Python version compatibility

## Next Steps

After successful setup:
1. Explore the different user roles
2. Create sample events as an organizer
3. Register for events as a student
4. Generate reports as an admin
5. Customize the system for your needs

---

**Department of Computer Science & Engineering**  
**MMEC, Belagavi**
