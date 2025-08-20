from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from flask_babel import Babel, gettext, ngettext
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['BABEL_DEFAULT_LOCALE'] = 'en'
app.config['BABEL_TRANSLATION_DIRECTORIES'] = 'translations'

db = SQLAlchemy(app)
babel = Babel(app)

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    priority = db.Column(db.String(20), default='medium')
    status = db.Column(db.String(20), default='pending')
    due_date = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    completed_at = db.Column(db.DateTime)

def get_locale():
    if 'lang' in session:
        return session['lang']
    return 'en'

babel.init_app(app, locale_selector=get_locale)

app.jinja_env.globals['get_locale'] = get_locale

@app.template_filter('nl2br')
def nl2br_filter(text):
    """Convert newlines to <br> tags"""
    if text is None:
        return ""
    return text.replace('\n', '<br>')

def ensure_db_exists():
    """Ensure database tables are created"""
    with app.app_context():
        db.create_all()

@app.route('/')
def index():
    ensure_db_exists()
    tasks = Task.query.order_by(Task.created_at.desc()).all()
    return render_template('index.html', tasks=tasks)

@app.route('/task/new', methods=['GET', 'POST'])
def new_task():
    ensure_db_exists()
    
    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        priority = request.form['priority']
        status = request.form['status']
        due_date_str = request.form['due_date']
        
        due_date = None
        if due_date_str:
            try:
                due_date = datetime.strptime(due_date_str, '%Y-%m-%d')
            except ValueError:
                pass
        
        task = Task(
            title=title,
            description=description,
            priority=priority,
            status=status,
            due_date=due_date
        )
        
        db.session.add(task)
        db.session.commit()
        flash(gettext('Task created successfully!'), 'success')
        return redirect(url_for('index'))
    
    return render_template('new_task.html')

@app.route('/task/<int:task_id>')
def view_task(task_id):
    ensure_db_exists()
    task = Task.query.get_or_404(task_id)
    return render_template('view_task.html', task=task)

@app.route('/task/<int:task_id>/edit', methods=['GET', 'POST'])
def edit_task(task_id):
    ensure_db_exists()
    task = Task.query.get_or_404(task_id)
    
    if request.method == 'POST':
        task.title = request.form['title']
        task.description = request.form['description']
        task.priority = request.form['priority']
        task.status = request.form['status']
        due_date_str = request.form['due_date']
        
        if due_date_str:
            try:
                task.due_date = datetime.strptime(due_date_str, '%Y-%m-%d')
            except ValueError:
                task.due_date = None
        else:
            task.due_date = None
        
        if task.status == 'completed' and not task.completed_at:
            task.completed_at = datetime.utcnow()
        elif task.status != 'completed':
            task.completed_at = None
        
        db.session.commit()
        flash(gettext('Task updated successfully!'), 'success')
        return redirect(url_for('view_task', task_id=task.id))
    
    return render_template('edit_task.html', task=task)

@app.route('/task/<int:task_id>/delete', methods=['POST'])
def delete_task(task_id):
    ensure_db_exists()
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    flash(gettext('Task deleted successfully!'), 'success')
    return redirect(url_for('index'))

@app.route('/task/<int:task_id>/toggle', methods=['POST'])
def toggle_task(task_id):
    ensure_db_exists()
    task = Task.query.get_or_404(task_id)
    
    if task.status == 'completed':
        task.status = 'pending'
        task.completed_at = None
    else:
        task.status = 'completed'
        task.completed_at = datetime.utcnow()
    
    db.session.commit()
    flash(gettext('Task status updated!'), 'success')
    return redirect(url_for('index'))

@app.route('/language/<lang>')
def change_language(lang):
    if lang in ['en', 'ru']:
        session['lang'] = lang
    return redirect(request.referrer or url_for('index'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
