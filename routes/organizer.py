from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import current_user, login_required
from models import db, Event, Registration, Resource, EventResource
from forms import EventForm
from decorators import role_required
from datetime import datetime

organizer_bp = Blueprint('organizer', __name__, url_prefix='/organizer')

@organizer_bp.route('/dashboard')
@login_required
@role_required('organizer')
def dashboard():
    my_events = Event.query.filter_by(organizer_id=current_user.id).order_by(Event.event_date.desc()).all()
    
    upcoming_count = sum(1 for e in my_events if e.status == 'upcoming')
    completed_count = sum(1 for e in my_events if e.status == 'completed')
    total_participants = sum(e.get_registered_count() for e in my_events)
    
    return render_template('organizer/dashboard.html',
                         my_events=my_events[:5],
                         total_events=len(my_events),
                         upcoming_count=upcoming_count,
                         completed_count=completed_count,
                         total_participants=total_participants)

@organizer_bp.route('/events')
@login_required
@role_required('organizer')
def manage_events():
    my_events = Event.query.filter_by(organizer_id=current_user.id).order_by(Event.event_date.desc()).all()
    return render_template('organizer/manage_events.html', events=my_events)

@organizer_bp.route('/create-event', methods=['GET', 'POST'])
@login_required
@role_required('organizer')
def create_event():
    form = EventForm()
    if form.validate_on_submit():
        event = Event(
            title=form.title.data,
            description=form.description.data,
            event_date=form.event_date.data,
            venue=form.venue.data,
            capacity=form.capacity.data,
            department=form.department.data,
            organizer_id=current_user.id
        )
        db.session.add(event)
        db.session.commit()
        flash(f'Event "{event.title}" created successfully!', 'success')
        return redirect(url_for('organizer.manage_events'))
    
    return render_template('organizer/create_event.html', form=form)

@organizer_bp.route('/edit-event/<int:event_id>', methods=['GET', 'POST'])
@login_required
@role_required('organizer')
def edit_event(event_id):
    event = Event.query.get_or_404(event_id)
    
    # Check if current user is the organizer
    if event.organizer_id != current_user.id:
        flash('You do not have permission to edit this event.', 'danger')
        return redirect(url_for('organizer.manage_events'))
    
    form = EventForm(obj=event)
    if form.validate_on_submit():
        event.title = form.title.data
        event.description = form.description.data
        event.event_date = form.event_date.data
        event.venue = form.venue.data
        event.capacity = form.capacity.data
        event.department = form.department.data
        db.session.commit()
        flash(f'Event "{event.title}" updated successfully!', 'success')
        return redirect(url_for('organizer.manage_events'))
    
    return render_template('organizer/edit_event.html', form=form, event=event)

@organizer_bp.route('/delete-event/<int:event_id>')
@login_required
@role_required('organizer')
def delete_event(event_id):
    event = Event.query.get_or_404(event_id)
    
    # Check if current user is the organizer
    if event.organizer_id != current_user.id:
        flash('You do not have permission to delete this event.', 'danger')
        return redirect(url_for('organizer.manage_events'))
    
    event_title = event.title
    db.session.delete(event)
    db.session.commit()
    flash(f'Event "{event_title}" deleted successfully.', 'info')
    return redirect(url_for('organizer.manage_events'))

@organizer_bp.route('/participants/<int:event_id>')
@login_required
@role_required('organizer')
def view_participants(event_id):
    event = Event.query.get_or_404(event_id)
    
    # Check if current user is the organizer
    if event.organizer_id != current_user.id:
        flash('You do not have permission to view participants for this event.', 'danger')
        return redirect(url_for('organizer.manage_events'))
    
    registrations = Registration.query.filter_by(event_id=event_id).all()
    return render_template('organizer/participants.html', event=event, registrations=registrations)

@organizer_bp.route('/mark-attendance/<int:registration_id>/<status>')
@login_required
@role_required('organizer')
def mark_attendance(registration_id, status):
    registration = Registration.query.get_or_404(registration_id)
    event = registration.event
    
    # Check if current user is the organizer
    if event.organizer_id != current_user.id:
        flash('You do not have permission to mark attendance for this event.', 'danger')
        return redirect(url_for('organizer.manage_events'))
    
    if status in ['present', 'absent']:
        registration.attendance_status = status
        db.session.commit()
        flash(f'Attendance marked as {status}.', 'success')
    
    return redirect(url_for('organizer.view_participants', event_id=event.id))

@organizer_bp.route('/resources')
@login_required
@role_required('organizer')
def view_resources():
    resources = Resource.query.all()
    return render_template('organizer/resources.html', resources=resources)

@organizer_bp.route('/book-resource/<int:event_id>/<int:resource_id>')
@login_required
@role_required('organizer')
def book_resource(event_id, resource_id):
    event = Event.query.get_or_404(event_id)
    resource = Resource.query.get_or_404(resource_id)
    
    # Check if current user is the organizer
    if event.organizer_id != current_user.id:
        flash('You do not have permission to book resources for this event.', 'danger')
        return redirect(url_for('organizer.manage_events'))
    
    # Check if resource is already booked for this event
    existing_booking = EventResource.query.filter_by(
        event_id=event_id,
        resource_id=resource_id
    ).first()
    
    if existing_booking:
        flash('This resource is already booked for this event.', 'warning')
        return redirect(url_for('organizer.view_resources'))
    
    # Create booking
    booking = EventResource(event_id=event_id, resource_id=resource_id)
    db.session.add(booking)
    db.session.commit()
    
    flash(f'Resource "{resource.name}" booked successfully for {event.title}!', 'success')
    return redirect(url_for('organizer.view_resources'))
