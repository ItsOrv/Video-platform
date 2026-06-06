// Video Preview on Hover functionality
class VideoPreview {
    constructor() {
        this.previewContainer = null;
        this.currentVideo = null;
        this.previewTimeout = null;
        this.init();
    }

    init() {
        // Create preview container
        this.createPreviewContainer();
        
        // Attach event listeners to all video cards
        document.querySelectorAll('.video-card').forEach(card => {
            this.attachPreviewEvents(card);
        });
    }

    createPreviewContainer() {
        this.previewContainer = document.createElement('div');
        this.previewContainer.id = 'videoPreview';
        this.previewContainer.className = 'fixed z-50 pointer-events-none opacity-0 transition-opacity duration-300';
        this.previewContainer.innerHTML = `
            <div class="glass-effect rounded-2xl overflow-hidden shadow-2xl" style="width: 320px;">
                <div class="relative aspect-video bg-black">
                    <video class="w-full h-full object-cover" muted preload="metadata"></video>
                    <div class="absolute inset-0 bg-gradient-to-t from-black/90 via-transparent to-transparent p-4 flex flex-col justify-end">
                        <h4 class="text-sm font-bold mb-1 line-clamp-2"></h4>
                        <div class="flex items-center justify-between text-xs text-gray-400">
                            <span class="views-count"></span>
                            <span class="duration"></span>
                        </div>
                    </div>
                </div>
                <div class="p-3 bg-white/5">
                    <p class="text-xs text-gray-300 line-clamp-2 description"></p>
                    <div class="flex items-center justify-between mt-2">
                        <span class="text-xs text-gray-400 uploader"></span>
                        <span class="text-xs text-gray-400 date"></span>
                    </div>
                </div>
            </div>
        `;
        document.body.appendChild(this.previewContainer);
    }

    attachPreviewEvents(card) {
        const videoId = card.dataset.videoId || card.dataset.videoSrc;
        if (!videoId) return;

        card.addEventListener('mouseenter', (e) => {
            this.showPreview(card, e);
