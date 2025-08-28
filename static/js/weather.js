// Weather Dashboard JavaScript for automatic updates and interactivity

class WeatherDashboard {
    constructor() {
        this.updateInterval = 30 * 60 * 1000; // 30 minutes
        this.lastUpdateTime = null;
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.updateLastUpdatedTime();
        this.calculateSummaryStats();
        this.startAutoRefresh();
    }

    setupEventListeners() {
        // Refresh button
        const refreshBtn = document.getElementById('refresh-btn');
        if (refreshBtn) {
            refreshBtn.addEventListener('click', () => this.refreshWeatherData());
        }

        // City card click for detailed view
        document.querySelectorAll('.weather-card').forEach(card => {
            card.addEventListener('click', (e) => {
                if (!e.target.closest('a')) {
                    const city = card.dataset.city;
                    window.location.href = `/weather/${city}`;
                }
            });
        });
    }

    updateLastUpdatedTime() {
        const now = new Date();
        this.lastUpdateTime = now;
        const timeElement = document.getElementById('update-time');
        if (timeElement) {
            timeElement.textContent = now.toLocaleTimeString();
        }
    }

    calculateSummaryStats() {
        const cards = document.querySelectorAll('.weather-card');
        let totalTemp = 0;
        let totalHumidity = 0;
        let validTempCount = 0;
        let validHumidityCount = 0;

        cards.forEach(card => {
            const tempElement = card.querySelector('.temp-value');
            const humidityElement = card.querySelector('.detail-item:nth-child(2) .detail-value');
            
            if (tempElement && tempElement.textContent !== '--') {
                totalTemp += parseFloat(tempElement.textContent);
                validTempCount++;
            }
            
            if (humidityElement && humidityElement.textContent !== '--') {
                totalHumidity += parseFloat(humidityElement.textContent);
                validHumidityCount++;
            }
        });

        const avgTemp = validTempCount > 0 ? (totalTemp / validTempCount).toFixed(1) : '--';
        const avgHumidity = validHumidityCount > 0 ? Math.round(totalHumidity / validHumidityCount) : '--';

        document.getElementById('avg-temp').textContent = `${avgTemp} °C`;
        document.getElementById('avg-humidity').textContent = `${avgHumidity} %`;
    }

    async refreshWeatherData() {
        const refreshBtn = document.getElementById('refresh-btn');
        const originalText = refreshBtn.textContent;
        
        try {
            // Show loading state
            refreshBtn.disabled = true;
            refreshBtn.textContent = '🔄 Refreshing...';
            refreshBtn.classList.add('loading');

            // Make API call to refresh data
            const response = await fetch('/api/weather/refresh');
            const result = await response.json();

            if (response.ok) {
                // Show success message
                this.showToast('Weather data refreshed successfully!', 'success');
                
                // Update the page with new data
                this.updateLastUpdatedTime();
                
                // Reload the page to show updated data
                setTimeout(() => {
                    window.location.reload();
                }, 1000);
            } else {
                throw new Error(result.error || 'Failed to refresh data');
            }

        } catch (error) {
            console.error('Error refreshing weather data:', error);
            this.showToast('Failed to refresh weather data. Please try again.', 'error');
        } finally {
            // Restore button state
            refreshBtn.disabled = false;
            refreshBtn.textContent = originalText;
            refreshBtn.classList.remove('loading');
        }
    }

    startAutoRefresh() {
        // Auto-refresh every 30 minutes
        setInterval(() => {
            this.refreshWeatherData();
        }, this.updateInterval);

        // Also refresh when page becomes visible again
        document.addEventListener('visibilitychange', () => {
            if (!document.hidden) {
                const timeSinceLastUpdate = Date.now() - this.lastUpdateTime;
                if (timeSinceLastUpdate > this.updateInterval) {
                    this.refreshWeatherData();
                }
            }
        });
    }

    showToast(message, type = 'info') {
        // Create toast element
        const toast = document.createElement('div');
        toast.className = `toast toast-${type}`;
        toast.innerHTML = `
            <span class="toast-message">${message}</span>
            <button class="toast-close">×</button>
        `;

        // Add styles
        toast.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            background: ${type === 'error' ? '#f8d7da' : type === 'success' ? '#d4edda' : '#d1ecf1'};
            color: ${type === 'error' ? '#721c24' : type === 'success' ? '#155724' : '#0c5460'};
            padding: 1rem;
            border-radius: 8px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            z-index: 10000;
            display: flex;
            align-items: center;
            gap: 1rem;
            max-width: 400px;
            animation: slideIn 0.3s ease;
        `;

        // Close button
        const closeBtn = toast.querySelector('.toast-close');
        closeBtn.style.cssText = `
            background: none;
            border: none;
            font-size: 1.2rem;
            cursor: pointer;
            padding: 0;
            margin: 0;
        `;
        closeBtn.addEventListener('click', () => toast.remove());

        // Add to page
        document.body.appendChild(toast);

        // Auto remove after 5 seconds
        setTimeout(() => {
            if (toast.parentNode) {
                toast.remove();
            }
        }, 5000);

        // Add CSS animation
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
        `;
        document.head.appendChild(style);
    }
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new WeatherDashboard();
});

// Add loading styles
const style = document.createElement('style');
style.textContent = `
    .btn.loading {
        opacity: 0.7;
        pointer-events: none;
    }
    
    .weather-card {
        cursor: pointer;
        transition: all 0.2s ease;
    }
    
    .weather-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
    }
`;
document.head.appendChild(style);
