<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Prediction Result | Smart Lender</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    <style>
        .result-badge {
            display: inline-block;
            padding: 0.5rem 1.5rem;
            border-radius: 50px;
            font-weight: 600;
            margin-bottom: 1.5rem;
            animation: slideInUp 0.8s ease-out;
        }

        .badge-approved {
            background: rgba(34, 197, 94, 0.1);
            color: var(--success-color);
            border: 2px solid var(--success-color);
        }

        .badge-rejected {
            background: rgba(239, 68, 68, 0.1);
            color: var(--danger-color);
            border: 2px solid var(--danger-color);
        }

        .confidence-display {
            font-size: 3rem;
            font-weight: 800;
            background: linear-gradient(135deg, var(--primary-color), var(--success-color));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin: 1rem 0;
            animation: slideInUp 1s ease-out;
        }

        .confidence-label {
            font-size: 0.9rem;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 1px;
            animation: slideInUp 1.1s ease-out;
        }

        .details-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1rem;
            margin-top: 1.5rem;
        }

        .detail-item {
            padding: 1rem;
            background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
            border-radius: 0.5rem;
            border-left: 4px solid var(--primary-color);
            animation: slideInUp 0.8s ease-out;
            transition: all 0.3s ease;
        }

        .detail-item:hover {
            transform: translateX(5px);
            box-shadow: var(--shadow);
        }

        .detail-label {
            font-size: 0.85rem;
            color: var(--text-muted);
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 0.25rem;
        }

        .detail-value {
            font-size: 1.1rem;
            font-weight: 600;
            color: var(--text-main);
        }

        .action-buttons {
            display: flex;
            gap: 1rem;
            justify-content: center;
            margin-top: 2rem;
            flex-wrap: wrap;
        }

        .action-buttons a {
            animation: slideInUp 1.2s ease-out;
        }

        .secondary-btn {
            background: var(--secondary-color);
            color: white;
            padding: 1rem 2.5rem;
            border-radius: 0.5rem;
            font-weight: 600;
            text-decoration: none;
            transition: all 0.3s ease;
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
        }

        .secondary-btn:hover {
            transform: translateY(-3px);
            box-shadow: 0 10px 25px rgba(100, 116, 139, 0.3);
        }

        .recommendation-box {
            background: linear-gradient(135deg, #eff6ff 0%, #f0f9ff 100%);
            border: 2px solid var(--primary-color);
            border-radius: 0.75rem;
            padding: 1.5rem;
            margin-top: 2rem;
            animation: slideInUp 1.3s ease-out;
        }

        .recommendation-box h4 {
            color: var(--primary-color);
            margin-bottom: 0.75rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .recommendation-box p {
            color: var(--text-muted);
            line-height: 1.6;
        }

        .status-icon-large {
            animation: bounce 1s ease-in-out infinite;
        }

        .confetti {
            position: fixed;
            width: 10px;
            height: 10px;
            background: var(--primary-color);
            pointer-events: none;
            animation: confetti-fall 3s ease-in forwards;
        }

        @keyframes confetti-fall {
            to {
                transform: translateY(100vh) rotate(360deg);
                opacity: 0;
            }
        }

        .detail-item:nth-child(1) { animation-delay: 0.9s; }
        .detail-item:nth-child(2) { animation-delay: 1s; }
        .detail-item:nth-child(3) { animation-delay: 1.1s; }
        .detail-item:nth-child(4) { animation-delay: 1.2s; }
        .detail-item:nth-child(5) { animation-delay: 1.3s; }
        .detail-item:nth-child(6) { animation-delay: 1.4s; }
    </style>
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

    <div class="container">
        <div class="form-container result-card">
            {% if result == "Approved" %}
                <div class="result-badge badge-approved">
                    <i class="fas fa-check-circle"></i> Congratulations!
                </div>
                <div class="result-icon status-approved status-icon-large">
                    <i class="fas fa-circle-check"></i>
                </div>
                <h1 class="status-approved">Loan Approved!</h1>
                <p style="font-size: 1.1rem; margin-bottom: 1rem;">Based on our AI analysis, the applicant is highly eligible for the requested loan.</p>
            {% else %}
                <div class="result-badge badge-rejected">
                    <i class="fas fa-times-circle"></i> Application Status
                </div>
                <div class="result-icon status-rejected status-icon-large">
                    <i class="fas fa-circle-xmark"></i>
                </div>
                <h1 class="status-rejected">Loan Rejected</h1>
                <p style="font-size: 1.1rem; margin-bottom: 1rem;">Based on our AI analysis, the applicant does not meet the current creditworthiness criteria.</p>
            {% endif %}

            <div class="confidence-label">Model Confidence Score</div>
            <div class="confidence-display">{{ confidence }}%</div>

            <div class="confidence-meter">
                <div class="confidence-fill" style="width: {{ confidence }}%; background: {% if result == 'Approved' %}linear-gradient(90deg, var(--success-color), var(--primary-color)){% else %}linear-gradient(90deg, var(--danger-color), var(--primary-color)){% endif %};"></div>
            </div>

            <div class="recommendation-box">
                <h4>
                    <i class="fas fa-lightbulb"></i>
                    {% if result == "Approved" %}
                        Next Steps
                    {% else %}
                        Recommendations
                    {% endif %}
                </h4>
                <p>
                    {% if result == "Approved" %}
                        Your loan application has been approved! Please proceed to the next stage where our team will contact you with loan terms and documentation requirements. Our process is quick and secure.
                    {% else %}
                        We recommend reviewing your credit history and financial profile. Consider improving your credit score or increasing your income before reapplying. Our team is available to discuss alternative loan options.
                    {% endif %}
                </p>
            </div>

            <div style="margin-top: 3rem; text-align: left; background: #f1f5f9; padding: 1.5rem; border-radius: 0.5rem; animation: slideInUp 1.5s ease-out;">
                <h3 style="margin-bottom: 1.5rem; color: var(--primary-color);">
                    <i class="fas fa-file-alt" style="margin-right: 0.5rem;"></i>
                    Submitted Application Details
                </h3>
                <div class="details-grid">
                    <div class="detail-item">
                        <div class="detail-label">Gender</div>
                        <div class="detail-value">{{ data.Gender }}</div>
                    </div>
                    <div class="detail-item">
                        <div class="detail-label">Marital Status</div>
                        <div class="detail-value">{{ data.Married }}</div>
                    </div>
                    <div class="detail-item">
                        <div class="detail-label">Education</div>
                        <div class="detail-value">{{ data.Education }}</div>
                    </div>
                    <div class="detail-item">
                        <div class="detail-label">Credit History</div>
                        <div class="detail-value">{% if data.Credit_History == "1.0" %}Good{% else %}Poor{% endif %}</div>
                    </div>
                    <div class="detail-item">
                        <div class="detail-label">Monthly Income</div>
                        <div class="detail-value">${{ data.ApplicantIncome }}</div>
                    </div>
                    <div class="detail-item">
                        <div class="detail-label">Requested Loan Amount</div>
                        <div class="detail-value">${{ data.LoanAmount }}k</div>
                    </div>
                </div>
            </div>

            <div class="action-buttons">
                <a href="/predict_page" class="cta-button">
                    <i class="fas fa-plus"></i>
                    New Application
                </a>
                <a href="/dashboard" class="secondary-btn">
                    <i class="fas fa-chart-bar"></i>
                    View Analytics
                </a>
                <a href="/" class="secondary-btn">
                    <i class="fas fa-home"></i>
                    Back to Home
                </a>
            </div>
        </div>
    </div>

    <footer>
        <div class="container">
            <div class="copyright">
                <p>&copy; 2024 Smart Lender. All rights reserved.</p>
            </div>
        </div>
    </footer>

    <script>
        // Create confetti effect for approved loans
        {% if result == "Approved" %}
        function createConfetti() {
            for (let i = 0; i < 30; i++) {
                const confetti = document.createElement('div');
                confetti.className = 'confetti';
                confetti.style.left = Math.random() * window.innerWidth + 'px';
                confetti.style.background = ['#2563eb', '#22c55e', '#f59e0b', '#ec4899'][Math.floor(Math.random() * 4)];
                confetti.style.animationDelay = Math.random() * 0.5 + 's';
                document.body.appendChild(confetti);
                
                setTimeout(() => confetti.remove(), 3500);
            }
        }

        window.addEventListener('load', createConfetti);
        {% endif %}

        // Animate confidence meter on load
        window.addEventListener('load', function() {
            const confidenceFill = document.querySelector('.confidence-fill');
            if (confidenceFill) {
                const width = confidenceFill.style.width;
                confidenceFill.style.width = '0';
                setTimeout(() => {
                    confidenceFill.style.animation = 'slideRight 1.5s ease-out forwards';
                    confidenceFill.style.width = width;
                }, 100);
            }
        });

        // Add hover effects to detail items
        document.querySelectorAll('.detail-item').forEach(item => {
            item.addEventListener('mouseenter', function() {
                this.style.boxShadow = '0 8px 16px rgba(37, 99, 235, 0.15)';
            });
            item.addEventListener('mouseleave', function() {
                this.style.boxShadow = 'none';
            });
        });
    </script>
</body>
</html>
