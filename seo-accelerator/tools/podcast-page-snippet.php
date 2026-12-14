<?php
function bemarketing_podcast_redesign() {
    if (!is_page(9821)) return;
    ?>
    <style>
    #hot-honey { scroll-margin-top: 110px; }
    #bl-guides li, #bl-guides li a { color: #1a1a1a !important; }
    #bl-guides li a { text-decoration: underline; text-decoration-color: #F7941D; text-underline-offset: 3px; }
    #bl-guides li a:hover { color: #F7941D !important; }
    @media (max-width: 640px) { #bl-guides ul { columns: 1 !important; } #bl-guides { padding-left: 20px !important; padding-right: 20px !important; } }
    /* === beLine Podcast Page Redesign - Trademarke-Inspired === */

    /* --- HIDE ORIGINAL ELEMENTOR CONTENT --- */
    .elementor-9821 > .elementor-element {
        display: none !important;
    }

    /* --- SHOW OUR NEW CONTENT --- */
    #beline-redesign {
        display: block !important;
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
        color: #ffffff;
        line-height: 1.6;
        overflow-x: hidden;
    }
    #beline-redesign *, #beline-redesign *::before, #beline-redesign *::after {
        box-sizing: border-box;
    }
    #beline-redesign img { max-width: 100%; height: auto; }
    #beline-redesign a { text-decoration: none; color: inherit; }

    /* --- HERO SECTION --- */
    .bl-hero {
        background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 50%, #1a1a1a 100%);
        padding: 140px 40px 70px;
        text-align: center;
        position: relative;
        overflow: hidden;
        min-height: 560px;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .bl-hero::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(ellipse at 30% 50%, rgba(247,148,29,0.08) 0%, transparent 50%),
                    radial-gradient(ellipse at 70% 50%, rgba(247,148,29,0.05) 0%, transparent 50%);
        pointer-events: none;
    }
    .bl-hero-inner {
        max-width: 900px;
        margin: 0 auto;
        position: relative;
        z-index: 2;
    }
    .bl-hero-badge {
        display: inline-block;
        color: #F7941D;
        font-size: 15px;
        font-weight: 600;
        letter-spacing: 3px;
        text-transform: uppercase;
        margin-bottom: 20px;
    }
    .bl-hero h1 {
        font-size: 52px;
        font-weight: 900;
        line-height: 1.1;
        margin: 0 0 20px;
        text-transform: uppercase;
        letter-spacing: -0.5px;
        color: #ffffff;
    }
    .bl-hero h1 .bl-highlight {
        color: #F7941D;
    }
    .bl-hero-subtitle {
        font-size: 18px;
        color: rgba(255,255,255,0.75);
        max-width: 650px;
        margin: 0 auto 35px;
        line-height: 1.7;
    }
    .bl-hero-ctas {
        display: flex;
        gap: 16px;
        justify-content: center;
        flex-wrap: wrap;
    }
    .bl-btn-primary {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: #F7941D;
        color: #1a1a1a;
        padding: 14px 32px;
        border-radius: 50px;
        font-size: 16px;
        font-weight: 700;
        transition: all 0.3s ease;
        border: 2px solid #F7941D;
    }
    .bl-btn-primary:hover {
        background: #e5850f;
        border-color: #e5850f;
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(247,148,29,0.3);
    }
    .bl-btn-secondary {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        background: transparent;
        color: #ffffff;
        padding: 14px 32px;
        border-radius: 50px;
        font-size: 16px;
        font-weight: 700;
        border: 2px solid rgba(255,255,255,0.4);
        transition: all 0.3s ease;
    }
    .bl-btn-secondary:hover {
        border-color: #F7941D;
        color: #F7941D;
        transform: translateY(-2px);
    }

    /* --- LATEST EPISODE SECTION --- */
    .bl-latest {
        background: #ffffff;
        padding: 70px 40px;
    }
    .bl-latest-inner {
        max-width: 1100px;
        margin: 0 auto;
    }
    .bl-section-label {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 8px;
    }
    .bl-section-label::before {
        content: '';
        width: 4px;
        height: 28px;
        background: #F7941D;
        border-radius: 2px;
    }
    .bl-section-label span {
        font-size: 28px;
        font-weight: 900;
        text-transform: uppercase;
        color: #1a1a1a;
        letter-spacing: -0.3px;
    }
    .bl-latest-desc {
        color: #666;
        font-size: 16px;
        margin: 0 0 40px 16px;
    }
    .bl-latest-feature {
        display: grid;
        grid-template-columns: 1.1fr 0.9fr;
        gap: 40px;
        align-items: center;
    }
    .bl-latest-video {
        position: relative;
        width: 100%;
        padding-bottom: 56.25%;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 10px 40px rgba(0,0,0,0.15);
    }
    .bl-latest-video iframe {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        border: none;
    }
    .bl-latest-info {
        color: #1a1a1a;
    }
    .bl-latest-info .bl-ep-tag {
        display: inline-block;
        background: #F7941D;
        color: #1a1a1a;
        font-size: 12px;
        font-weight: 700;
        padding: 4px 12px;
        border-radius: 20px;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 16px;
    }
    .bl-latest-info h3 {
        font-size: 28px;
        font-weight: 800;
        line-height: 1.25;
        margin: 0 0 12px;
        color: #1a1a1a;
    }
    .bl-latest-info .bl-ep-desc {
        color: #555;
        font-size: 15px;
        line-height: 1.7;
        margin-bottom: 24px;
    }
    .bl-watch-link {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        color: #F7941D;
        font-weight: 700;
        font-size: 16px;
        transition: gap 0.3s ease;
    }
    .bl-watch-link:hover {
        gap: 12px;
        color: #e5850f;
    }

    /* --- EPISODES GRID --- */
    .bl-episodes {
        background: #f5f5f5;
        padding: 70px 40px;
    }
    .bl-episodes-inner {
        max-width: 1100px;
        margin: 0 auto;
    }
    .bl-episodes-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 28px;
        margin-top: 40px;
    }
    .bl-episode-card {
        background: #1a1a1a;
        border-radius: 12px;
        overflow: hidden;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .bl-episode-card:hover {
        transform: translateY(-6px);
        box-shadow: 0 15px 40px rgba(0,0,0,0.2);
    }
    .bl-episode-card .bl-card-thumb {
        position: relative;
        width: 100%;
        padding-bottom: 56.25%;
        overflow: hidden;
    }
    .bl-episode-card .bl-card-thumb img {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        object-fit: cover;
        transition: transform 0.4s ease;
    }
    .bl-episode-card:hover .bl-card-thumb img {
        transform: scale(1.05);
    }
    .bl-card-thumb .bl-play-icon {
        position: absolute;
        top: 50%;
        left: 50%;
        transform: translate(-50%, -50%);
        width: 50px;
        height: 50px;
        background: rgba(247,148,29,0.9);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        opacity: 0;
        transition: opacity 0.3s ease;
    }
    .bl-episode-card:hover .bl-play-icon {
        opacity: 1;
    }
    .bl-play-icon svg {
        width: 20px;
        height: 20px;
        fill: #1a1a1a;
        margin-left: 3px;
    }
    .bl-card-body {
        padding: 20px;
    }
    .bl-card-body h4 {
        font-size: 16px;
        font-weight: 800;
        text-transform: uppercase;
        line-height: 1.35;
        margin: 0 0 16px;
        color: #ffffff;
        min-height: 65px;
    }
    .bl-card-footer {
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .bl-card-footer .bl-ep-link {
        color: #ffffff;
        font-size: 14px;
        font-weight: 600;
        display: inline-flex;
        align-items: center;
        gap: 6px;
        transition: color 0.3s ease, gap 0.3s ease;
    }
    .bl-card-footer .bl-ep-link:hover {
        color: #F7941D;
        gap: 10px;
    }

    /* --- ABOUT SECTION --- */
    .bl-about {
        background: #1a1a1a;
        padding: 80px 40px;
    }
    .bl-about-inner {
        max-width: 1100px;
        margin: 0 auto;
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 60px;
        align-items: center;
    }
    .bl-about-img {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 15px 40px rgba(0,0,0,0.3);
    }
    .bl-about-img img {
        width: 100%;
        display: block;
    }
    .bl-about-text h2 {
        font-size: 36px;
        font-weight: 900;
        text-transform: uppercase;
        color: #F7941D;
        margin: 0 0 16px;
        line-height: 1.2;
    }
    .bl-about-text .bl-divider {
        width: 60px;
        height: 4px;
        background: #F7941D;
        border-radius: 2px;
        margin-bottom: 24px;
    }
    .bl-about-text p {
        color: rgba(255,255,255,0.8);
        font-size: 16px;
        line-height: 1.8;
        margin-bottom: 16px;
    }
    .bl-about-text p strong {
        color: #ffffff;
    }

    /* --- GUEST FORM SECTION --- */
    .bl-guest {
        background: #ffffff;
        padding: 80px 40px;
    }
    .bl-guest-inner {
        max-width: 700px;
        margin: 0 auto;
        text-align: center;
    }
    .bl-guest h2 {
        font-size: 36px;
        font-weight: 900;
        color: #1a1a1a;
        margin: 0 0 12px;
    }
    .bl-guest h2 .bl-highlight {
        color: #F7941D;
    }
    .bl-guest .bl-guest-desc {
        color: #666;
        font-size: 16px;
        margin-bottom: 40px;
    }
    .bl-guest-form {
        text-align: left;
    }
    .bl-guest-form .bl-form-row {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 16px;
        margin-bottom: 16px;
    }
    .bl-guest-form input,
    .bl-guest-form textarea {
        width: 100%;
        padding: 14px 18px;
        border: 2px solid #e0e0e0;
        border-radius: 8px;
        font-size: 15px;
        font-family: inherit;
        transition: border-color 0.3s ease;
        background: #fafafa;
        color: #333;
    }
    .bl-guest-form input:focus,
    .bl-guest-form textarea:focus {
        outline: none;
        border-color: #F7941D;
        background: #fff;
    }
    .bl-guest-form textarea {
        min-height: 120px;
        resize: vertical;
    }
    .bl-guest-form .bl-form-full {
        margin-bottom: 16px;
    }
    .bl-guest-form button {
        display: block;
        width: 100%;
        padding: 16px;
        background: #F7941D;
        color: #1a1a1a;
        border: none;
        border-radius: 50px;
        font-size: 17px;
        font-weight: 700;
        cursor: pointer;
        transition: all 0.3s ease;
        margin-top: 8px;
    }
    .bl-guest-form button:hover {
        background: #e5850f;
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(247,148,29,0.3);
    }

    /* --- STREAMING SECTION --- */
    .bl-streaming {
        background: #1a1a1a;
        padding: 50px 40px;
        text-align: center;
    }
    .bl-streaming h3 {
        font-size: 22px;
        font-weight: 800;
        text-transform: uppercase;
        color: #ffffff;
        margin: 0 0 24px;
        letter-spacing: 1px;
    }
    .bl-streaming-icons {
        display: flex;
        justify-content: center;
        gap: 24px;
        flex-wrap: wrap;
    }
    .bl-streaming-icons a {
        display: flex;
        align-items: center;
        gap: 10px;
        background: rgba(255,255,255,0.08);
        padding: 12px 24px;
        border-radius: 50px;
        color: #ffffff;
        font-weight: 600;
        font-size: 14px;
        transition: all 0.3s ease;
        border: 1px solid rgba(255,255,255,0.1);
    }
    .bl-streaming-icons a:hover {
        background: #F7941D;
        color: #1a1a1a;
        border-color: #F7941D;
        transform: translateY(-2px);
    }
    .bl-streaming-icons a svg {
        width: 22px;
        height: 22px;
        fill: currentColor;
    }

    /* --- RESPONSIVE --- */
    @media (max-width: 960px) {
        .bl-hero h1 { font-size: 38px; }
        .bl-hero { padding: 120px 24px 50px; min-height: 440px; }
        .bl-episodes-grid { grid-template-columns: repeat(2, 1fr); gap: 20px; }
        .bl-latest-feature { grid-template-columns: 1fr; }
        .bl-about-inner { grid-template-columns: 1fr; gap: 30px; }
    }
    @media (max-width: 640px) {
        .bl-hero h1 { font-size: 28px; }
        .bl-hero-badge { font-size: 12px; }
        .bl-hero-subtitle { font-size: 15px; }
        .bl-hero { padding: 100px 20px 40px; min-height: auto; }
        .bl-episodes-grid { grid-template-columns: 1fr; }
        .bl-hero-ctas { flex-direction: column; align-items: center; }
        .bl-btn-primary, .bl-btn-secondary { width: 100%; max-width: 280px; justify-content: center; }
        .bl-section-label span { font-size: 22px; }
        .bl-latest-info h3 { font-size: 22px; }
        .bl-about-text h2 { font-size: 28px; }
        .bl-guest h2 { font-size: 28px; }
        .bl-guest-form .bl-form-row { grid-template-columns: 1fr; }
        .bl-card-body h4 { min-height: auto; }
    }
    </style>

    <section class="bl-latest" id="bl-guides" style="padding-top:40px;padding-bottom:50px"><div class="bl-latest-inner">
        <div class="bl-section-label"><span>Episode Guides</span></div>
        <p class="bl-latest-desc" style="margin-bottom:18px">Takeaways, quotes and answers from our guest episodes.</p>
        <ul style="margin:0 0 0 16px;padding-left:20px;columns:2;column-gap:40px;font-size:16px;line-height:1.9"><li><a href="/beline-podcast/kj-doors-rebranding-scaling-trades-business/">Rebranding and Scaling a 40-Year Trades Business, with KJ Doors</a></li><li><a href="/beline-podcast/hatch-ai-dormant-leads-booked-appointments/">Turn Dormant Leads Into Booked Appointments With AI, with Hatch</a></li><li><a href="/beline-podcast/porter-family-exteriors-customer-lifetime-value/">The Truth About Customer Lifetime Value, with Porter Family Exteriors</a></li><li><a href="/beline-podcast/mechanical-one-wasted-marketing-budget/">Why 50% of Your Marketing Budget Is Wasted, with Mechanical One</a></li><li><a href="/beline-podcast/diana-mitrea-master-your-marketing-agencies/">Master Your Marketing Agencies, with Diana Mitrea</a></li><li><a href="/beline-podcast/kerri-raynor-scaling-trades-business/">The Hard Truth About Scaling a Trades Business, with Kerri Raynor</a></li><li><a href="/beline-podcast/pullman-plumbing-family-owned-business/">Building a Family Owned Business, with Pullman Plumbing</a></li><li><a href="/beline-podcast/dan-namerow-building-selling-a-business/">Building and Selling a Business for a 12X Return, with Dan Namerow</a></li><li><a href="/beline-podcast/hot-honey-video-marketing-shooting-brake-productions/">Video Marketing for Contractors, with Shooting Brake Productions</a></li></ul>
    </div></section>
    <script>
    document.addEventListener('DOMContentLoaded', function() {
        // Only run on podcast page
        var pageEl = document.querySelector('.elementor-9821');
        if (!pageEl) return;

        // Episode data
        var episodes = [{"id": "-GqswwBS0u8", "title": "How to Audit Your Budget to Scale in 2027 | Marketing Budget Series: Part 1", "guest": "", "ep": ""}, {"id": "Hpwdf7rZLf8", "title": "Every Home Service Business Needs to Know This | beLine Update", "guest": "", "ep": ""}, {"id": "hfii-yfjV6s", "title": "Rebranding and Scaling a 40-Year Trades Business (ft. KJ Doors)", "guest": "", "ep": ""}, {"id": "7IK43D1yexw", "title": "Yelp Just Bought Into the AI Game", "guest": "", "ep": ""}, {"id": "131xGpaIVYA", "title": "Turn Dormant Leads Into Booked Appointments With AI (ft. Hatch)", "guest": "", "ep": ""}, {"id": "MmDUCgiADqo", "title": "The Truth About Customer Lifetime Value (ft. Porter Family Exteriors)", "guest": "", "ep": ""}, {"id": "yZUr-sD-7P0", "title": "Why 50% of Your Marketing Budget is Wasted (ft. Mechanical One)", "guest": "", "ep": ""}, {"id": "469PMiJ7Yz0", "title": "Master Your Marketing Agencies (ft. Diana Mitrea)", "guest": "", "ep": ""}, {"id": "NQT4Z56noB8", "title": "Marketing vs. Sales: Why You Can't Have One Without the Other", "guest": "", "ep": ""}, {"id": "E6GTeUx4_8U", "title": "The Hard Truth About Scaling a Trades Business (ft. Kerri Raynor)", "guest": "", "ep": ""}, {"id": "mvebMZooYik", "title": "Building a Family Owned Business (ft. Pullman Plumbing)", "guest": "", "ep": ""}, {"id": "wZ1OsMCfQHM", "title": "Building and Selling a Business for a 12X Return (ft. Dan Namerow)", "guest": "", "ep": ""}, {"id": "mXd6NW1DCl0", "title": "The Only Video Strategy You Need to Grow", "guest": "", "ep": ""}, {"id": "Dj7jjIU5sjw", "title": "Your Google Profile is at Risk (New Update)", "guest": "", "ep": ""}, {"id": "iQBdQ5L77W8", "title": "The 1% Mindset: Why You Need to be Obsessed With Entrepreneurship (ft. Rutter Roofing)", "guest": "", "ep": ""}, {"id": "Gobq8Jotv5o", "title": "The #1 Mistake Entrepreneurs Make When Scaling (ft. TalentFuze)", "guest": "", "ep": ""}, {"id": "LzQP1zv4vTo", "title": "Scaling a Business Nationwide in 6 Years (ft. Addilan Group)", "guest": "", "ep": ""}, {"id": "OZ6RQkf1TjM", "title": "The Secret to Trust in Healthcare Marketing (ft. Sobriety Solutions)", "guest": "", "ep": ""}];
        var hotHoney = [{"id": "WqQlpm1FZ-0", "title": "The Biggest Content Strategy Mistake", "published": "2026-10-20T21:02:18Z", "clip": true}, {"id": "siwm-Ew2vIw", "title": "Surviving The Spiciest Sauce Ever (ft. Shooting Brake Productions) | Hot Honey Ep. 6", "published": "2026-10-15T14:50:19Z", "clip": false}, {"id": "IrNs13WRm38", "title": "Preparing for Fall Marketing", "published": "2026-09-30T15:53:56Z", "clip": true}, {"id": "SyuCIj680OY", "title": "Can Sales Survive Without Marketing? | Hot Honey Ep. 5", "published": "2026-09-09T16:38:39Z", "clip": false}, {"id": "EzXIwuPOgQk", "title": "How to Reach Your Marketing Audience While Eating Spicy Tenders", "published": "2026-08-09T14:00:10Z", "clip": false}, {"id": "irjeh9vCkHg", "title": "We Ate Super Spicy Chicken to Save Your 2026 Marketing Strategy | Hot Honey Ep. 3", "published": "2026-05-26T22:03:51Z", "clip": false}, {"id": "YbJSPKihKxo", "title": "Eating Spicy Tenders While Talking Social Media | Hot Honey Ep. 2", "published": "2026-03-11T20:56:21Z", "clip": false}, {"id": "MVyn5_nuAWY", "title": "These Spicy Tenders Melt Our Faces Off | Hot Honey Ep. 1", "published": "2026-02-12T00:00:06Z", "clip": false}];
        var safe = function(v) { return String(v || '').replace(/[&<>"']/g, function(c) { return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); };
        // Episodes that have their own page on this site link there instead of to YouTube (added Dec 14, 2026, claude-seo).
        var epPages = {"hfii-yfjV6s": "kj-doors-rebranding-scaling-trades-business", "131xGpaIVYA": "hatch-ai-dormant-leads-booked-appointments", "MmDUCgiADqo": "porter-family-exteriors-customer-lifetime-value", "yZUr-sD-7P0": "mechanical-one-wasted-marketing-budget", "469PMiJ7Yz0": "diana-mitrea-master-your-marketing-agencies", "E6GTeUx4_8U": "kerri-raynor-scaling-trades-business", "mvebMZooYik": "pullman-plumbing-family-owned-business", "wZ1OsMCfQHM": "dan-namerow-building-selling-a-business", "siwm-Ew2vIw": "hot-honey-video-marketing-shooting-brake-productions"};
        var epLink = function(id) { return epPages[id] ? 'href="/beline-podcast/' + epPages[id] + '/"' : 'href="https://www.youtube.com/watch?v=' + id + '" target="_blank" rel="noopener"'; };
        async function loadEpisodes() {
            async function loadSeries(path, fallback) {
                try {
                    var response = await fetch(path, {signal: AbortSignal.timeout(15000)});
                    if (response.ok) {
                        var fresh = await response.json();
                        if (Array.isArray(fresh) && fresh.length && fresh.every(function(e){return /^[A-Za-z0-9_-]{11}$/.test(e.id) && typeof e.title === 'string';})) return fresh;
                    }
                } catch (error) { /* Keep the verified archive if the endpoint is unavailable. */ }
                return fallback;
            }
            var series = await Promise.all([
                loadSeries('/wp-json/beline/v1/episodes', episodes),
                loadSeries('/wp-json/beline/v1/hot-honey', hotHoney)
            ]);
            episodes = series[0].map(function(e){return {id:e.id,title:safe(e.title),guest:'',ep:''};});
            hotHoney = series[1].map(function(e){return {id:e.id,title:safe(e.title),clip:!!e.clip};});

        var latest = episodes[0];
        var gridEpisodes = episodes.slice(1); // Full canonical podcast archive, newest first

        var playSvg = '<svg viewBox="0 0 24 24"><polygon points="5,3 19,12 5,21"/></svg>';

        // Build episode cards
        var cardsHtml = '';
        gridEpisodes.forEach(function(ep) {
            var fullTitle = ep.title + (ep.guest ? ' (' + ep.guest + ')' : '');
            cardsHtml += '<a ' + epLink(ep.id) + ' class="bl-episode-card">' +
                '<div class="bl-card-thumb">' +
                    '<img src="https://img.youtube.com/vi/' + ep.id + '/hqdefault.jpg" alt="' + ep.title + '" loading="lazy">' +
                    '<div class="bl-play-icon">' + playSvg + '</div>' +
                '</div>' +
                '<div class="bl-card-body">' +
                    '<h4>' + fullTitle + '</h4>' +
                    '<div class="bl-card-footer">' +
                        '<span class="bl-ep-link">Watch Episode <span>&rarr;</span></span>' +
                    '</div>' +
                '</div>' +
            '</a>';
        });

        // Build remaining episodes for "View All"
        var remainingCards = '';
        episodes.slice(episodes.length).forEach(function(ep) {
            var fullTitle = ep.title + (ep.guest ? ' (' + ep.guest + ')' : '');
            remainingCards += '<a ' + epLink(ep.id) + ' class="bl-episode-card">' +
                '<div class="bl-card-thumb">' +
                    '<img src="https://img.youtube.com/vi/' + ep.id + '/hqdefault.jpg" alt="' + ep.title + '" loading="lazy">' +
                    '<div class="bl-play-icon">' + playSvg + '</div>' +
                '</div>' +
                '<div class="bl-card-body">' +
                    '<h4>' + fullTitle + '</h4>' +
                    '<div class="bl-card-footer">' +
                        '<span class="bl-ep-link">Watch Episode <span>&rarr;</span></span>' +
                    '</div>' +
                '</div>' +
            '</a>';
        });

        function honeyCard(ep) {
            return '<a ' + epLink(ep.id) + ' class="bl-episode-card">' +
                '<div class="bl-card-thumb"><img src="https://img.youtube.com/vi/' + ep.id + '/hqdefault.jpg" alt="' + ep.title + '" loading="lazy"><div class="bl-play-icon">' + playSvg + '</div></div>' +
                '<div class="bl-card-body"><h4>' + ep.title + '</h4><div class="bl-card-footer"><span class="bl-ep-link">' + (ep.clip ? 'Watch Clip' : 'Watch Episode') + ' <span>&rarr;</span></span></div></div></a>';
        }
        var honeyEpisodes = hotHoney.filter(function(e){return !e.clip;});
        var honeyClips = hotHoney.filter(function(e){return e.clip;});
        var honeyLatest = honeyEpisodes[0] || hotHoney[0];
        var honeyHtml = '<section class="bl-latest" id="hot-honey"><div class="bl-latest-inner">' +
            '<div class="bl-section-label"><span>Hot Honey</span></div>' +
            '<p class="bl-latest-desc">Marketing conversations. Spicy tenders. Watch the Hot Honey series from beMarketing.</p>' +
            '<div class="bl-latest-feature"><div class="bl-latest-video">' +
            '<iframe loading="lazy" src="https://www.youtube.com/embed/' + honeyLatest.id + '?rel=0" title="' + honeyLatest.title + '" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>' +
            '<div class="bl-latest-info"><span class="bl-ep-tag">Latest Hot Honey Episode</span><h3>' + honeyLatest.title + '</h3>' +
            '<a href="https://www.youtube.com/watch?v=' + honeyLatest.id + '" target="_blank" rel="noopener" class="bl-watch-link">Watch on YouTube <span>&rarr;</span></a>' + (epPages[honeyLatest.id] ? ' &nbsp; <a href="/beline-podcast/' + epPages[honeyLatest.id] + '/" class="bl-watch-link">Episode notes <span>&rarr;</span></a>' : '') + '</div></div>' +
            '<div class="bl-episodes-grid bl-honey-episodes">' + honeyEpisodes.filter(function(e){return e.id !== honeyLatest.id;}).map(honeyCard).join('') + '</div>' +
            (honeyClips.length ? '<div class="bl-section-label" style="margin-top:40px;"><span>Hot Honey Clips</span></div><div class="bl-episodes-grid bl-honey-clips">' + honeyClips.map(honeyCard).join('') + '</div>' : '') +
            '<div style="text-align:center;margin-top:32px;"><a href="https://www.youtube.com/playlist?list=PLBPTbPgkVGD-q3MXKbHeiSE5U8DJeeL_d" target="_blank" rel="noopener" class="bl-btn-primary">All Hot Honey on YouTube &rarr;</a></div></div></section>';

        // Capture existing form HTML before we replace content
        var existingForm = document.querySelector('.elementor-9821 form');
        var formAction = '';
        var formHtml = '';
        if (existingForm) {
            formAction = existingForm.getAttribute('action') || '';
            formHtml = existingForm.outerHTML;
        }

        // Build the full redesigned page
        var html = '<div id="beline-redesign">' +

            // HERO
            '<section class="bl-hero">' +
                '<div class="bl-hero-inner">' +
                    '<div class="bl-hero-badge">The beLine Podcast &bull; by beMarketing</div>' +
                    '<h1>No Bull. <span class="bl-highlight">All Buzz.</span><br>Marketing That Matters.</h1>' +
                    '<p class="bl-hero-subtitle">Fast, focused episodes packed with actionable insights for home services, healthcare, and beyond. We respect your time.</p>' +
                    '<div class="bl-hero-ctas">' +
                        '<a href="https://www.youtube.com/watch?v=' + latest.id + '" target="_blank" rel="noopener" class="bl-btn-primary">Latest Episode &#9654;</a>' +
                        '<a href="#hot-honey" class="bl-btn-secondary">Watch Hot Honey</a>' +
                        '<a href="#bl-guest-section" class="bl-btn-secondary">Be Our Guest &#127908;</a>' +
                    '</div>' +
                '</div>' +
            '</section>' +

            // LATEST EPISODE
            '<section class="bl-latest">' +
                '<div class="bl-latest-inner">' +
                    '<div class="bl-section-label"><span>Latest Episode</span></div>' +
                    '<p class="bl-latest-desc">Watch the newest episode of The beLine Podcast.</p>' +
                    '<div class="bl-latest-feature">' +
                        '<div class="bl-latest-video">' +
                            '<iframe src="https://www.youtube.com/embed/' + latest.id + '?rel=0" title="' + latest.title + '" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>' +
                        '</div>' +
                        '<div class="bl-latest-info">' +
                            '<span class="bl-ep-tag">New Episode</span>' +
                            '<h3>' + latest.title + '</h3>' +
                            (latest.guest ? '<p class="bl-ep-desc">In this episode, we sit down with ' + latest.guest.replace('ft. ', '') + ' to talk about the mindset, strategy, and obsession it takes to build something extraordinary.</p>' : '') +
                            '<a href="https://www.youtube.com/watch?v=' + latest.id + '" target="_blank" rel="noopener" class="bl-watch-link">Watch on YouTube <span>&rarr;</span></a>' +
                        '</div>' +
                    '</div>' +
                '</div>' +
            '</section>' +

            // EPISODES GRID
            '<section class="bl-episodes">' +
                '<div class="bl-episodes-inner">' +
                    '<div class="bl-section-label"><span>beLine Episodes</span></div>' +
                    '<p class="bl-latest-desc" style="color:#666;">Dive into the world of marketing with episodes featuring some of the best in the industry.</p>' +
                    '<div class="bl-episodes-grid">' + cardsHtml + '</div>' +
                    (remainingCards ? '<div class="bl-episodes-grid bl-more-episodes" style="display:none;margin-top:28px;">' + remainingCards + '</div>' +
                    '<div style="text-align:center;margin-top:32px;">' +
                        '<a href="https://www.youtube.com/playlist?list=PLBPTbPgkVGD_Kxu6liPPG7Sn6x1KgxxEs" target="_blank" rel="noopener" class="bl-btn-primary" style="font-size:14px;padding:12px 28px;">View All Episodes on YouTube &rarr;</a>' +
                    '</div>' : '') +
                '</div>' +
            '</section>' +

            honeyHtml +

            // ABOUT
            '<section class="bl-about">' +
                '<div class="bl-about-inner">' +
                    '<div class="bl-about-img">' +
                        '<img src="https://img.youtube.com/vi/' + latest.id + '/hqdefault.jpg" alt="The beLine Podcast">' +
                    '</div>' +
                    '<div class="bl-about-text">' +
                        '<h2>Marketing Podcast for Business Owners</h2>' +
                        '<div class="bl-divider"></div>' +
                        '<p>Welcome to <strong>The beLine</strong>, a beMarketing podcast! We deliver the marketing industry buzz you need, focusing on home services, healthcare, and beyond.</p>' +
                        '<p>True to our motto, <strong>&ldquo;No Bull. All Buzz,&rdquo;</strong> we respect your time. Each episode is fast, focused, and packed with actionable insights you can apply, no matter your industry.</p>' +
                        '<p>Whether you\'re a business owner, a marketing professional, or somewhere in-between &mdash; <strong>this is the place for you.</strong></p>' +
                    '</div>' +
                '</div>' +
            '</section>' +

            // GUEST FORM
            '<section class="bl-guest" id="bl-guest-section">' +
                '<div class="bl-guest-inner">' +
                    '<h2>Want to Be a <span class="bl-highlight">Guest?</span></h2>' +
                    '<p class="bl-guest-desc">Share your expertise with our audience. Apply to be a future guest on The beLine!</p>' +
                    '<div class="bl-guest-form" id="bl-guest-form-container"></div>' +
                '</div>' +
            '</section>' +

            // STREAMING
            '<section class="bl-streaming">' +
                '<h3>Now Streaming</h3>' +
                '<div class="bl-streaming-icons">' +
                    '<a href="https://www.youtube.com/playlist?list=PLBPTbPgkVGD_Kxu6liPPG7Sn6x1KgxxEs" target="_blank" rel="noopener">' +
                        '<svg viewBox="0 0 24 24"><path d="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"/></svg>' +
                        'YouTube' +
                    '</a>' +
                    '<a href="https://www.youtube.com/@beMarketingSolutions" target="_blank" rel="noopener">' +
                        '<svg viewBox="0 0 24 24"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/></svg>' +
                        'Subscribe' +
                    '</a>' +
                '</div>' +
            '</section>' +

        '</div>';

        // Insert the new design before the original content
        pageEl.insertAdjacentHTML('afterbegin', html);
        // Move the plain episode guides list (already in the page HTML) above the guest form
        var blGuides = document.getElementById('bl-guides'), blGuest = document.getElementById('bl-guest-section');
        if (blGuides && blGuest) blGuest.parentNode.insertBefore(blGuides, blGuest);

        // Move the original form into our new form container
        if (existingForm) {
            var formContainer = document.getElementById('bl-guest-form-container');
            if (formContainer) {
                // Clone the form and restyle
                var clonedForm = existingForm.closest('.gform_wrapper') || existingForm;

                // Apply our styling to form elements
                var inputs = clonedForm.querySelectorAll('input[type="text"], input[type="email"], textarea');
                inputs.forEach(function(input) {
                    input.style.cssText = 'width:100%;padding:14px 18px;border:2px solid #e0e0e0;border-radius:8px;font-size:15px;font-family:inherit;transition:border-color 0.3s ease;background:#fafafa;color:#333;box-sizing:border-box;margin-bottom:16px;';
                });

                var submitBtn = clonedForm.querySelector('button[type="submit"], input[type="submit"]');
                if (submitBtn) {
                    submitBtn.style.cssText = 'display:block;width:100%;padding:16px;background:#F7941D;color:#1a1a1a;border:none;border-radius:50px;font-size:17px;font-weight:700;cursor:pointer;transition:all 0.3s ease;margin-top:8px;';
                }

                formContainer.appendChild(clonedForm);
            }
        }

        // Smooth scroll for "Be Our Guest" button
        var guestBtn = document.querySelector('a[href="#bl-guest-section"]');
        if (guestBtn) {
            guestBtn.addEventListener('click', function(e) {
                e.preventDefault();
                var target = document.getElementById('bl-guest-section');
                if (target) {
                    target.scrollIntoView({ behavior: 'smooth', block: 'start' });
                }
            });
        }
        }
        loadEpisodes();
    });
    </script>
    <?php
}
add_action('wp_footer', 'bemarketing_podcast_redesign');


// All refresh boundaries use Eastern local time, including daylight-saving changes.
function bemarketing_podcast_next_monday_v2($timestamp) {
    $now = (new DateTimeImmutable('@' . $timestamp))->setTimezone(new DateTimeZone('America/New_York'));
    $next = $now->setTime(6, 0, 0);
    if ((int) $now->format('N') !== 1 || $now >= $next) $next = $next->modify('next monday');
    return $next->getTimestamp();
}
function bemarketing_podcast_feed_v2($series) {
    $config = json_decode('{"beline": {"playlist": "PLBPTbPgkVGD_Kxu6liPPG7Sn6x1KgxxEs", "fallback": [{"id": "-GqswwBS0u8", "title": "How to Audit Your Budget to Scale in 2027 | Marketing Budget Series: Part 1", "guest": "", "ep": ""}, {"id": "Hpwdf7rZLf8", "title": "Every Home Service Business Needs to Know This | beLine Update", "guest": "", "ep": ""}, {"id": "hfii-yfjV6s", "title": "Rebranding and Scaling a 40-Year Trades Business (ft. KJ Doors)", "guest": "", "ep": ""}, {"id": "7IK43D1yexw", "title": "Yelp Just Bought Into the AI Game", "guest": "", "ep": ""}, {"id": "131xGpaIVYA", "title": "Turn Dormant Leads Into Booked Appointments With AI (ft. Hatch)", "guest": "", "ep": ""}, {"id": "MmDUCgiADqo", "title": "The Truth About Customer Lifetime Value (ft. Porter Family Exteriors)", "guest": "", "ep": ""}, {"id": "yZUr-sD-7P0", "title": "Why 50% of Your Marketing Budget is Wasted (ft. Mechanical One)", "guest": "", "ep": ""}, {"id": "469PMiJ7Yz0", "title": "Master Your Marketing Agencies (ft. Diana Mitrea)", "guest": "", "ep": ""}, {"id": "NQT4Z56noB8", "title": "Marketing vs. Sales: Why You Can\'t Have One Without the Other", "guest": "", "ep": ""}, {"id": "E6GTeUx4_8U", "title": "The Hard Truth About Scaling a Trades Business (ft. Kerri Raynor)", "guest": "", "ep": ""}, {"id": "mvebMZooYik", "title": "Building a Family Owned Business (ft. Pullman Plumbing)", "guest": "", "ep": ""}, {"id": "wZ1OsMCfQHM", "title": "Building and Selling a Business for a 12X Return (ft. Dan Namerow)", "guest": "", "ep": ""}, {"id": "mXd6NW1DCl0", "title": "The Only Video Strategy You Need to Grow", "guest": "", "ep": ""}, {"id": "Dj7jjIU5sjw", "title": "Your Google Profile is at Risk (New Update)", "guest": "", "ep": ""}, {"id": "iQBdQ5L77W8", "title": "The 1% Mindset: Why You Need to be Obsessed With Entrepreneurship (ft. Rutter Roofing)", "guest": "", "ep": ""}, {"id": "Gobq8Jotv5o", "title": "The #1 Mistake Entrepreneurs Make When Scaling (ft. TalentFuze)", "guest": "", "ep": ""}, {"id": "LzQP1zv4vTo", "title": "Scaling a Business Nationwide in 6 Years (ft. Addilan Group)", "guest": "", "ep": ""}, {"id": "OZ6RQkf1TjM", "title": "The Secret to Trust in Healthcare Marketing (ft. Sobriety Solutions)", "guest": "", "ep": ""}]}, "hot_honey": {"playlist": "PLBPTbPgkVGD-q3MXKbHeiSE5U8DJeeL_d", "fallback": [{"id": "WqQlpm1FZ-0", "title": "The Biggest Content Strategy Mistake", "published": "2026-10-20T21:02:18Z", "clip": true}, {"id": "siwm-Ew2vIw", "title": "Surviving The Spiciest Sauce Ever (ft. Shooting Brake Productions) | Hot Honey Ep. 6", "published": "2026-10-15T14:50:19Z", "clip": false}, {"id": "IrNs13WRm38", "title": "Preparing for Fall Marketing", "published": "2026-09-30T15:53:56Z", "clip": true}, {"id": "SyuCIj680OY", "title": "Can Sales Survive Without Marketing? | Hot Honey Ep. 5", "published": "2026-09-09T16:38:39Z", "clip": false}, {"id": "EzXIwuPOgQk", "title": "How to Reach Your Marketing Audience While Eating Spicy Tenders", "published": "2026-08-09T14:00:10Z", "clip": false}, {"id": "irjeh9vCkHg", "title": "We Ate Super Spicy Chicken to Save Your 2026 Marketing Strategy | Hot Honey Ep. 3", "published": "2026-05-26T22:03:51Z", "clip": false}, {"id": "YbJSPKihKxo", "title": "Eating Spicy Tenders While Talking Social Media | Hot Honey Ep. 2", "published": "2026-03-11T20:56:21Z", "clip": false}, {"id": "MVyn5_nuAWY", "title": "These Spicy Tenders Melt Our Faces Off | Hot Honey Ep. 1", "published": "2026-02-12T00:00:06Z", "clip": false}]}}', true);
    if (!isset($config[$series])) return new WP_Error('invalid_series', 'Unknown podcast series', array('status' => 404));
    $source = $config[$series];
    $key = 'bemarketing_podcast_' . $series . '_weekly_v2';
    $state = get_option($key, array());
    if (!is_array($state) || empty($state['episodes'])) $state = array('episodes' => $source['fallback'], 'next_refresh_at' => 0, 'refreshed_at' => 0);
    $now = time();
    // Browser requests only read stored episodes between weekly boundaries.
    if ($now >= (int) $state['next_refresh_at'] && !get_transient($key . '_lock')) {
        set_transient($key . '_lock', 1, 60);
        $fresh = array();
        $response = wp_remote_get('https://www.youtube.com/feeds/videos.xml?playlist_id=' . $source['playlist'], array('timeout' => 10, 'redirection' => 2));
        if (!is_wp_error($response) && wp_remote_retrieve_response_code($response) === 200 && function_exists('simplexml_load_string')) {
            $xml = simplexml_load_string(wp_remote_retrieve_body($response), 'SimpleXMLElement', LIBXML_NONET | LIBXML_NOERROR | LIBXML_NOWARNING);
            if ($xml !== false) {
                foreach ($xml->entry as $entry) {
                    $yt = $entry->children('http://www.youtube.com/xml/schemas/2015');
                    $media = $entry->children('http://search.yahoo.com/mrss/');
                    $id = (string) $yt->videoId;
                    if (preg_match('/^[A-Za-z0-9_-]{11}$/', $id)) $fresh[] = array('id' => $id, 'title' => sanitize_text_field((string) $entry->title), 'published' => (string) $entry->published, 'clip' => (bool) preg_match('/#(?:ytshorts|shorts)\b/i', (string) $media->group->description));
                }
            }
        }
        if (!empty($fresh)) {
            $known = array();
            foreach (array_merge($state['episodes'], $source['fallback']) as $episode) $known[$episode['id']] = $episode;
            $merged = array(); $seen = array();
            foreach (array_merge($fresh, $state['episodes'], $source['fallback']) as $episode) {
                if (isset($seen[$episode['id']])) continue;
                if (!empty($known[$episode['id']]['clip'])) $episode['clip'] = true;
                $merged[] = $episode; $seen[$episode['id']] = true;
            }
            $state = array('episodes' => $merged, 'refreshed_at' => $now, 'next_refresh_at' => bemarketing_podcast_next_monday_v2($now), 'feed_status' => 'ok');
        } else {
            // Preserve the archive on a YouTube failure and permit a bounded retry.
            $state['next_refresh_at'] = $now + 15 * MINUTE_IN_SECONDS;
            $state['feed_status'] = 'stale';
        }
        update_option($key, $state, false);
        delete_transient($key . '_lock');
    }
    $result = rest_ensure_response($state['episodes']);
    $result->header('Cache-Control', 'no-store, max-age=0');
    $result->header('X-Podcast-Refreshed-At', (string) $state['refreshed_at']);
    $result->header('X-Podcast-Next-Refresh', (string) $state['next_refresh_at']);
    $result->header('X-Podcast-Feed-Status', isset($state['feed_status']) ? $state['feed_status'] : 'initializing');
    return $result;
}
add_action('rest_api_init', function () {
    register_rest_route('beline/v1', '/episodes', array('methods' => 'GET', 'permission_callback' => '__return_true', 'callback' => function () { return bemarketing_podcast_feed_v2('beline'); }));
    register_rest_route('beline/v1', '/hot-honey', array('methods' => 'GET', 'permission_callback' => '__return_true', 'callback' => function () { return bemarketing_podcast_feed_v2('hot_honey'); }));
});
