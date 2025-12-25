"""
DataFlow System - Современная платформа управления данными
Версия 2025
"""
from flask import Flask, render_template, redirect, request, flash, jsonify
import os
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dataflow-2025-secure-key')

# Хранилище в памяти (для демонстрации)
data_store = [
    {
        'id': '1',
        'title': 'Проект "Аналитика"',
        'description': 'Анализ пользовательских данных за Q1 2025',
        'category': 'Аналитика',
        'priority': 'high',
        'created_at': '2025-01-15',
        'updated_at': '2025-01-18'
    },
    {
        'id': '2', 
        'title': 'Отчет по продажам',
        'description': 'Ежемесячный отчет за январь 2025',
        'category': 'Отчеты',
        'priority': 'medium',
        'created_at': '2025-01-10',
        'updated_at': '2025-01-12'
    },
    {
        'id': '3',
        'title': 'Обновление безопасности',
        'description': 'Внедрение новых протоколов безопасности',
        'category': 'Безопасность',
        'priority': 'high',
        'created_at': '2025-01-05',
        'updated_at': '2025-01-08'
    },
    {
        'id': '4',
        'title': 'План развития',
        'description': 'Стратегическое планирование на 2025 год',
        'category': 'Планирование',
        'priority': 'low',
        'created_at': '2024-12-20',
        'updated_at': '2025-01-02'
    }
]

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
    return render_template('dashboard/index.html', items=data_store)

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
        
        new_item = {
            'id': str(max([int(i['id']) for i in data_store]) + 1) if data_store else '1',
            'title': title,
            'description': description,
            'category': category,
            'priority': priority,
            'created_at': datetime.now().strftime('%Y-%m-%d'),
            'updated_at': datetime.now().strftime('%Y-%m-%d')
        }
        data_store.append(new_item)
        flash(f'✅ Запись "{title}" успешно создана!', 'success')
        return redirect('/dashboard')
    
    return render_template('dashboard/create.html')

@app.route('/items/<item_id>/edit', methods=['GET', 'POST'])
def edit_item(item_id):
    item = next((i for i in data_store if i['id'] == item_id), None)
    if not item:
        flash('❌ Запись не найдена', 'danger')
        return redirect('/dashboard')
    
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        category = request.form.get('category', 'Общее')
        priority = request.form.get('priority', 'medium')
        
        if not title:
            flash('⚠️ Введите заголовок записи', 'warning')
            return render_template('dashboard/edit.html', item=item)
        
        item['title'] = title
        item['description'] = description
        item['category'] = category
        item['priority'] = priority
        item['updated_at'] = datetime.now().strftime('%Y-%m-%d')
        
        flash(f'✏️ Запись "{title}" обновлена!', 'success')
        return redirect('/dashboard')
    
    return render_template('dashboard/edit.html', item=item)

@app.route('/items/<item_id>/delete', methods=['POST'])
def delete_item(item_id):
    global data_store
    data_store = [i for i in data_store if i['id'] != item_id]
    flash(f'🗑️ Запись #{item_id} удалена!', 'info')
    return redirect('/dashboard')

@app.route('/api/health')
def api_health():
    return jsonify({
        'status': 'healthy',
        'service': 'DataFlow System',
        'year': 2025,
        'version': '2.0',
        'timestamp': datetime.now().isoformat(),
        'data_items': len(data_store)
    })

@app.route('/api/stats')
def api_stats():
    categories = {}
    priorities = {'high': 0, 'medium': 0, 'low': 0}
    
    for item in data_store:
        categories[item['category']] = categories.get(item['category'], 0) + 1
        priorities[item['priority']] = priorities.get(item['priority'], 0) + 1
    
    return jsonify({
        'total_items': len(data_store),
        'categories': categories,
        'priorities': priorities,
        'last_updated': max(item['updated_at'] for item in data_store) if data_store else None
    })

if __name__ == '__main__':
    print("=" * 70)
    print("🚀 DATAFLOW SYSTEM v2.0 (2025)")
    print("=" * 70)
    print("🎨 Современный интерфейс")
    print("🔒 Безопасный доступ")
    print("📊 Управление данными")
    print("\n🌐 Сервер запущен: http://localhost:5000")
    print("=" * 70)
    
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port, debug=True, use_reloader=False)
