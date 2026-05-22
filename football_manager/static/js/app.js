// Football Manager - Main JavaScript

// Auto-dismiss alerts
document.querySelectorAll('.alert').forEach(alert => {
    setTimeout(() => {
        const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
        if (bsAlert) bsAlert.close();
    }, 4000);
});

// Tooltip initialization
document.querySelectorAll('[title]').forEach(el => {
    new bootstrap.Tooltip(el, { placement: 'top', trigger: 'hover' });
});
