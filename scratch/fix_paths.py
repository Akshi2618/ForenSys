import os, glob

html_files = glob.glob('frontend/*.html')
print(f'Found {len(html_files)} HTML files')

for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    new_content = content
    # Replace CSS references
    new_content = new_content.replace('href="css/styles.css"', 'href="/css/styles.css"')
    new_content = new_content.replace('href="css/style.css"', 'href="/css/styles.css"')
    
    # Replace JS references
    new_content = new_content.replace('src="js/api.js"', 'src="/js/api.js"')
    new_content = new_content.replace('src="js/app.js"', 'src="/js/app.js"')
    
    # Replace image references
    new_content = new_content.replace("url('images/", "url('/images/")
    new_content = new_content.replace('src="images/', 'src="/images/')

    if new_content != content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f'Updated root-relative asset paths in: {filepath}')

print('ALL HTML ASSET PATHS FIXED!')
