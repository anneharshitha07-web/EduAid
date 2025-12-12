document.addEventListener('DOMContentLoaded', function() {
    initSplashScreen();
    initClock();
    initMotivationalQuote();
    initThemeToggle();
    initNotifications();
    loadSavedItems();
});

function initSplashScreen() {
    const splashScreen = document.getElementById('splashScreen');
    if (splashScreen) {
        setTimeout(() => {
            window.location.href = '/register';
        }, 5000);
    }
}

function initClock() {
    const clockElement = document.getElementById('liveClock');
    if (clockElement) {
        updateClock();
        setInterval(updateClock, 1000);
    }
}

function updateClock() {
    const clockElement = document.getElementById('liveClock');
    if (clockElement) {
        const now = new Date();
        const hours = String(now.getHours()).padStart(2, '0');
        const minutes = String(now.getMinutes()).padStart(2, '0');
        const seconds = String(now.getSeconds()).padStart(2, '0');
        clockElement.textContent = `${hours}:${minutes}:${seconds}`;
    }
}

function initMotivationalQuote() {
    const quoteElement = document.getElementById('motivationalQuote');
    if (quoteElement) {
        const quotes = [
            "Education is the most powerful weapon which you can use to change the world. - Nelson Mandela",
            "The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt",
            "Success is not final, failure is not fatal: it is the courage to continue that counts. - Winston Churchill",
            "Your education is a dress rehearsal for a life that is yours to lead. - Nora Ephron",
            "The only way to do great work is to love what you do. - Steve Jobs",
            "Believe you can and you're halfway there. - Theodore Roosevelt",
            "Don't watch the clock; do what it does. Keep going. - Sam Levenson",
            "The expert in anything was once a beginner. - Helen Hayes",
            "Learning is not attained by chance, it must be sought for with ardor. - Abigail Adams",
            "Education is not preparation for life; education is life itself. - John Dewey"
        ];
        const randomQuote = quotes[Math.floor(Math.random() * quotes.length)];
        quoteElement.textContent = randomQuote;
    }
}

function initThemeToggle() {
    const themeToggle = document.getElementById('themeToggle');
    if (themeToggle) {
        const savedTheme = localStorage.getItem('theme');
        if (savedTheme === 'dark') {
            document.body.classList.add('dark-mode');
            themeToggle.textContent = '☀️';
        }

        themeToggle.addEventListener('click', () => {
            document.body.classList.toggle('dark-mode');
            const isDark = document.body.classList.contains('dark-mode');
            themeToggle.textContent = isDark ? '☀️' : '🌙';
            localStorage.setItem('theme', isDark ? 'dark' : 'light');
        });
    }
}

function initNotifications() {
    const notificationElement = document.getElementById('notification');
    if (notificationElement) {
        const notifications = [
            "New opportunities added! Check them out now.",
            "5 new scholarships available this week!",
            "Deadline approaching for 3 scholarships - Apply now!",
            "10 new job postings added today!",
            "Featured: High-paying internship opportunities!",
            "New free courses from top universities!"
        ];

        let currentIndex = 0;
        setInterval(() => {
            currentIndex = (currentIndex + 1) % notifications.length;
            notificationElement.style.opacity = '0';
            setTimeout(() => {
                notificationElement.textContent = notifications[currentIndex];
                notificationElement.style.opacity = '1';
            }, 300);
        }, 5000);
    }
}

function filterItems() {
    const searchInput = document.getElementById('searchInput');
    const itemsGrid = document.getElementById('itemsGrid');

    if (!searchInput || !itemsGrid) return;

    const searchTerm = searchInput.value.toLowerCase();
    const items = itemsGrid.querySelectorAll('.item-card');

    items.forEach(item => {
        const name = item.getAttribute('data-name')?.toLowerCase() || '';
        const degree = item.getAttribute('data-degree')?.toLowerCase() || '';
        const amount = item.getAttribute('data-amount')?.toLowerCase() || '';
        const company = item.getAttribute('data-company')?.toLowerCase() || '';
        const location = item.getAttribute('data-location')?.toLowerCase() || '';
        const platform = item.getAttribute('data-platform')?.toLowerCase() || '';
        const level = item.getAttribute('data-level')?.toLowerCase() || '';

        const searchText = `${name} ${degree} ${amount} ${company} ${location} ${platform} ${level}`;

        if (searchText.includes(searchTerm)) {
            item.style.display = 'block';
            item.style.animation = 'slideUp 0.3s ease';
        } else {
            item.style.display = 'none';
        }
    });
}

function saveItem(type, name) {
    let savedItems = JSON.parse(localStorage.getItem('savedItems')) || { scholarships: [], jobs: [], courses: [] };

    const itemKey = type === 'scholarship' ? 'scholarships' : type === 'job' ? 'jobs' : 'courses';

    if (!savedItems[itemKey].includes(name)) {
        savedItems[itemKey].push(name);
        localStorage.setItem('savedItems', JSON.stringify(savedItems));
        showNotification(`${name} saved successfully!`, 'success');
    } else {
        showNotification(`${name} is already saved!`, 'info');
    }
}

function loadSavedItems() {
    const savedItems = JSON.parse(localStorage.getItem('savedItems'));
    if (!savedItems) {
        localStorage.setItem('savedItems', JSON.stringify({ scholarships: [], jobs: [], courses: [] }));
    }
}

function showNotification(message, type = 'success') {
    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 25px;
        background: ${type === 'success' ? '#28a745' : '#0066cc'};
        color: white;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.2);
        z-index: 10000;
        animation: slideIn 0.3s ease;
    `;
    notification.textContent = message;
    document.body.appendChild(notification);

    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => {
            document.body.removeChild(notification);
        }, 300);
    }, 3000);
}

const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }

    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

const registerForm = document.getElementById('registerForm');
if (registerForm) {
    const phoneInput = document.getElementById('phone');
    if (phoneInput) {
        phoneInput.addEventListener('input', function(e) {
            this.value = this.value.replace(/[^0-9]/g, '');
            if (this.value.length > 10) {
                this.value = this.value.slice(0, 10);
            }
        });
    }
}

setInterval(() => {
    console.log('EduAid: Checking for updates...');
}, 30000);
