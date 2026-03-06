// Main JavaScript for Adera

// Wait for DOM to load
document.addEventListener('DOMContentLoaded', function() {
    
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'))
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl)
    });
    
    // Auto-hide alerts after 5 seconds
    setTimeout(function() {
        var alerts = document.querySelectorAll('.alert');
        alerts.forEach(function(alert) {
            var bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);
    
    // Confirm delete actions
    var deleteButtons = document.querySelectorAll('.confirm-delete');
    deleteButtons.forEach(function(button) {
        button.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to delete this?')) {
                e.preventDefault();
            }
        });
    });
    
    // Password strength indicator
    var passwordInput = document.getElementById('id_password1');
    if (passwordInput) {
        passwordInput.addEventListener('input', function() {
            var strength = checkPasswordStrength(this.value);
            displayPasswordStrength(strength);
        });
    }
    
});

// Password strength checker
function checkPasswordStrength(password) {
    var strength = 0;
    
    if (password.length >= 8) strength++;
    if (password.match(/[a-z]+/)) strength++;
    if (password.match(/[A-Z]+/)) strength++;
    if (password.match(/[0-9]+/)) strength++;
    if (password.match(/[$@#&!]+/)) strength++;
    
    return strength;
}

// Display password strength
function displayPasswordStrength(strength) {
    var meter = document.getElementById('password-strength');
    if (!meter) return;
    
    var strengthText = ['Very Weak', 'Weak', 'Fair', 'Good', 'Strong'];
    var strengthColor = ['#dc3545', '#dc3545', '#ffc107', '#0d6efd', '#198754'];
    
    meter.style.width = (strength * 20) + '%';
    meter.textContent = strengthText[strength - 1] || '';
    meter.style.backgroundColor = strengthColor[strength - 1] || '#dc3545';
}

// Format currency (ETB)
function formatETB(amount) {
    return 'ETB ' + parseFloat(amount).toFixed(2);
}

// Calculate total hours between two times
function calculateHours(startTime, endTime) {
    var start = new Date('1970-01-01T' + startTime + 'Z');
    var end = new Date('1970-01-01T' + endTime + 'Z');
    var diff = (end - start) / 1000 / 60 / 60; // Convert to hours
    return Math.max(0, diff);
}

// Live search for caregivers
function searchCaregivers() {
    var input = document.getElementById('search-input');
    var filter = input.value.toUpperCase();
    var cards = document.querySelectorAll('.caregiver-card');
    
    cards.forEach(function(card) {
        var title = card.querySelector('.card-title');
        if (title) {
            var textValue = title.textContent || title.innerText;
            if (textValue.toUpperCase().indexOf(filter) > -1) {
                card.style.display = '';
            } else {
                card.style.display = 'none';
            }
        }
    });
}
