import os
import re

def update_html_files():
    count_total = 0
    
    # Desktop menu patterns
    desktop_pattern = re.compile(
        r'(<a href="museum\.html" class="text-sm font-medium (?:text-neonPurple|hover:text-neonPurple) transition-colors">The Museum</a>)'
    )
    desktop_replacement = r'\1 <a href="shop.html" class="text-sm font-medium hover:text-neonPurple transition-colors">Shop</a>'
    
    # Mobile menu patterns
    mobile_pattern = re.compile(
        r'(<a href="museum\.html" class="text-lg font-medium (?:text-neonPurple|hover:text-neonPurple)(?:\s+transition-colors)?\s+border-b border-white/5 pb-2">The Museum</a>)'
    )
    mobile_replacement = r'\1 <a href="shop.html" class="text-lg font-medium hover:text-neonPurple transition-colors border-b border-white/5 pb-2">Shop</a>'
    
    # Footer patterns
    footer_pattern = re.compile(
        r'(<li><a href="museum\.html" class="text-white/50 hover:text-white hover:translate-x-1 transition-all flex items-center gap-2">\s*<i class="ri-arrow-right-s-line text-neonPurple"></i>\s*The Museum</a></li>)'
    )
    footer_replacement = r'\1\n                            <li><a href="shop.html" class="text-white/50 hover:text-white hover:translate-x-1 transition-all flex items-center gap-2"><i class="ri-arrow-right-s-line text-neonPurple"></i> Supply Store</a></li>'

    for f_name in os.listdir('.'):
        if f_name.endswith('.html') and f_name != 'shop.html':
            with open(f_name, 'r', encoding='utf-8') as f:
                content = f.read()
                
            original_content = content
            
            # Check if shop.html link is already there to prevent duplicate insertions
            if 'href="shop.html"' in content:
                print(f"Skipping {f_name} (shop link already exists)")
                continue
                
            # Perform replacements
            content = desktop_pattern.sub(desktop_replacement, content)
            content = mobile_pattern.sub(mobile_replacement, content)
            content = footer_pattern.sub(footer_replacement, content)
            
            if content != original_content:
                with open(f_name, 'w', encoding='utf-8', newline='') as f:
                    f.write(content)
                print(f"Updated {f_name}")
                count_total += 1
            else:
                print(f"No changes made to {f_name}")
                
    print(f"Total files updated: {count_total}")

if __name__ == '__main__':
    update_html_files()
