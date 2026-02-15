// Custom JavaScript for School Management Platform - Tailwind CSS Enhanced

document.addEventListener('DOMContentLoaded', function() {
    // Mobile Menu Toggle
    const mobileMenuButton = document.querySelector('.mobile-menu-button');
    const mobileMenu = document.querySelector('.mobile-menu');
    
    if (mobileMenuButton && mobileMenu) {
        mobileMenuButton.addEventListener('click', function() {
            mobileMenu.classList.toggle('hidden');
            mobileMenu.classList.toggle('show');
            
            // Toggle icon
            const icon = this.querySelector('i');
            if (icon) {
                icon.classList.toggle('fa-bars');
                icon.classList.toggle('fa-times');
            }
        });
    }

    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        var alerts = document.querySelectorAll('.alert');
        alerts.forEach(function(alert) {
            if (alert.querySelector('.alert-close')) {
                alert.querySelector('.alert-close').click();
            } else {
                alert.style.opacity = '0';
                setTimeout(() => alert.remove(), 300);
            }
        });
    }, 5000);

    // Confirm delete actions
    var deleteButtons = document.querySelectorAll('[data-confirm]');
    deleteButtons.forEach(function(button) {
        button.addEventListener('click', function(e) {
            var message = this.getAttribute('data-confirm') || 'Êtes-vous sûr de vouloir continuer ?';
            if (!confirm(message)) {
                e.preventDefault();
            }
        });
    });

    // Form validation
    var forms = document.querySelectorAll('.needs-validation');
    forms.forEach(function(form) {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        });
    });

    // Dynamic form field filtering
    var teacherSelect = document.getElementById('id_teacher');
    var subjectSelect = document.getElementById('id_subject');
    var studentSelect = document.getElementById('id_student');
    
    if (teacherSelect && subjectSelect) {
        teacherSelect.addEventListener('change', function() {
            // This would typically make an AJAX call to filter subjects
            // For now, we'll just show a loading state
            subjectSelect.disabled = true;
            subjectSelect.innerHTML = '<option>Chargement...</option>';
            
            // Simulate AJAX call
            setTimeout(function() {
                subjectSelect.disabled = false;
                // In a real implementation, this would be populated with actual data
            }, 500);
        });
    }

    // Chart initialization for dashboard
    var chartElements = document.querySelectorAll('[data-chart]');
    chartElements.forEach(function(element) {
        var chartType = element.getAttribute('data-chart');
        var chartData = JSON.parse(element.getAttribute('data-chart-data'));
        
        var ctx = element.getContext('2d');
        new Chart(ctx, {
            type: chartType,
            data: chartData,
            options: {
                responsive: true,
                plugins: {
                    legend: {
                        position: 'top',
                    },
                    title: {
                        display: true,
                        text: element.getAttribute('data-chart-title')
                    }
                }
            }
        });
    });

    // Date picker initialization
    var dateInputs = document.querySelectorAll('input[type="date"]');
    dateInputs.forEach(function(input) {
        // Set max date to today for past dates
        if (input.classList.contains('past-only')) {
            input.max = new Date().toISOString().split('T')[0];
        }
        
        // Set min date to today for future dates
        if (input.classList.contains('future-only')) {
            input.min = new Date().toISOString().split('T')[0];
        }
    });

    // Search functionality
    var searchInputs = document.querySelectorAll('[data-search]');
    searchInputs.forEach(function(input) {
        var targetSelector = input.getAttribute('data-search');
        var targetElement = document.querySelector(targetSelector);
        
        if (targetElement) {
            input.addEventListener('input', function() {
                var searchTerm = this.value.toLowerCase();
                var items = targetElement.querySelectorAll('tr, .list-group-item');
                
                items.forEach(function(item) {
                    var text = item.textContent.toLowerCase();
                    if (text.includes(searchTerm)) {
                        item.style.display = '';
                    } else {
                        item.style.display = 'none';
                    }
                });
            });
        }
    });

    // Export to PDF functionality
    var exportButtons = document.querySelectorAll('[data-export-pdf]');
    exportButtons.forEach(function(button) {
        button.addEventListener('click', function() {
            var targetId = this.getAttribute('data-export-pdf');
            var element = document.getElementById(targetId);
            
            if (element) {
                // This would typically use a library like jsPDF or html2canvas
                // For now, we'll just show a loading state
                var originalText = this.innerHTML;
                this.innerHTML = '<span class="spinner"></span> Génération en cours...';
                this.disabled = true;
                
                // Simulate PDF generation
                setTimeout(function() {
                    button.innerHTML = originalText;
                    button.disabled = false;
                    showNotification('PDF généré avec succès (simulation)', 'success');
                }, 2000);
            }
        });
    });

    // Print functionality
    var printButtons = document.querySelectorAll('[data-print]');
    printButtons.forEach(function(button) {
        button.addEventListener('click', function() {
            var targetId = this.getAttribute('data-print');
            var element = document.getElementById(targetId);
            
            if (element) {
                var printWindow = window.open('', '_blank');
                printWindow.document.write(`
                    <html>
                        <head>
                            <title>Impression</title>
                            <style>
                                body { font-family: Arial, sans-serif; }
                                table { width: 100%; border-collapse: collapse; }
                                th, td { border: 1px solid #ddd; padding: 8px; text-align: left; }
                                th { background-color: #f2f2f2; }
                            </style>
                        </head>
                        <body>
                            ${element.innerHTML}
                        </body>
                    </html>
                `);
                printWindow.document.close();
                printWindow.print();
            }
        });
    });

    // Add smooth scroll behavior for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Add animation to elements when they come into view
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-fade-in-up');
            }
        });
    }, observerOptions);
    
    document.querySelectorAll('.card-hover, .bg-white').forEach(el => {
        observer.observe(el);
    });

    // Add keyboard navigation support
    document.addEventListener('keydown', function(e) {
        // ESC key closes mobile menu
        if (e.key === 'Escape' && mobileMenu && !mobileMenu.classList.contains('hidden')) {
            mobileMenu.classList.add('hidden');
            mobileMenu.classList.remove('show');
            
            const icon = mobileMenuButton.querySelector('i');
            if (icon) {
                icon.classList.add('fa-bars');
                icon.classList.remove('fa-times');
            }
        }
    });

    // Add loading states to buttons
    document.querySelectorAll('.btn-loading').forEach(button => {
        button.addEventListener('click', function() {
            const originalContent = this.innerHTML;
            this.disabled = true;
            this.innerHTML = '<span class="spinner"></span> Chargement...';
            
            // Simulate loading (remove this in production)
            setTimeout(() => {
                this.disabled = false;
                this.innerHTML = originalContent;
            }, 2000);
        });
    });

    // Add copy to clipboard functionality
    document.querySelectorAll('[data-copy]').forEach(element => {
        element.addEventListener('click', function() {
            const textToCopy = this.getAttribute('data-copy');
            
            if (navigator.clipboard) {
                navigator.clipboard.writeText(textToCopy).then(() => {
                    showNotification('Copié dans le presse-papiers!', 'success');
                });
            } else {
                // Fallback for older browsers
                const textArea = document.createElement('textarea');
                textArea.value = textToCopy;
                document.body.appendChild(textArea);
                textArea.select();
                document.execCommand('copy');
                document.body.removeChild(textArea);
                showNotification('Copié dans le presse-papiers!', 'success');
            }
        });
    });
});

// Utility functions
function showLoading(element) {
    element.disabled = true;
    element.innerHTML = '<span class="spinner"></span> Chargement...';
}

function hideLoading(element, originalText) {
    element.disabled = false;
    element.innerHTML = originalText;
}

function formatDate(date) {
    return new Date(date).toLocaleDateString('fr-FR');
}

function formatTime(time) {
    return new Date(`2000-01-01T${time}`).toLocaleTimeString('fr-FR', {
        hour: '2-digit',
        minute: '2-digit'
    });
}

// Notification system
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `alert animate-slide-in ${
        type === 'error' ? 'bg-danger-100 border-l-4 border-danger-500 text-danger-700' :
        type === 'success' ? 'bg-success-100 border-l-4 border-success-500 text-success-700' :
        type === 'warning' ? 'bg-warning-100 border-l-4 border-warning-500 text-warning-700' :
        'bg-primary-100 border-l-4 border-primary-500 text-primary-700'
    } p-4 mb-4 rounded relative`;
    
    notification.innerHTML = `
        <div class="flex">
            <div class="py-1">
                ${type === 'error' ? '<i class="fas fa-exclamation-circle"></i>' :
                  type === 'success' ? '<i class="fas fa-check-circle"></i>' :
                  type === 'warning' ? '<i class="fas fa-exclamation-triangle"></i>' :
                  '<i class="fas fa-info-circle"></i>'}
            </div>
            <div class="ml-3">
                <p class="text-sm">${message}</p>
            </div>
            <button class="alert-close absolute top-0 bottom-0 right-0 px-4 py-3" onclick="this.parentElement.parentElement.remove()">
                <i class="fas fa-times"></i>
            </button>
        </div>
    `;
    
    // Find or create notification container
    let container = document.querySelector('.notification-container');
    if (!container) {
        container = document.createElement('div');
        container.className = 'notification-container fixed top-4 right-4 z-50 space-y-2';
        document.body.appendChild(container);
    }
    
    container.appendChild(notification);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        notification.style.opacity = '0';
        setTimeout(() => notification.remove(), 300);
    }, 5000);
}

// AJAX helper function
function ajaxRequest(url, method, data, callback) {
    var xhr = new XMLHttpRequest();
    xhr.open(method, url, true);
    xhr.setRequestHeader('Content-Type', 'application/json');
    xhr.setRequestHeader('X-CSRFToken', getCookie('csrftoken'));
    
    xhr.onreadystatechange = function() {
        if (xhr.readyState === 4) {
            if (xhr.status === 200) {
                callback(JSON.parse(xhr.responseText));
            } else {
                console.error('AJAX Error:', xhr.status, xhr.statusText);
                showNotification('Une erreur est survenue', 'error');
            }
        }
    };
    
    xhr.send(JSON.stringify(data));
}

// Get CSRF token
function getCookie(name) {
    var cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        var cookies = document.cookie.split(';');
        for (var i = 0; i < cookies.length; i++) {
            var cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// Form validation helper
function validateForm(formId) {
    const form = document.getElementById(formId);
    if (!form) return false;
    
    const inputs = form.querySelectorAll('input[required], select[required], textarea[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.classList.add('border-danger-500');
            isValid = false;
        } else {
            input.classList.remove('border-danger-500');
        }
    });
    
    return isValid;
}

// Debounce function for search inputs
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Throttle function for scroll events
function throttle(func, limit) {
    let inThrottle;
    return function() {
        const args = arguments;
        const context = this;
        if (!inThrottle) {
            func.apply(context, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
}

// Dark mode toggle (if implemented)
function toggleDarkMode() {
    document.body.classList.toggle('dark-mode');
    localStorage.setItem('darkMode', document.body.classList.contains('dark-mode'));
}

// Initialize dark mode from localStorage
if (localStorage.getItem('darkMode') === 'true') {
    document.body.classList.add('dark-mode');
}
