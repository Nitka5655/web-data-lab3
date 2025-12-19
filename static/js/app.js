// JavaScript для веб-системы

document.addEventListener('DOMContentLoaded', function() {
    console.log('Web Data System loaded');
    
    // Автоматическое скрытие алертов через 5 секунд
    const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
    
    // Подтверждение удаления
    const deleteForms = document.querySelectorAll('form[onsubmit*="confirm"]');
    deleteForms.forEach(form => {
        form.onsubmit = function() {
            return confirm('Вы уверены, что хотите удалить эту запись?');
        };
    });
    
    // Валидация формы регистрации
    const registerForm = document.querySelector('form[action*="register"]');
    if (registerForm) {
        registerForm.onsubmit = function() {
            const password = document.getElementById('password');
            const confirmPassword = document.getElementById('confirm_password');
            
            if (password.value !== confirmPassword.value) {
                alert('Пароли не совпадают!');
                confirmPassword.focus();
                return false;
            }
            
            if (password.value.length < 6) {
                alert('Пароль должен быть не менее 6 символов!');
                password.focus();
                return false;
            }
            
            return true;
        };
    }
    
    // Подсветка активной ссылки в навигации
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-link');
    
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });
    
    // Проверка здоровья API
    async function checkApiHealth() {
        try {
            const response = await fetch('/api/health');
            const data = await response.json();
            console.log('API Status:', data);
        } catch (error) {
            console.error('API Health Check failed:', error);
        }
    }
    
    // Проверяем API при загрузке главной страницы
    if (currentPath === '/') {
        checkApiHealth();
    }
});

// Вспомогательные функции
function formatDate(dateString) {
    if (!dateString) return '—';
    const date = new Date(dateString);
    return date.toLocaleDateString('ru-RU');
}

function truncateText(text, maxLength = 100) {
    if (text.length <= maxLength) return text;
    return text.substr(0, maxLength) + '...';
}
