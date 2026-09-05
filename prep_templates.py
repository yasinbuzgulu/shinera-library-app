import os
import glob

def prepend_i18n(filepath):
    with open(filepath, 'r') as f:
        content = f.read()
    
    if '{% load i18n %}' not in content and '{% extends' not in content:
        # If it doesn't extend anything, just put it at the top
        content = '{% load i18n %}\n' + content
    elif '{% load i18n %}' not in content and '{% extends' in content:
        # Put it right after the extends tag
        lines = content.split('\n')
        for i, line in enumerate(lines):
            if '{% extends' in line:
                lines.insert(i + 1, '{% load i18n %}')
                break
        content = '\n'.join(lines)
        
    with open(filepath, 'w') as f:
        f.write(content)

for root, _, files in os.walk('.'):
    if 'venv' in root: continue
    for file in files:
        if file.endswith('.html'):
            prepend_i18n(os.path.join(root, file))
