// Advanced Search functionality
class AdvancedSearch {
    constructor() {
        this.searchInput = document.getElementById('searchInput');
        this.suggestionsContainer = document.getElementById('searchSuggestions');
        this.resultsGrid = document.getElementById('resultsGrid');
        this.loadingState = document.getElementById('loadingState');
        this.noResults = document.getElementById('noResults');
        this.resultsCount = document.getElementById('resultsCount');
        this.searchTimeout = null;
        this.currentQuery = '';
        this.init();
    }

    init() {
        // Search input event
        this.searchInput.addEventListener('input', (e) => {
            this.handleSearchInput(e.target.value);
        });

        // Filter change events
        document.getElementById('categoryFilter').addEventListener('change', () => this.performSearch());
        document.getElementById('durationFilter').addEventListener('change', () => this.performSearch());
        document.getElementById('dateFilter').addEventListener('change', () => this.performSearch());
        document.getElementById('premiumFilter').addEventListener('change', () => this.performSearch());
        document.getElementById('freeFilter').addEventListener('change', () => this.performSearch());
        document.getElementById('sortFilter').addEventListener('change', () => this.performSearch());

        // Clear filters
        document.getElementById('clearFilters').addEventListener('click', () => this.clearFilters());

        // Load initial results if query exists
        const urlParams = new URLSearchParams(window.location.search);
        const query = urlParams.get('q');
        if (query) {
            this.searchInput.value = query;
            this.performSearch();
        }

        // Close suggestions when clicking outside
        document.addEventListener('click', (e) => {
            if (!this.searchInput.contains(e.target) && !this.suggestionsContainer.contains(e.target)) {
                this.suggestionsContainer.classList.remove('active');
            }
        });
    }

    handleSearchInput(query) {
        clearTimeout(this.searchTimeout);
        this.currentQuery = query;

        if (query.length < 2) {
            this.suggestionsContainer.classList.remove('active');
            return;
        }

        this.searchTimeout = setTimeout(() => {
            this.loadSuggestions(query);
        }, 300);
    }
