from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

# Initialize Flask app
app = Flask(__name__)
import os

app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'your-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///notes_app.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Fix for Heroku PostgreSQL URL
if app.config['SQLALCHEMY_DATABASE_URI'].startswith('postgres://'):
    app.config['SQLALCHEMY_DATABASE_URI'] = app.config['SQLALCHEMY_DATABASE_URI'].replace('postgres://', 'postgresql://', 1)

# Initialize database
db = SQLAlchemy(app)

# Database Models
class Note(db.Model):
    """Note model for storing user notes"""
    __tablename__ = 'notes'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Note {self.title}>'

class Todo(db.Model):
    """Todo model for storing user tasks"""
    __tablename__ = 'todos'
    
    id = db.Column(db.Integer, primary_key=True)
    task = db.Column(db.String(500), nullable=False)
    completed = db.Column(db.Boolean, default=False, nullable=False)
    priority = db.Column(db.String(20), default='medium')  # low, medium, high
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime)
    
    def __repr__(self):
        return f'<Todo {self.task}>'

# Routes
@app.route('/')
def index():
    """Main dashboard showing recent notes and todos"""
    recent_notes = Note.query.order_by(Note.created_at.desc()).limit(5).all()
    pending_todos = Todo.query.filter_by(completed=False).order_by(Todo.created_at.desc()).all()
    return render_template('index.html', recent_notes=recent_notes, pending_todos=pending_todos)

@app.route('/notes')
def notes():
    """Display all notes"""
    all_notes = Note.query.order_by(Note.created_at.desc()).all()
    return render_template('notes.html', notes=all_notes)

@app.route('/notes/create', methods=['GET', 'POST'])
def create_note():
    """Create a new note"""
    if request.method == 'POST':
        title = request.form.get('title')
        content = request.form.get('content')
        
        if title and content:
            new_note = Note(title=title, content=content)
            db.session.add(new_note)
            db.session.commit()
            flash('Note created successfully!', 'success')
            return redirect(url_for('notes'))
        else:
            flash('Title and content are required!', 'error')
    
    return render_template('create_note.html')

@app.route('/notes/<int:note_id>')
def view_note(note_id):
    """View a specific note"""
    note = Note.query.get_or_404(note_id)
    return render_template('view_note.html', note=note)

@app.route('/notes/<int:note_id>/edit', methods=['GET', 'POST'])
def edit_note(note_id):
    """Edit a note"""
    note = Note.query.get_or_404(note_id)
    
    if request.method == 'POST':
        note.title = request.form.get('title')
        note.content = request.form.get('content')
        note.updated_at = datetime.utcnow()
        
        db.session.commit()
        flash('Note updated successfully!', 'success')
        return redirect(url_for('view_note', note_id=note.id))
    
    return render_template('edit_note.html', note=note)

@app.route('/notes/<int:note_id>/delete', methods=['POST'])
def delete_note(note_id):
    """Delete a note"""
    note = Note.query.get_or_404(note_id)
    db.session.delete(note)
    db.session.commit()
    flash('Note deleted successfully!', 'success')
    return redirect(url_for('notes'))

@app.route('/todos')
def todos():
    """Display all todos"""
    all_todos = Todo.query.order_by(Todo.created_at.desc()).all()
    return render_template('todos.html', todos=all_todos)

@app.route('/todos/create', methods=['GET', 'POST'])
def create_todo():
    """Create a new todo"""
    if request.method == 'POST':
        task = request.form.get('task')
        priority = request.form.get('priority', 'medium')
        
        if task:
            new_todo = Todo(task=task, priority=priority)
            db.session.add(new_todo)
            db.session.commit()
            flash('Todo created successfully!', 'success')
            return redirect(url_for('todos'))
        else:
            flash('Task description is required!', 'error')
    
    return render_template('create_todo.html')

@app.route('/todos/<int:todo_id>/toggle', methods=['POST'])
def toggle_todo(todo_id):
    """Toggle todo completion status"""
    todo = Todo.query.get_or_404(todo_id)
    todo.completed = not todo.completed
    todo.completed_at = datetime.utcnow() if todo.completed else None
    db.session.commit()
    return redirect(url_for('todos'))

@app.route('/todos/<int:todo_id>/delete', methods=['POST'])
def delete_todo(todo_id):
    """Delete a todo"""
    todo = Todo.query.get_or_404(todo_id)
    db.session.delete(todo)
    db.session.commit()
    flash('Todo deleted successfully!', 'success')
    return redirect(url_for('todos'))

# API endpoints for AJAX requests
@app.route('/api/notes', methods=['GET'])
def api_notes():
    """API endpoint to get all notes"""
    notes = Note.query.all()
    return jsonify([{
        'id': note.id,
        'title': note.title,
        'content': note.content,
        'created_at': note.created_at.isoformat(),
        'updated_at': note.updated_at.isoformat()
    } for note in notes])

@app.route('/api/todos', methods=['GET'])
def api_todos():
    """API endpoint to get all todos"""
    todos = Todo.query.all()
    return jsonify([{
        'id': todo.id,
        'task': todo.task,
        'completed': todo.completed,
        'priority': todo.priority,
        'created_at': todo.created_at.isoformat(),
        'completed_at': todo.completed_at.isoformat() if todo.completed_at else None
    } for todo in todos])

# This will be handled in the main block

if __name__ == '__main__':
    # Create database tables
    with app.app_context():
        db.create_all()
    
    # Run the app
    import os
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    app.run(host='0.0.0.0', port=port, debug=debug)