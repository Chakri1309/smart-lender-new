<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart Lender | AI Loan Prediction</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
</head>
<body>
    <nav>
        <div class="container nav-content">
            <a href="/" class="logo">
                <i class="fas fa-shield-halved"></i>
                Smart Lender
            </a>
            <div class="nav-links">
                <a href="/">Home</a>
                <a href="/predict_page">Check Eligibility</a>
                <a href="/dashboard">Analytics</a>
            </div>
        </div>
    </nav>

    <header class="hero">
        <div class="container">
            <h1>Predict Creditworthiness with AI</h1>
            <p>Smart Lender uses advanced machine learning algorithms to evaluate loan applications instantly, helping financial institutions make data-driven decisions with 99% accuracy.</p>
            <a href="/predict_page" class="cta-button">Get Started Now</a>
        </div>
    </header>

    <section class="features container">
        <h2 style="text-align: center; font-size: 2.5rem; animation: slideInUp 0.8s ease-out;">Why Choose Smart Lender?</h2>
        <div class="grid">
            <div class="card">
                <i class="fas fa-bolt"></i>
                <h3>Instant Evaluation</h3>
                <p>Process applications in milliseconds using our optimized XGBoost model integration.</p>
            </div>
            <div class="card">
                <i class="fas fa-chart-line"></i>
                <h3>High Accuracy</h3>
                <p>Trained on thousands of records with ensemble methods to ensure reliable risk assessment.</p>
            </div>
            <div class="card">
                <i class="fas fa-lock"></i>
                <h3>Secure & Compliant</h3>
                <p>Enterprise-grade security standards for handling sensitive applicant financial data.</p>
            </div>
            <div class="card">
                <i class="fas fa-zap"></i>
                <h3>Real-Time Insights</h3>
                <p>Get instant predictions with confidence scores and detailed analysis for every application.</p>
            </div>
            <div class="card">
                <i class="fas fa-brain"></i>
                <h3>ML-Powered</h3>
                <p>Leveraging state-of-the-art machine learning models trained on comprehensive financial data.</p>
            </div>
            <div class="card">
                <i class="fas fa-chart-pie"></i>
                <h3>Analytics Dashboard</h3>
                <p>Comprehensive performance metrics and feature importance analysis for model transparency.</p>
            </div>
        </div>
    </section>

    <section class="container" style="padding: 5rem 0; text-align: center; animation: fadeIn 1s ease-out;">
        <h2 style="font-size: 2.5rem; margin-bottom: 1rem; animation: slideInUp 0.8s ease-out;">How It Works</h2>
        <p style="font-size: 1.1rem; color: var(--text-muted); max-width: 600px; margin: 0 auto 3rem; animation: slideInUp 0.9s ease-out;">
            Our intelligent system analyzes multiple financial factors to provide accurate loan eligibility predictions in seconds.
        </p>
        <div class="grid" style="grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));">
            <div class="card" style="text-align: center;">
                <div style="font-size: 2.5rem; margin-bottom: 1rem; color: var(--primary-color);">
                    <i class="fas fa-1"></i>
                </div>
                <h3>Submit Details</h3>
                <p>Enter your financial information through our secure form.</p>
            </div>
            <div class="card" style="text-align: center;">
                <div style="font-size: 2.5rem; margin-bottom: 1rem; color: var(--primary-color);">
                    <i class="fas fa-2"></i>
                </div>
                <h3>AI Analysis</h3>
                <p>Our XGBoost model processes your data instantly.</p>
            </div>
            <div class="card" style="text-align: center;">
                <div style="font-size: 2.5rem; margin-bottom: 1rem; color: var(--primary-color);">
                    <i class="fas fa-3"></i>
                </div>
                <h3>Get Results</h3>
                <p>Receive your eligibility status with confidence score.</p>
            </div>
        </div>
    </section>

    <footer>
        <div class="container">
            <div class="footer-content">
                <div class="footer-info">
                    <a href="/" class="logo" style="color: white;">Smart Lender</a>
                    <p>Revolutionizing financial credit assessment through Artificial Intelligence.</p>
                </div>
                <div class="footer-links">
                    <h4 style="margin-bottom: 1rem;">Quick Links</h4>
                    <ul style="list-style: none; color: #94a3b8;">
                        <li style="margin-bottom: 0.5rem;"><a href="/" style="color: inherit; text-decoration: none;">Home</a></li>
                        <li style="margin-bottom: 0.5rem;"><a href="/predict_page" style="color: inherit; text-decoration: none;">Check Eligibility</a></li>
                        <li style="margin-bottom: 0.5rem;"><a href="/dashboard" style="color: inherit; text-decoration: none;">Dashboard</a></li>
                    </ul>
                </div>
            </div>
            <div class="copyright">
                <p>&copy; 2024 Smart Lender. All rights reserved.</p>
            </div>
        </div>
    </footer>

    <script>
        // Smooth page load animation
        document.addEventListener('DOMContentLoaded', function() {
            document.body.style.opacity = '1';
        });

        // Add interactive effects to cards on scroll
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.style.animation = 'slideInUp 0.8s ease-out forwards';
                }
            });
        }, { threshold: 0.1 });

        document.querySelectorAll('.card').forEach(card => {
            observer.observe(card);
        });
    </script>
</body>
</html>
