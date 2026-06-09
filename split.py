import os

base_dir = 'c:/Users/yuvat/OneDrive/Documents/Desktop/portfolio'
html_path = os.path.join(base_dir, 'index.html')

with open(html_path, 'r', encoding='utf-8') as f:
    html_content = f.read()

# Split into header, footer, and sections
header_end = html_content.find('<!-- Hero Section -->')
header = html_content[:header_end]

# Update navbar links in header
header = header.replace('href="#home"', 'href="index.html"')
header = header.replace('href="#about"', 'href="about.html"')
header = header.replace('href="#skills"', 'href="skills.html"')
header = header.replace('href="#projects"', 'href="projects.html"')
header = header.replace('href="#education"', 'href="education.html"')
header = header.replace('href="#certifications"', 'href="certifications.html"')
header = header.replace('href="#contact"', 'href="contact.html"')

# Also remove active class from all links
header = header.replace('class="active"', '')

footer_start = html_content.find('<!-- Footer -->')
footer = html_content[footer_start:]

# Fix footer logo link and back to top
footer = footer.replace('href="#home"', 'href="index.html"')

sections = {
    'about.html': ('<!-- About Section -->', '<!-- Skills Section -->'),
    'skills.html': ('<!-- Skills Section -->', '<!-- Projects Section -->'),
    'projects.html': ('<!-- Projects Section -->', '<!-- Education Section -->'),
    'education.html': ('<!-- Education Section -->', '<!-- Achievements Section -->'),
    'certifications.html': ('<!-- Achievements Section -->', '<!-- Contact Section -->'),
    'contact.html': ('<!-- Contact Section -->', '<!-- Footer -->')
}

# The user requested that the Home Page (index.html) has:
# - Hero section
# - Introduction (About)
# - Featured projects
# We will extract those specific blocks for index.html

hero_section = html_content[header_end:html_content.find('<!-- About Section -->')]
about_section = html_content[html_content.find('<!-- About Section -->'):html_content.find('<!-- Skills Section -->')]
projects_section = html_content[html_content.find('<!-- Projects Section -->'):html_content.find('<!-- Education Section -->')]

index_html = header + hero_section + about_section + projects_section + footer

with open(os.path.join(base_dir, 'index.html'), 'w', encoding='utf-8') as f:
    f.write(index_html)

for filename, (start_tag, end_tag) in sections.items():
    start = html_content.find(start_tag)
    end = html_content.find(end_tag)
    section_content = html_content[start:end]
    
    full_html = header + section_content + footer
    with open(os.path.join(base_dir, filename), 'w', encoding='utf-8') as f:
        f.write(full_html)

print('Success')
