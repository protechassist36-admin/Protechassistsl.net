import os

files_to_check = [
    'index.html',
    'blog.html',
    'portfolio.html',
    'about.html',
    'services.html',
    'testimonials.html',
    'faq.html',
    'careers.html',
    'contact.html',
    'terms.html',
    'style.css'
]

print(f"Current directory: {os.getcwd()}")
print("\nChecking files:")

for file in files_to_check:
    if os.path.exists(file):
        print(f"✓ {file} exists")
    else:
        print(f"✗ {file} NOT FOUND")

print("\nFiles in current directory:")
for file in os.listdir('.'):
    if file.endswith('.html') or file.endswith('.css'):
        print(f"- {file}")
