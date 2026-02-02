from PIL import Image, ImageDraw
import os

def create_extension_icons():
    """Create valid PNG icons for Chrome extension"""
    
    print("="*60)
    print("🎨 Creating Chrome Extension Icons")
    print("="*60)
    
    icons_dir = 'browser-extension/icons'
    os.makedirs(icons_dir, exist_ok=True)
    
    sizes = [16, 48, 128]
    
    for size in sizes:
        # Create image
        img = Image.new('RGBA', (size, size), color=(26, 115, 232, 255))  # Blue background
        draw = ImageDraw.Draw(img)
        
        # Draw white shield
        margin = size // 6
        center_x = size // 2
        center_y = size // 2
        
        shield_points = [
            (center_x, margin),                      # Top
            (size - margin, margin + margin//2),     # Top right
            (size - margin, center_y + margin),      # Right
            (center_x, size - margin),               # Bottom
            (margin, center_y + margin),             # Left
            (margin, margin + margin//2),            # Top left
        ]
        
        draw.polygon(shield_points, fill='white')
        
        # Add checkmark for larger icons
        if size >= 48:
            check_color = (52, 168, 83)  # Green
            check_width = max(2, size // 16)
            
            # Checkmark lines
            check_x1 = center_x - size // 8
            check_y1 = center_y
            check_x2 = center_x - size // 20
            check_y2 = center_y + size // 8
            check_x3 = center_x + size // 5
            check_y3 = center_y - size // 8
            
            draw.line([(check_x1, check_y1), (check_x2, check_y2)], 
                     fill=check_color, width=check_width)
            draw.line([(check_x2, check_y2), (check_x3, check_y3)], 
                     fill=check_color, width=check_width)
        
        # Save
        filepath = os.path.join(icons_dir, f'icon{size}.png')
        img.save(filepath, 'PNG')
        
        # Verify
        file_size = os.path.getsize(filepath)
        print(f"✅ Created icon{size}.png ({file_size} bytes)")
    
    print("\n" + "="*60)
    print("✅ All icons created successfully!")
    print("="*60)
    print("\n📂 Icons location:")
    print(f"   {os.path.abspath(icons_dir)}")
    print("\n🚀 Now try loading the extension in Chrome!")

if __name__ == "__main__":
    create_extension_icons()