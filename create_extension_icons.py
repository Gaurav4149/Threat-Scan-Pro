from PIL import Image, ImageDraw, ImageFont
import os

def create_shield_icon(size, filename):
    """
    Create a shield icon for the phishing detector extension
    """
    # Create image with gradient blue background
    img = Image.new('RGB', (size, size), color='#1a73e8')
    draw = ImageDraw.Draw(img)
    
    # Calculate proportions
    margin = size // 8
    shield_top = margin
    shield_bottom = size - margin
    shield_left = margin
    shield_right = size - margin
    shield_center_x = size // 2
    shield_center_y = size // 2
    
    # Draw shield shape (white)
    shield_points = [
        (shield_center_x, shield_top),                    # Top point
        (shield_right, shield_top + margin),              # Top right
        (shield_right, shield_center_y + margin),         # Right side
        (shield_center_x, shield_bottom),                 # Bottom point
        (shield_left, shield_center_y + margin),          # Left side
        (shield_left, shield_top + margin),               # Top left
    ]
    draw.polygon(shield_points, fill='white', outline='white')
    
    # Draw checkmark inside shield (green) for larger icons
    if size >= 48:
        check_color = '#34a853'  # Green
        check_thick = max(2, size // 16)
        
        # Checkmark points
        check_start_x = shield_center_x - size // 8
        check_start_y = shield_center_y
        check_mid_x = shield_center_x - size // 16
        check_mid_y = shield_center_y + size // 8
        check_end_x = shield_center_x + size // 6
        check_end_y = shield_center_y - size // 8
        
        # Draw checkmark
        draw.line(
            [(check_start_x, check_start_y), (check_mid_x, check_mid_y)],
            fill=check_color,
            width=check_thick
        )
        draw.line(
            [(check_mid_x, check_mid_y), (check_end_x, check_end_y)],
            fill=check_color,
            width=check_thick
        )
    
    # Save image
    img.save(filename, 'PNG')
    print(f"✅ Created: {filename} ({size}x{size})")

def create_all_icons():
    """Create all required icon sizes"""
    
    # Create icons directory
    icons_dir = 'browser-extension/icons'
    os.makedirs(icons_dir, exist_ok=True)
    
    print("="*60)
    print("🎨 Creating Extension Icons")
    print("="*60)
    
    # Create icons in different sizes
    sizes = {
        16: 'icon16.png',
        48: 'icon48.png',
        128: 'icon128.png'
    }
    
    for size, filename in sizes.items():
        filepath = os.path.join(icons_dir, filename)
        create_shield_icon(size, filepath)
    
    print("\n" + "="*60)
    print("✅ All icons created successfully!")
    print("="*60)
    print(f"\nIcons saved in: {icons_dir}/")
    print("\nYou can now load the extension in Chrome!")

if __name__ == "__main__":
    create_all_icons()