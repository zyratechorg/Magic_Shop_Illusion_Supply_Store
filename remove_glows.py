import os
import re

# Exact string replacements for logo and specific button glow shadows
replacements = {
    # Logo wand icon glows
    'ri-magic-line text-3xl text-neonPurple neon-text-purple': 'ri-magic-line text-3xl text-neonPurple',
    
    # Button glow shadows
    'hover:shadow-[0_0_15px_rgba(188,19,254,0.3)]': '',
    'hover:shadow-[0_0_30px_#bc13fe]': '',
    'hover:shadow-[0_0_15px_#bc13fe]': '',
    'hover:shadow-[0_0_15px_#f626af]': '',
    'hover:shadow-[0_0_15px_#00d2ff]': '',
    'hover:shadow-[0_0_30px_rgba(188,19,254,0.4)]': '',
    'hover:shadow-[0_0_20px_#00d2ff]': '',
    'hover:shadow-[0_0_30px_#00d2ff]': '',
    'hover:shadow-[0_0_40px_#bc13fe]': '',
    'hover:shadow-[0_0_20px_#f626af]': '',
    'hover:shadow-[0_0_30px_#f626af]': '',
    'hover:shadow-[0_0_20px_#ffd700]': '',
    'hover:shadow-[0_0_30px_#ffd700]': '',
    'hover:shadow-[0_0_30_#bc13fe]': '', # Typo in login.html
    'hover:shadow-[0_0_25px_#bc13fe]': '',
    'shadow-[0_0_30px_#bc13fe]': '',     # Featured video play button
    'shadow-[0_0_30px_#f626af]': '',     # Featured video play button
    
    # Back to top button glows (replaced with standard, clean drop shadows)
    'shadow-[0_0_20px_rgba(168,85,247,0.4)]': 'shadow-lg',
    'hover:shadow-[0_0_30px_rgba(168,85,247,0.6)]': 'hover:shadow-xl'
}

count_updated = 0

for filename in os.listdir('.'):
    if filename.endswith('.html'):
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Apply all replacements
        for target, replacement in replacements.items():
            content = content.replace(target, replacement)
            
        # Clean up any potential double spaces created by removing classes
        content = re.sub(r'\s{2,}', ' ', content)
        # Note: Be careful not to break layout elements, so let's only do space cleaning inside class attributes,
        # or do a more target-specific clean up. Actually, a simple regex for classes is safer:
        # e.g., finding class="..." and collapsing multiple spaces inside the quotes.
        
        def collapse_spaces_in_class(match):
            return match.group(0).replace('  ', ' ')
            
        content = re.sub(r'class="[^"]*"', collapse_spaces_in_class, content)
        
        if content != original_content:
            with open(filename, 'w', encoding='utf-8', newline='') as f:
                f.write(content)
            print(f'Updated {filename}')
            count_updated += 1

print(f'Total HTML files updated: {count_updated}')
