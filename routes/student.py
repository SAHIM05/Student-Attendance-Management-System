from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import current_user, login_required
from models import db, Event, Registration, Feedback
from forms import FeedbackForm
from decorators import role_required
from datetime import datetime

student_bp = Blueprint('student', __name__, url_prefix='/student')

@student_bp.route('/dashboard')
@login_required
@role_required('student')
def dashboard():
    upcoming_events = Event.query.filter(
        Event.event_date >= datetime.utcnow(),
        Event.status == 'upcoming'
    ).order_by(Event.event_date).limit(5).all()
    
    my_registrations = Registration.query.filter_by(student_id=current_user.id).all()
    registered_event_ids = [reg.event_id for reg in my_registrations]
    
    return render_template('student/dashboard.html', 
                         upcoming_events=upcoming_events,
                         registered_count=len(my_registrations),
                         registered_event_ids=registered_event_ids)

@student_bp.route('/events')
@login_required
@role_required('student')
def events():
    all_events = Event.query.filter(
        Event.status.in_(['upcoming', 'ongoing'])
    ).order_by(Event.event_date).all()
    
    my_registrations = Registration.query.filter_by(student_id=current_user.id).all()
    registered_event_ids = [reg.event_id for reg in my_registrations]
    
    return render_template('student/events.html', 
                         events=all_events,
                         registered_event_ids=registered_event_ids)

@student_bp.route('/register/<int:event_id>')
@login_required
@role_required('student')
def register_event(event_id):
    event = Event.query.get_or_404(event_id)
    
    # Check if already registered
    existing_registration = Registration.query.filter_by(
        student_id=current_user.id,
        event_id=event_id
    ).first()
    
    if existing_registration:
        flash('You are already registered for this event.', 'warning')
        return redirect(url_for('student.events'))
    
    # Check if event is full
    if event.is_full():
        flash('Sorry, this event is full.', 'danger')
        return redirect(url_for('student.events'))
    
    # Check if event is in the past
    if event.event_date < datetime.utcnow():
        flash('Cannot register for past events.', 'danger')
        return redirect(url_for('student.events'))
    
    # Create registration
    registration = Registration(student_id=current_user.id, event_id=event_id)
    db.session.add(registration)
    db.session.commit()
    
    flash(f'Successfully registered for {event.title}!', 'success')
    return redirect(url_for('student.my_registrations'))

@student_bp.route('/my-registrations')
@login_required
@role_required('student')
def my_registrations():
    registrations = Registration.query.filter_by(student_id=current_user.id).all()
    return render_template('student/my_registrations.html', registrations=registrations)

@student_bp.route('/unregister/<int:event_id>')
@login_required
@role_required('student')
def unregister_event(event_id):
    registration = Registration.query.filter_by(
        student_id=current_user.id,
        event_id=event_id
    ).first_or_404()
    
    event = registration.event
    
    # Check if event has already started
    if event.event_date < datetime.utcnow():
        flash('Cannot unregister from past or ongoing events.', 'danger')
        return redirect(url_for('student.my_registrations'))
    
    db.session.delete(registration)
    db.session.commit()
    
    flash(f'Successfully unregistered from {event.title}.', 'info')
    return redirect(url_for('student.my_registrations'))

@student_bp.route('/feedback/<int:event_id>', methods=['GET', 'POST'])
@login_required
@role_required('student')
def submit_feedback(event_id):
    event = Event.query.get_or_404(event_id)
    
    # Check if student attended the event
    registration = Registration.query.filter_by(
        student_id=current_user.id,
        event_id=event_id
    ).first()
    
    if not registration:
        flash('You must be registered for this event to submit feedback.', 'warning')
        return redirect(url_for('student.events'))
    
    # Check if feedback already exists
    existing_feedback = Feedback.query.filter_by(
        student_id=current_user.id,
        event_id=event_id
    ).first()
    
    if existing_feedback:
        flash('You have already submitted feedback for this event.', 'info')
        return redirect(url_for('student.my_registrations'))
    
    form = FeedbackForm()
    if form.validate_on_submit():
        feedback = Feedback(
            event_id=event_id,
            student_id=current_user.id,
            rating=form.rating.data,
            comments=form.comments.data
        )
        db.session.add(feedback)
        db.session.commit()
        flash('Thank you for your feedback!', 'success')
        return redirect(url_for('student.my_registrations'))
    
    return render_template('student/feedback.html', form=form, event=event)
