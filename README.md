# College Event Management System (CEMS)

A comprehensive web-based platform for managing college events, built with Flask, SQLAlchemy, and Bootstrap.

## Features

### Student Module
- View all upcoming events with details
- Register for events online
- View registered events and attendance status
- Submit feedback for completed events
- Unregister from upcoming events

### Organizer Module
- Create, edit, and delete events
- View participant lists for events
- Mark attendance (present/absent)
- View and book available resources
- Dashboard with event statistics

### Admin Module
- Comprehensive dashboard with system statistics
- User management (CRUD operations)
- View all events across the system
- Resource management
- Generate reports:
  - Event-wise participation
  - Department-wise participation
  - Event feedback summary

## Technology Stack

- **Backend**: Python Flask Framework
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, Bootstrap 5, Jinja2 Templates
- **Authentication**: Flask-Login with role-based access control
- **Forms**: Flask-WTF with validation

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd /path/to/project
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   Open your browser and navigate to: `http://localhost:5000`

## Default Credentials

### Admin Account
- **Username**: admin
- **Password**: admin123
- **Email**: admin@mmec.edu

You can create additional users through:
1. Registration page (for students and organizers)
2. Admin panel (for all roles including admin)

## Project Structure

```
/vercel/sandbox/
├── app.py                      # Main Flask application
├── config.py                   # Configuration settings
├── models.py                   # Database models
├── forms.py                    # WTForms definitions
├── decorators.py               # Role-based access decorators
├── requirements.txt            # Python dependencies
├── routes/
│   ├── __init__.py
│   ├── auth.py                # Authentication routes
│   ├── student.py             # Student module routes
│   ├── organizer.py           # Organizer module routes
│   └── admin.py               # Admin module routes
├── templates/
│   ├── base.html              # Base template
│   ├── index.html             # Home page
│   ├── auth/                  # Authentication templates
│   ├── student/               # Student module templates
│   ├── organizer/             # Organizer module templates
│   └── admin/                 # Admin module templates
└── static/
    ├── css/
    │   └── style.css          # Custom styles
    └── js/
        └── main.js            # JavaScript functionality
```

## Database Schema

### Users Table
- id, username, email, password_hash, role, department, created_at

### Events Table
- id, title, description, event_date, venue, capacity, status, organizer_id, department, created_at

### Registrations Table
- id, student_id, event_id, registration_date, attendance_status

### Resources Table
- id, name, resource_type, description, availability

### EventResources Table
- id, event_id, resource_id, booking_date

### Feedbacks Table
- id, event_id, student_id, rating, comments, created_at

## Usage Guide

### For Students
1. Register an account with role "Student"
2. Browse available events
3. Register for events of interest
4. View your registrations in "My Registrations"
5. Submit feedback after attending events

### For Organizers
1. Register an account with role "Organizer"
2. Create events with details (title, date, venue, capacity)
3. View participants who registered
4. Mark attendance during/after events
5. View available resources for booking

### For Admins
1. Login with admin credentials
2. Manage users (create, edit, delete)
3. Monitor all events in the system
4. Manage resources (halls, labs, equipment)
5. Generate and view reports

## Security Features

- Password hashing using Werkzeug
- CSRF protection on all forms
- Role-based access control
- Session management with Flask-Login
- Input validation and sanitization

## Future Enhancements

- Email notifications for event updates
- Calendar view for events
- Export reports to PDF/Excel
- Event categories and tags
- Advanced search and filtering
- Mobile app integration
- Inter-college event support

## Development Team

Department of Computer Science & Engineering  
MMEC, Belagavi

## License

This project is developed for educational purposes.

## Support

For issues or questions, please contact the development team.
