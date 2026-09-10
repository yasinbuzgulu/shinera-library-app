const TourConfig = {
    tours: {
        mainOnboarding: {
            key: "main-onboarding",
            version: 1,
            steps: [
                {
                    target: '[data-tour="search-btn"]',
                    title: 'Arama Özelliği',
                    description: 'Kütüphanenizdeki veya Google Books üzerindeki kitapları buradan arayabilirsiniz.'
                },
                {
                    target: '[data-tour="add-book-btn"]',
                    title: 'Yeni Kitap Ekle',
                    description: 'Kütüphanenize yeni bir kitap eklemek için bu butonu kullanın. ISBN barkod okuyucu da içeride mevcuttur.'
                },
                {
                    target: '[data-tour="profile-btn"]',
                    title: 'Profil ve Ayarlar',
                    description: 'Uygulama temasını ve renklerini buradan değiştirebilir, istatistiklerinizi görebilirsiniz.'
                }
            ]
        }
    }
};

class SpotlightTour {
    constructor(config) {
        this.config = config;
        this.currentTour = null;
        this.currentStepIndex = 0;
        this.overlay = null;
        this.popover = null;
        this.activeTarget = null;
        this.resizeObserver = null;
        
        this.handleResize = this.handleResize.bind(this);
        this.handleKeyDown = this.handleKeyDown.bind(this);
    }

    start(tourId, force = false) {
        const tour = this.config.tours[tourId];
        if (!tour) return;

        // Check if already completed (if not forcing)
        if (!force && window.COMPLETED_TOURS && window.COMPLETED_TOURS.includes(tour.key)) {
            return;
        }

        this.currentTour = tour;
        this.currentStepIndex = 0;
        this.createOverlay();
        this.createPopover();
        
        window.addEventListener('resize', this.handleResize);
        window.addEventListener('scroll', this.handleResize, true);
        document.addEventListener('keydown', this.handleKeyDown);

        this.showStep();
    }

    createOverlay() {
        if (!this.overlay) {
            this.overlay = document.createElement('div');
            this.overlay.className = 'tour-overlay';
            document.body.appendChild(this.overlay);
        }
    }

    createPopover() {
        if (!this.popover) {
            this.popover = document.createElement('div');
            this.popover.className = 'tour-popover';
            document.body.appendChild(this.popover);
        }
    }

    showStep() {
        const step = this.currentTour.steps[this.currentStepIndex];
        const target = document.querySelector(step.target);

        if (this.activeTarget) {
            this.activeTarget.classList.remove('tour-highlight-active');
        }

        if (!target) {
            console.warn(`Tour target not found: ${step.target}`);
            // Auto skip if target not found
            this.next();
            return;
        }

        this.activeTarget = target;
        
        // Scroll into view if needed
        target.scrollIntoView({ behavior: 'smooth', block: 'center', inline: 'center' });

        setTimeout(() => {
            target.classList.add('tour-highlight-active');
            this.renderPopoverContent(step);
            this.positionPopover();
            this.popover.classList.add('tour-popover-visible');
        }, 300); // Wait for scroll
    }

    renderPopoverContent(step) {
        const isFirst = this.currentStepIndex === 0;
        const isLast = this.currentStepIndex === this.currentTour.steps.length - 1;
        
        this.popover.innerHTML = `
            <div class="tour-popover-header">
                <span class="tour-step-indicator">${this.currentStepIndex + 1} / ${this.currentTour.steps.length}</span>
                <button class="tour-close-btn" onclick="window.SpotlightManager.skip()">&times;</button>
            </div>
            <h3 class="tour-title">${step.title}</h3>
            <p class="tour-description">${step.description}</p>
            <div class="tour-footer">
                <button class="tour-btn tour-btn-skip" onclick="window.SpotlightManager.skip()">Atla</button>
                <div style="display:flex; gap:8px;">
                    ${!isFirst ? `<button class="tour-btn tour-btn-prev" onclick="window.SpotlightManager.prev()">Geri</button>` : ''}
                    <button class="tour-btn tour-btn-next" onclick="window.SpotlightManager.next()">${isLast ? 'Bitir' : 'İleri'}</button>
                </div>
            </div>
        `;
    }

    positionPopover() {
        if (!this.activeTarget || !this.popover) return;

        const rect = this.activeTarget.getBoundingClientRect();
        const popoverRect = this.popover.getBoundingClientRect();
        const padding = 12; // Gap between target and popover

        let top = 0;
        let left = 0;

        // Try placing bottom first
        if (rect.bottom + padding + popoverRect.height < window.innerHeight) {
            top = rect.bottom + padding;
            left = rect.left + (rect.width / 2) - (popoverRect.width / 2);
        } 
        // Try placing top
        else if (rect.top - padding - popoverRect.height > 0) {
            top = rect.top - padding - popoverRect.height;
            left = rect.left + (rect.width / 2) - (popoverRect.width / 2);
        }
        // Try placing right
        else if (rect.right + padding + popoverRect.width < window.innerWidth) {
            top = rect.top + (rect.height / 2) - (popoverRect.height / 2);
            left = rect.right + padding;
        }
        // Try placing left
        else {
            top = rect.top + (rect.height / 2) - (popoverRect.height / 2);
            left = rect.left - padding - popoverRect.width;
        }

        // Bound to window
        left = Math.max(10, Math.min(left, window.innerWidth - popoverRect.width - 10));
        top = Math.max(10, Math.min(top, window.innerHeight - popoverRect.height - 10));

        this.popover.style.top = `${top + window.scrollY}px`;
        this.popover.style.left = `${left + window.scrollX}px`;
    }

    next() {
        if (this.currentStepIndex < this.currentTour.steps.length - 1) {
            this.popover.classList.remove('tour-popover-visible');
            this.currentStepIndex++;
            this.showStep();
        } else {
            this.finish();
        }
    }

    prev() {
        if (this.currentStepIndex > 0) {
            this.popover.classList.remove('tour-popover-visible');
            this.currentStepIndex--;
            this.showStep();
        }
    }

    skip() {
        this.syncState('dismissed');
        this.close();
    }

    finish() {
        this.syncState('completed');
        this.close();
    }

    close() {
        if (this.activeTarget) {
            this.activeTarget.classList.remove('tour-highlight-active');
            this.activeTarget = null;
        }
        if (this.overlay) {
            this.overlay.remove();
            this.overlay = null;
        }
        if (this.popover) {
            this.popover.remove();
            this.popover = null;
        }

        window.removeEventListener('resize', this.handleResize);
        window.removeEventListener('scroll', this.handleResize, true);
        document.removeEventListener('keydown', this.handleKeyDown);
        this.currentTour = null;
    }

    handleResize() {
        if (this.currentTour) {
            this.positionPopover();
        }
    }

    handleKeyDown(e) {
        if (e.key === 'Escape') {
            this.skip();
        } else if (e.key === 'ArrowRight') {
            this.next();
        } else if (e.key === 'ArrowLeft') {
            this.prev();
        }
    }

    syncState(status) {
        if (!this.currentTour || !window.TOUR_UPDATE_URL) return;

        fetch(window.TOUR_UPDATE_URL, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': window.CSRF_TOKEN
            },
            body: JSON.stringify({
                tour_key: this.currentTour.key,
                version: this.currentTour.version,
                status: status
            })
        }).catch(err => console.error("Error saving tour state", err));

        // Update local state to avoid re-triggering
        if (window.COMPLETED_TOURS && !window.COMPLETED_TOURS.includes(this.currentTour.key)) {
            window.COMPLETED_TOURS.push(this.currentTour.key);
        }
    }
}

// Expose globally
window.SpotlightManager = new SpotlightTour(TourConfig);

// Auto-start on load if conditions match
document.addEventListener('DOMContentLoaded', () => {
    // Small delay to ensure UI is ready
    setTimeout(() => {
        window.SpotlightManager.start('mainOnboarding');
    }, 1000);
});
