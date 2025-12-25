"""
DataFlow System - Современная платформа управления данными
Версия 2025
"""
from flask import Flask, render_template, redirect, request, flash, jsonify
import os
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dataflow-2025-secure-key')
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL")
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}
db.init_app(app)

with app.app_context():
    from models import Item
    db.create_all()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/auth/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        flash(f'👋 Добро пожаловать, {email}!', 'success')
        return redirect('/dashboard')
    return render_template('auth/login.html')

@app.route('/auth/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email')
        flash(f'🎉 Аккаунт {email} успешно создан!', 'success')
        return redirect('/dashboard')
    return render_template('auth/register.html')

@app.route('/auth/logout')
def logout():
    flash('👋 Вы вышли из системы', 'info')
    return redirect('/')

@app.route('/dashboard')
def dashboard():
    items = Item.query.order_by(Item.created_at.desc()).all()
    return render_template('dashboard/index.html', items=[item.to_dict() for item in items])

@app.route('/items/create', methods=['GET', 'POST'])
def create_item():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        category = request.form.get('category', 'Общее')
        priority = request.form.get('priority', 'medium')
        
        if not title:
            flash('⚠️ Введите заголовок записи', 'warning')
            return render_template('dashboard/create.html')
        
        new_item = Item(
            title=title,
            description=description,
            category=category,
            priority=priority
        )
        db.session.add(new_item)
        db.session.commit()
        flash(f'✅ Запись "{title}" успешно создана!', 'success')
        return redirect('/dashboard')
    
    return render_template('dashboard/create.html')

@app.route('/items/<int:item_id>/edit', methods=['GET', 'POST'])
def edit_item(item_id):
    from models import Item
    item = Item.query.get_or_404(item_id)
    
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        category = request.form.get('category', 'Общее')
        priority = request.form.get('priority', 'medium')
        
        if not title:
            flash('⚠️ Введите заголовок записи', 'warning')
            return render_template('dashboard/edit.html', item=item.to_dict())
        
        item.title = title
        item.description = description
        item.category = category
        item.priority = priority
        db.session.commit()
        
        flash(f'✏️ Запись "{title}" обновлена!', 'success')
        return redirect('/dashboard')
    
    return render_template('dashboard/edit.html', item=item.to_dict())

@app.route('/items/<int:item_id>/delete', methods=['POST'])
def delete_item(item_id):
    from models import Item
    item = Item.query.get_or_404(item_id)
    db.session.delete(item)
    db.session.commit()
    flash(f'🗑️ Запись #{item_id} удалена!', 'info')
    return redirect('/dashboard')

@app.route('/api/health')
def api_health():
    from models import Item
    return jsonify({
        'status': 'healthy',
        'service': 'DataFlow System',
        'year': 2025,
        'version': '2.0',
        'timestamp': datetime.now().isoformat(),
        'data_items': Item.query.count()
    })

@app.route('/api/stats')
def api_stats():
    from models import Item
    items = Item.query.all()
    categories = {}
    priorities = {'high': 0, 'medium': 0, 'low': 0}
    
    for item in items:
        categories[item.category] = categories.get(item.category, 0) + 1
        priorities[item.priority] = priorities.get(item.priority, 0) + 1
    
    return jsonify({
        'total_items': len(items),
        'categories': categories,
        'priorities': priorities,
        'last_updated': max(item.updated_at for item in items).strftime('%Y-%m-%d') if items else None
    })

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
