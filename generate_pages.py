import os

base_dir = 'c:/Users/yuvat/OneDrive/Documents/Desktop/portfolio'

header_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Yuva Tharak Peddi | Portfolio</title>
    <link rel="stylesheet" href="style.css">
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
</head>
<body>
    <!-- Loading Screen -->
    <div class="loader">
        <div class="spinner"></div>
    </div>

    <!-- Scroll Progress Indicator -->
    <div class="scroll-progress-container">
        <div class="scroll-progress-bar" id="scroll-bar"></div>
    </div>

    <!-- Animated Particles Background -->
    <canvas id="particles-canvas"></canvas>

    <!-- Header / Navbar -->
    <header class="header">
        <a href="index.html" class="logo">Yuva<span>.</span></a>
        <i class="fas fa-bars" id="menu-icon"></i>
        <nav class="navbar">
            <a href="index.html">Home</a>
            <a href="about.html">About</a>
            <a href="skills.html">Skills</a>
            <a href="projects.html">Projects</a>
            <a href="education.html">Education</a>
            <a href="certifications.html">Certifications</a>
            <a href="contact.html">Contact</a>
        </nav>
    </header>
"""

footer_html = """
    <!-- Footer -->
    <footer class="footer">
        <div class="footer-content">
            <a href="index.html" class="footer-logo">Yuva<span>.</span></a>
            <p>Building the future with code.</p>
            <div class="social-links">
                <a href="https://www.linkedin.com/in/yuva-tharak-peddi-0b6a28311/" target="_blank" rel="noopener noreferrer"><i class="fab fa-linkedin-in"></i></a>
                <a href="https://github.com/bighacke" target="_blank" rel="noopener noreferrer"><i class="fab fa-github"></i></a>
                <a href="https://x.com/home" target="_blank" rel="noopener noreferrer"><i class="fab fa-x-twitter"></i></a>
            </div>
        </div>
        <div class="footer-bottom">
            <p>&copy; 2026 Yuva Tharak. All Rights Reserved.</p>
        </div>
    </footer>
    
    <!-- Back to top button -->
    <a href="#" class="back-to-top" id="backToTopBtn">
        <i class="fas fa-chevron-up"></i>
    </a>

    <script src="script.js"></script>
</body>
</html>
"""

sections = {
    'home': """
    <!-- Hero Section -->
    <section class="home" id="home">
        <div class="home-content reveal">
            <h3>Hello, It's Me</h3>
            <h1>Yuva Tharak</h1>
            <h3>And I'm a <span class="typing-text"></span><span class="cursor">|</span></h3>
            <p>Passionate Computer Science Engineering student with strong skills in web development, Java programming, Oracle SQL, and modern frontend technologies. Interested in building innovative software solutions and real-world applications.</p>
            <div class="social-media">
                <a href="https://www.linkedin.com/in/yuva-tharak-peddi-0b6a28311/" target="_blank" rel="noopener noreferrer"><i class="fab fa-linkedin-in"></i></a>
                <a href="https://github.com/bighacke" target="_blank" rel="noopener noreferrer"><i class="fab fa-github"></i></a>
                <a href="https://x.com/home" target="_blank" rel="noopener noreferrer"><i class="fab fa-x-twitter"></i></a>
                <a href="https://mail.google.com/mail/u/0/#inbox" target="_blank" rel="noopener noreferrer"><i class="fas fa-envelope"></i></a>
            </div>
            <div class="btn-group">
                <a href="#" class="btn primary-btn">Download Resume</a>
                <a href="contact.html" class="btn secondary-btn">Contact Me</a>
            </div>
        </div>
        <div class="home-img reveal">
            <div class="img-box">
                <img src="profile.jpg" alt="Yuva Tharak Profile">
            </div>
        </div>
    </section>
    """,
    'about': """
    <!-- About Section -->
    <section class="about" id="about">
        <h2 class="heading reveal">About <span>Me</span></h2>
        <div class="about-container reveal">
            <div class="about-img">
                <div class="img-glow"></div>
                <img src="profile.jpg" alt="About Yuva">
            </div>
            <div class="about-content glass-card">
                <h3>Computer Science Engineering Student</h3>
                <p>I am a dedicated computer science student with a passion for learning new technologies and applying them to solve real-world problems. My journey in tech involves a mix of academic excellence, hands-on projects, and continuous self-improvement.</p>
                <div class="about-stats">
                    <div class="stat-box">
                        <h4>3+</h4>
                        <p>Years of Learning</p>
                    </div>
                    <div class="stat-box">
                        <h4>10+</h4>
                        <p>Projects Built</p>
                    </div>
                </div>
                <p class="objective"><strong>Career Objective:</strong> To leverage my strong foundational knowledge in computer science and passion for software development to contribute to innovative projects and grow as a software engineer.</p>
            </div>
        </div>
    </section>
    """,
    'skills': """
    <section class="skills" id="skills">
        <h2 class="heading reveal">My <span>Skills</span></h2>
        <div class="skills-container reveal">
            
            <div class="skills-category glass-card">
                <h3>Frontend</h3>
                <div class="circular-skills-grid">
                    <div class="circular-skill">
                        <div class="progress-ring-container" data-percent="95">
                            <div class="progress-ring-inner">
                                <span class="progress-percent counter" data-target="95">0</span>%
                            </div>
                        </div>
                        <span class="skill-name">HTML & CSS</span>
                    </div>
                    <div class="circular-skill">
                        <div class="progress-ring-container" data-percent="85">
                            <div class="progress-ring-inner">
                                <span class="progress-percent counter" data-target="85">0</span>%
                            </div>
                        </div>
                        <span class="skill-name">JavaScript</span>
                    </div>
                    <div class="circular-skill">
                        <div class="progress-ring-container" data-percent="80">
                            <div class="progress-ring-inner">
                                <span class="progress-percent counter" data-target="80">0</span>%
                            </div>
                        </div>
                        <span class="skill-name">React JS</span>
                    </div>
                </div>
            </div>

            <div class="skills-category glass-card">
                <h3>Backend & DB</h3>
                <div class="circular-skills-grid">
                    <div class="circular-skill">
                        <div class="progress-ring-container" data-percent="90">
                            <div class="progress-ring-inner">
                                <span class="progress-percent counter" data-target="90">0</span>%
                            </div>
                        </div>
                        <span class="skill-name">Java</span>
                    </div>
                    <div class="circular-skill">
                        <div class="progress-ring-container" data-percent="85">
                            <div class="progress-ring-inner">
                                <span class="progress-percent counter" data-target="85">0</span>%
                            </div>
                        </div>
                        <span class="skill-name">Oracle SQL</span>
                    </div>
                    <div class="circular-skill">
                        <div class="progress-ring-container" data-percent="75">
                            <div class="progress-ring-inner">
                                <span class="progress-percent counter" data-target="75">0</span>%
                            </div>
                        </div>
                        <span class="skill-name">C / C++</span>
                    </div>
                </div>
            </div>

            <div class="skills-category glass-card">
                <h3>Tools</h3>
                <div class="circular-skills-grid">
                    <div class="circular-skill">
                        <div class="progress-ring-container" data-percent="90">
                            <div class="progress-ring-inner">
                                <span class="progress-percent counter" data-target="90">0</span>%
                            </div>
                        </div>
                        <span class="skill-name">Git</span>
                    </div>
                    <div class="circular-skill">
                        <div class="progress-ring-container" data-percent="95">
                            <div class="progress-ring-inner">
                                <span class="progress-percent counter" data-target="95">0</span>%
                            </div>
                        </div>
                        <span class="skill-name">GitHub</span>
                    </div>
                    <div class="circular-skill">
                        <div class="progress-ring-container" data-percent="95">
                            <div class="progress-ring-inner">
                                <span class="progress-percent counter" data-target="95">0</span>%
                            </div>
                        </div>
                        <span class="skill-name">VS Code</span>
                    </div>
                </div>
            </div>

        </div>
    </section>
    """,
    'projects': """
    <!-- Projects Section -->
    <section class="projects" id="projects">
        <h2 class="heading reveal">My <span>Projects</span></h2>
        <div class="portfolio-container reveal">
            
            <div class="portfolio-box glass-card">
                <div class="portfolio-img">
                    <img src="https://images.unsplash.com/photo-1558981806-ec527fa84c39?q=80&w=800&auto=format&fit=crop" alt="Helmet Alert System">
                </div>
                <div class="portfolio-content">
                    <h4>Helmet Alert System</h4>
                    <p>AI-based helmet detection system that verifies helmet usage before allowing vehicle ignition.</p>
                    <div class="tech-stack">
                        <span>YOLOv8</span><span>Python</span><span>OpenCV</span>
                    </div>
                    <div class="links">
                        <a href="#" class="btn-small"><i class="fab fa-github"></i> Source</a>
                        <a href="#" class="btn-small secondary"><i class="fas fa-external-link-alt"></i> Demo</a>
                    </div>
                </div>
            </div>



            <div class="portfolio-box glass-card">
                <div class="portfolio-img">
                    <img src="https://images.unsplash.com/photo-1619642751034-765dfdf7c58e?q=80&w=800&auto=format&fit=crop" alt="Vehicle Service System">
                </div>
                <div class="portfolio-content">
                    <h4>Vehicle Service Management System</h4>
                    <p>Web-based application for managing vehicle service bookings, service history, customer records, and billing.</p>
                    <div class="tech-stack">
                        <span>React JS</span><span>Java</span><span>Oracle SQL</span>
                    </div>
                    <div class="links">
                        <a href="#" class="btn-small"><i class="fab fa-github"></i> Source</a>
                        <a href="#" class="btn-small secondary"><i class="fas fa-external-link-alt"></i> Demo</a>
                    </div>
                </div>
            </div>

        </div>
    </section>
    """,
    'education': """
    <!-- Education Section -->
    <section class="education" id="education">
        <h2 class="heading reveal">My <span>Education</span></h2>
        <div class="timeline-container reveal">
            <div class="timeline-item glass-card">
                <div class="timeline-dot"></div>
                <div class="timeline-date">2022 - Present</div>
                <h3>Bachelor of Technology</h3>
                <h4>Computer Science Engineering</h4>
                <p class="institution">Vikas College of Engineering and Technology</p>
                <p>Currently pursuing B.Tech with a focus on core computer science subjects, programming, and software engineering methodologies.</p>
            </div>
            <div class="timeline-item glass-card">
                <div class="timeline-dot"></div>
                <div class="timeline-date">2020 - 2022</div>
                <h3>Intermediate</h3>
                <h4>MPC (Maths, Physics, Chemistry)</h4>
                <p class="institution">Sri chaitanya junior college</p>
                <p>Completed intermediate education with a strong foundation in analytical and scientific subjects.</p>
            </div>
            <div class="timeline-item glass-card">
                <div class="timeline-dot"></div>
                <div class="timeline-date">2019 - 2020</div>
                <h3>Secondary Education</h3>
                <h4>SSC</h4>
                <p class="institution">Aravinda high school</p>
            </div>
        </div>
    </section>
    """,
    'certifications': """
    <!-- Achievements Section -->
    <section class="achievements" id="achievements">
        <div class="stats-container reveal">
            <div class="stat-item glass-card">
                <div class="stat-icon"><i class="fas fa-project-diagram"></i></div>
                <h3 class="counter" data-target="15">0</h3>
                <p>Projects Completed</p>
            </div>
            <div class="stat-item glass-card">
                <div class="stat-icon"><i class="fas fa-laptop-code"></i></div>
                <h3 class="counter" data-target="20">0</h3>
                <p>Technologies Learned</p>
            </div>
            <div class="stat-item glass-card">
                <div class="stat-icon"><i class="fas fa-code"></i></div>
                <h3 class="counter" data-target="1500">0</h3>
                <p>Coding Hours</p>
            </div>
            <div class="stat-item glass-card">
                <div class="stat-icon"><i class="fas fa-award"></i></div>
                <h3 class="counter" data-target="10">0</h3>
                <p>Academic Achievements</p>
            </div>
        </div>
    </section>

    <!-- Certifications Section -->
    <section class="certifications" id="certifications">
        <h2 class="heading reveal">My <span>Certifications</span></h2>
        <div class="cert-container reveal">
            <div class="cert-box glass-card">
                <div class="cert-icon"><i class="fas fa-certificate"></i></div>
                <h3>Java Full Stack Development</h3>
                <p>Comprehensive certification covering core Java, frontend technologies, and database management.</p>
            </div>
            <div class="cert-box glass-card">
                <div class="cert-icon"><i class="fas fa-certificate"></i></div>
                <h3>Oracle SQL Certified</h3>
                <p>Professional certification demonstrating proficiency in writing complex database queries and procedures.</p>
            </div>
            <div class="cert-box glass-card">
                <div class="cert-icon"><i class="fas fa-certificate"></i></div>
                <h3>React JS Frontend Mastery</h3>
                <p>Advanced training in building responsive, modern single-page applications using React.</p>
            </div>
        </div>
    </section>
    """,
    'contact': """
    <!-- Contact Section -->
    <section class="contact" id="contact">
        <h2 class="heading reveal">Contact <span>Me</span></h2>
        <div class="contact-container reveal">
            <div class="contact-info glass-card">
                <h3>Let's Connect</h3>
                <p>I'm currently available for internship opportunities and collaborative projects. Feel free to reach out!</p>
                <div class="info-item">
                    <div class="icon-circle"><i class="fas fa-phone"></i></div>
                    <div>
                        <h4>Phone</h4>
                        <p>+91 7995350530</p>
                    </div>
                </div>
                <div class="info-item">
                    <div class="icon-circle"><i class="fas fa-envelope"></i></div>
                    <div>
                        <h4>Email</h4>
                        <p><a href="https://mail.google.com/mail/u/0/#inbox" target="_blank" rel="noopener noreferrer">Gmail Inbox</a></p>
                    </div>
                </div>
                <div class="info-item">
                    <div class="icon-circle"><i class="fab fa-linkedin"></i></div>
                    <div>
                        <h4>LinkedIn</h4>
                        <p><a href="https://www.linkedin.com/in/yuva-tharak-peddi-0b6a28311/" target="_blank" rel="noopener noreferrer">yuva-tharak-peddi-0b6a28311</a></p>
                    </div>
                </div>
                <div class="info-item">
                    <div class="icon-circle"><i class="fab fa-github"></i></div>
                    <div>
                        <h4>GitHub</h4>
                        <p><a href="https://github.com/bighacke" target="_blank" rel="noopener noreferrer">bighacke</a></p>
                    </div>
                </div>
            </div>
            <form action="#" class="contact-form glass-card">
                <h3 class="form-title">Send a Message</h3>
                <div class="input-row">
                    <div class="input-group">
                        <input type="text" id="name" required>
                        <label for="name">Your Name</label>
                    </div>
                    <div class="input-group">
                        <input type="email" id="email" required>
                        <label for="email">Email Address</label>
                    </div>
                </div>
                <div class="input-group">
                    <textarea id="message" rows="5" required></textarea>
                    <label for="message">Message</label>
                </div>
                <button type="submit" class="btn primary-btn submit-btn">Send Message <i class="fas fa-paper-plane"></i></button>
            </form>
        </div>
    </section>
    """
}

# Add Featured Projects back into the Home page
index_content = sections['home'] + sections['projects']

pages = {
    'index.html': index_content,
    'about.html': sections['about'],
    'skills.html': sections['skills'],
    'projects.html': sections['projects'],
    'education.html': sections['education'],
    'certifications.html': sections['certifications'],
    'contact.html': sections['contact']
}

for filename, content in pages.items():
    full_page = header_html + content + footer_html
    with open(os.path.join(base_dir, filename), 'w', encoding='utf-8') as f:
        f.write(full_page)

print('All 7 pages regenerated successfully.')
