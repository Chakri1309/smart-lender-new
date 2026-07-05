<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Loan Eligibility Check | Smart Lender</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    <style>
        .form-container h2 {
            background: linear-gradient(135deg, #2563eb, #1d4ed8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .form-progress {
            display: flex;
            justify-content: space-between;
            margin-bottom: 2rem;
            gap: 1rem;
        }

        .progress-step {
            flex: 1;
            height: 4px;
            background: var(--border-color);
            border-radius: 2px;
            overflow: hidden;
            position: relative;
        }

        .progress-step.active {
            background: linear-gradient(90deg, var(--primary-color), var(--success-color));
            animation: slideRight 0.6s ease-out;
        }

        .form-section {
            margin-bottom: 2rem;
            padding-bottom: 1.5rem;
            border-bottom: 1px solid var(--border-color);
        }

        .form-section:last-of-type {
            border-bottom: none;
        }

        .section-title {
            font-size: 1.1rem;
            font-weight: 600;
            color: var(--primary-color);
            margin-bottom: 1rem;
            display: flex;
            align-items: center;
            gap: 0.5rem;
        }

        .section-title i {
            animation: float 3s ease-in-out infinite;
        }

        .submit-btn {
            animation: slideInUp 1.2s ease-out;
        }

        .submit-btn:disabled {
            opacity: 0.6;
            cursor: not-allowed;
        }

        .form-hint {
            font-size: 0.85rem;
            color: var(--text-muted);
            margin-top: 0.25rem;
            animation: fadeIn 0.8s ease-out;
        }

        .input-wrapper {
            position: relative;
        }

        .input-icon {
            position: absolute;
            right: 12px;
            top: 50%;
            transform: translateY(-50%);
            color: var(--primary-color);
            pointer-events: none;
            opacity: 0;
            transition: opacity 0.3s ease;
        }

        input:focus ~ .input-icon,
        select:focus ~ .input-icon {
            opacity: 1;
        }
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
        <div class="form-container">
            <h2 style="margin-bottom: 2rem; text-align: center;">
                <i class="fas fa-file-contract" style="margin-right: 0.5rem;"></i>
                Applicant Details
            </h2>
            
            <div class="form-progress">
                <div class="progress-step active"></div>
                <div class="progress-step"></div>
                <div class="progress-step"></div>
            </div>

            <form action="/predict" method="POST" id="loanForm">
                <!-- Personal Information Section -->
                <div class="form-section">
                    <div class="section-title">
                        <i class="fas fa-user"></i>
                        Personal Information
                    </div>
                    <div class="form-grid">
                        <div class="form-group">
                            <label for="Gender">Gender</label>
                            <select name="Gender" id="Gender" required>
                                <option value="">Select Gender</option>
                                <option value="Male">Male</option>
                                <option value="Female">Female</option>
                            </select>
                            <span class="input-icon"><i class="fas fa-check-circle"></i></span>
                        </div>
                        <div class="form-group">
                            <label for="Married">Marital Status</label>
                            <select name="Married" id="Married" required>
                                <option value="">Select Status</option>
                                <option value="Yes">Married</option>
                                <option value="No">Unmarried</option>
                            </select>
                            <span class="input-icon"><i class="fas fa-check-circle"></i></span>
                        </div>
                        <div class="form-group">
                            <label for="Dependents">Dependents</label>
                            <select name="Dependents" id="Dependents" required>
                                <option value="">Select Number</option>
                                <option value="0">0</option>
                                <option value="1">1</option>
                                <option value="2">2</option>
                                <option value="3+">3+</option>
                            </select>
                            <span class="input-icon"><i class="fas fa-check-circle"></i></span>
                        </div>
                        <div class="form-group">
                            <label for="Education">Education</label>
                            <select name="Education" id="Education" required>
                                <option value="">Select Level</option>
                                <option value="Graduate">Graduate</option>
                                <option value="Not Graduate">Not Graduate</option>
                            </select>
                            <span class="input-icon"><i class="fas fa-check-circle"></i></span>
                        </div>
                    </div>
                </div>

                <!-- Financial Information Section -->
                <div class="form-section">
                    <div class="section-title">
                        <i class="fas fa-wallet"></i>
                        Financial Information
                    </div>
                    <div class="form-grid">
                        <div class="form-group">
                            <label for="ApplicantIncome">Applicant Monthly Income ($)</label>
                            <input type="number" name="ApplicantIncome" id="ApplicantIncome" placeholder="e.g. 5000" required>
                            <span class="form-hint">Your monthly income</span>
                        </div>
                        <div class="form-group">
                            <label for="CoapplicantIncome">Co-applicant Monthly Income ($)</label>
                            <input type="number" name="CoapplicantIncome" id="CoapplicantIncome" placeholder="e.g. 2000" required>
                            <span class="form-hint">Spouse/Co-applicant income</span>
                        </div>
                        <div class="form-group">
                            <label for="LoanAmount">Loan Amount (in thousands $)</label>
                            <input type="number" name="LoanAmount" id="LoanAmount" placeholder="e.g. 120" required>
                            <span class="form-hint">Requested loan amount</span>
                        </div>
                        <div class="form-group">
                            <label for="Loan_Amount_Term">Loan Term (in days)</label>
                            <select name="Loan_Amount_Term" id="Loan_Amount_Term" required>
                                <option value="">Select Term</option>
                                <option value="360">360 Days (12 months)</option>
                                <option value="180">180 Days (6 months)</option>
                                <option value="120">120 Days (4 months)</option>
                                <option value="84">84 Days (3 months)</option>
                                <option value="60">60 Days (2 months)</option>
                            </select>
                            <span class="input-icon"><i class="fas fa-check-circle"></i></span>
                        </div>
                    </div>
                </div>

                <!-- Credit & Property Section -->
                <div class="form-section">
                    <div class="section-title">
                        <i class="fas fa-credit-card"></i>
                        Credit & Property Details
                    </div>
                    <div class="form-grid">
                        <div class="form-group">
                            <label for="Credit_History">Credit History</label>
                            <select name="Credit_History" id="Credit_History" required>
                                <option value="">Select Status</option>
                                <option value="1.0">Good (1.0)</option>
                                <option value="0.0">Poor (0.0)</option>
                            </select>
                            <span class="input-icon"><i class="fas fa-check-circle"></i></span>
                        </div>
                        <div class="form-group">
                            <label for="Self_Employed">Self Employed</label>
                            <select name="Self_Employed" id="Self_Employed" required>
                                <option value="">Select Status</option>
                                <option value="No">No</option>
                                <option value="Yes">Yes</option>
                            </select>
                            <span class="input-icon"><i class="fas fa-check-circle"></i></span>
                        </div>
                        <div class="form-group full-width">
                            <label for="Property_Area">Property Area</label>
                            <select name="Property_Area" id="Property_Area" required>
                                <option value="">Select Area</option>
                                <option value="Urban">Urban</option>
                                <option value="Semiurban">Semiurban</option>
                                <option value="Rural">Rural</option>
                            </select>
                            <span class="input-icon"><i class="fas fa-check-circle"></i></span>
                        </div>
                    </div>
                </div>

                <button type="submit" class="submit-btn">
                    <i class="fas fa-check" style="margin-right: 0.5rem;"></i>
                    Evaluate Loan Eligibility
                </button>
            </form>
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
        // Form validation and progress tracking
        const form = document.getElementById('loanForm');
        const progressSteps = document.querySelectorAll('.progress-step');
        const formInputs = form.querySelectorAll('input, select');

        formInputs.forEach(input => {
            input.addEventListener('change', updateProgress);
            input.addEventListener('input', updateProgress);
        });

        function updateProgress() {
            const filledInputs = Array.from(formInputs).filter(input => input.value).length;
            const totalInputs = formInputs.length;
            const progressPercentage = (filledInputs / totalInputs) * 100;

            progressSteps.forEach((step, index) => {
                const stepPercentage = ((index + 1) / progressSteps.length) * 100;
                if (progressPercentage >= stepPercentage) {
                    step.classList.add('active');
                } else {
                    step.classList.remove('active');
                }
            });
        }

        // Add loading animation to submit button
        form.addEventListener('submit', function(e) {
            const submitBtn = form.querySelector('.submit-btn');
            submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin" style="margin-right: 0.5rem;"></i>Processing...';
            submitBtn.disabled = true;
        });

        // Add input focus effects
        formInputs.forEach(input => {
            input.addEventListener('focus', function() {
                this.parentElement.style.transform = 'scale(1.02)';
            });

            input.addEventListener('blur', function() {
                this.parentElement.style.transform = 'scale(1)';
            });
        });
    </script>
</body>
</html>
