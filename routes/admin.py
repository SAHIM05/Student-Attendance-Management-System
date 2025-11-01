from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import current_user, login_required
from models import db, User, Event, Registration, Resource, Feedback
from forms import UserManagementForm, ResourceForm
from decorators import role_required
from sqlalchemy import func

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/dashboard')
@login_required
@role_required('admin')
def dashboard():
    total_users = User.query.count()
    total_events = Event.query.count()
    total_registrations = Registration.query.count()
    total_resources = Resource.query.count()
    
    students_count = User.query.filter_by(role='student').count()
    organizers_count = User.query.filter_by(role='organizer').count()
    
    upcoming_events = Event.query.filter_by(status='upcoming').count()
    completed_events = Event.query.filter_by(status='completed').count()
    
    recent_events = Event.query.order_by(Event.created_at.desc()).limit(5).all()
    
    return render_template('admin/dashboard.html',
                         total_users=total_users,
                         total_events=total_events,
                         total_registrations=total_registrations,
                         total_resources=total_resources,
                         students_count=students_count,
                         organizers_count=organizers_count,
                         upcoming_events=upcoming_events,
                         completed_events=completed_events,
                         recent_events=recent_events)

@admin_bp.route('/users')
@login_required
@role_required('admin')
def manage_users():
    users = User.query.all()
    return render_template('admin/users.html', users=users)

@admin_bp.route('/create-user', methods=['GET', 'POST'])
@login_required
@role_required('admin')
def create_user():
    form = UserManagementForm()
    if form.validate_on_submit():
        # Check if username or email already exists
        existing_user = User.query.filter(
            (User.username == form.username.data) | (User.email == form.email.data)
        ).first()
        
        if existing_user:
            flash('Username or email already exists.', 'danger')
            return render_template('admin/create_user.html', form=form)
        
        user = User(
            username=form.username.data,
            email=form.email.data,
            role=form.role.data,
            department=form.department.data
        )
        user.set_password('password123')  # Default password
        db.session.add(user)
        db.session.commit()
        flash(f'User "{user.username}" created successfully with default password "password123".', 'success')
        return redirect(url_for('admin.manage_users'))
    
    return render_template('admin/create_user.html', form=form)

@admin_bp.route('/edit-user/<int:user_id>', methods=['GET', 'POST'])
@login_required
@role_required('admin')
def edit_user(user_id):
    user = User.query.get_or_404(user_id)
    form = UserManagementForm(obj=user)
    
    if form.validate_on_submit():
        user.username = form.username.data
        user.email = form.email.data
        user.role = form.role.data
        user.department = form.department.data
        db.session.commit()
        flash(f'User "{user.username}" updated successfully!', 'success')
        return redirect(url_for('admin.manage_users'))
    
    return render_template('admin/edit_user.html', form=form, user=user)

@admin_bp.route('/delete-user/<int:user_id>')
@login_required
@role_required('admin')
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    
    # Prevent deleting yourself
    if user.id == current_user.id:
        flash('You cannot delete your own account.', 'danger')
        return redirect(url_for('admin.manage_users'))
    
    username = user.username
    db.session.delete(user)
    db.session.commit()
    flash(f'User "{username}" deleted successfully.', 'info')
    return redirect(url_for('admin.manage_users'))

@admin_bp.route('/events')
@login_required
@role_required('admin')
def view_all_events():
    events = Event.query.order_by(Event.event_date.desc()).all()
    return render_template('admin/events.html', events=events)

@admin_bp.route('/resources')
@login_required
@role_required('admin')
def manage_resources():
    resources = Resource.query.all()
    return render_template('admin/resources.html', resources=resources)

@admin_bp.route('/create-resource', methods=['GET', 'POST'])
@login_required
@role_required('admin')
def create_resource():
    form = ResourceForm()
    if form.validate_on_submit():
        resource = Resource(
            name=form.name.data,
            resource_type=form.resource_type.data,
            description=form.description.data,
            availability=form.availability.data
        )
        db.session.add(resource)
        db.session.commit()
        flash(f'Resource "{resource.name}" created successfully!', 'success')
        return redirect(url_for('admin.manage_resources'))
    
    return render_template('admin/create_resource.html', form=form)

@admin_bp.route('/edit-resource/<int:resource_id>', methods=['GET', 'POST'])
@login_required
@role_required('admin')
def edit_resource(resource_id):
    resource = Resource.query.get_or_404(resource_id)
    form = ResourceForm(obj=resource)
    
    if form.validate_on_submit():
        resource.name = form.name.data
        resource.resource_type = form.resource_type.data
        resource.description = form.description.data
        resource.availability = form.availability.data
        db.session.commit()
        flash(f'Resource "{resource.name}" updated successfully!', 'success')
        return redirect(url_for('admin.manage_resources'))
    
    return render_template('admin/edit_resource.html', form=form, resource=resource)

@admin_bp.route('/delete-resource/<int:resource_id>')
@login_required
@role_required('admin')
def delete_resource(resource_id):
    resource = Resource.query.get_or_404(resource_id)
    resource_name = resource.name
    db.session.delete(resource)
    db.session.commit()
    flash(f'Resource "{resource_name}" deleted successfully.', 'info')
    return redirect(url_for('admin.manage_resources'))

@admin_bp.route('/reports')
@login_required
@role_required('admin')
def reports():
    # Event-wise participation
    event_stats = db.session.query(
        Event.title,
        Event.department,
        Event.event_date,
        func.count(Registration.id).label('participants')
    ).outerjoin(Registration).group_by(Event.id).all()
    
    # Department-wise participation
    dept_stats = db.session.query(
        User.department,
        func.count(Registration.id).label('total_registrations')
    ).join(Registration, Registration.student_id == User.id).group_by(User.department).all()
    
    # Average feedback ratings
    feedback_stats = db.session.query(
        Event.title,
        func.avg(Feedback.rating).label('avg_rating'),
        func.count(Feedback.id).label('feedback_count')
    ).join(Feedback).group_by(Event.id).all()
    
    return render_template('admin/reports.html',
                         event_stats=event_stats,
                         dept_stats=dept_stats,
                         feedback_stats=feedback_stats)
