import os
import json
from PIL import Image, ImageDraw

def setup_complete_extension():
    """Create complete browser extension in one go"""
    
    print("="*70)
    print("🔨 COMPLETE EXTENSION SETUP")
    print("="*70)
    
    base = 'browser-extension'
    
    # Create directories
    print("\n📁 Creating directories...")
    os.makedirs(os.path.join(base, 'icons'), exist_ok=True)
    print("✅ Directories created")
    
    # 1. CREATE MANIFEST.JSON
    print("\n📄 Creating manifest.json...")
    manifest = {
        "manifest_version": 3,
        "name": "Phishing Email Detector",
        "version": "1.0.0",
        "description": "AI-powered phishing detection for Gmail",
        "permissions": ["activeTab", "storage"],
        "host_permissions": ["https://mail.google.com/*"],
        "action": {
            "default_popup": "popup.html",
            "default_icon": {
                "16": "icons/icon16.png",
                "48": "icons/icon48.png",
                "128": "icons/icon128.png"
            }
        },
        "content_scripts": [{
            "matches": ["https://mail.google.com/*"],
            "js": ["content.js"],
            "css": ["styles.css"]
        }],
        "background": {"service_worker": "background.js"},
        "icons": {
            "16": "icons/icon16.png",
            "48": "icons/icon48.png",
            "128": "icons/icon128.png"
        }
    }
    
    with open(os.path.join(base, 'manifest.json'), 'w', encoding='utf-8') as f:
        json.dump(manifest, f, indent=2)
    print("✅ manifest.json")
    
    # 2. CREATE POPUP.HTML
    print("\n📄 Creating popup.html...")
    popup_html = '''<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Phishing Detector</title>
    <style>
        body { width: 350px; padding: 20px; font-family: Arial, sans-serif; margin: 0; }
        h1 { font-size: 18px; color: #1a73e8; margin: 0 0 15px 0; }
        .status { padding: 15px; border-radius: 8px; margin: 15px 0; text-align: center; }
        .safe { background: #e6f4ea; color: #137333; border: 1px solid #137333; }
        .danger { background: #fce8e6; color: #c5221f; border: 1px solid #c5221f; }
        button { width: 100%; padding: 12px; background: #1a73e8; color: white; border: none; border-radius: 6px; cursor: pointer; }
        button:hover { background: #1567d3; }
    </style>
</head>
<body>
    <h1>🛡️ Phishing Detector</h1>
    <div id="status" class="status">Ready to scan emails</div>
    <button id="scanButton">Scan Current Email</button>
    <script src="popup.js"></script>
</body>
</html>'''
    
    with open(os.path.join(base, 'popup.html'), 'w', encoding='utf-8') as f:
        f.write(popup_html)
    print("✅ popup.html")
    
    # 3. CREATE POPUP.JS
    print("\n📄 Creating popup.js...")
    popup_js = '''document.getElementById('scanButton').addEventListener('click', async () => {
    const status = document.getElementById('status');
    status.textContent = '🔍 Scanning...';
    status.className = 'status';
    
    const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
    
    if (!tab.url.includes('mail.google.com')) {
        status.textContent = '⚠️ Please open Gmail';
        return;
    }
    
    chrome.tabs.sendMessage(tab.id, { action: 'scan' }, (response) => {
        if (response && response.result) {
            if (response.result === 'safe') {
                status.className = 'status safe';
                status.textContent = '✅ Email appears SAFE';
            } else {
                status.className = 'status danger';
                status.textContent = '🚨 PHISHING DETECTED!';
            }
        } else {
            status.textContent = '⚠️ Could not scan email';
        }
    });
});'''
    
    with open(os.path.join(base, 'popup.js'), 'w', encoding='utf-8') as f:
        f.write(popup_js)
    print("✅ popup.js")
    
    # 4. CREATE CONTENT.JS
    print("\n📄 Creating content.js...")
    content_js = '''chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
    if (request.action === 'scan') {
        // Simple email scanning simulation
        const emailBody = document.body.innerText.toLowerCase();
        const phishingKeywords = ['urgent', 'verify', 'suspended', 'click here', 'winner'];
        
        const hasPhishing = phishingKeywords.some(keyword => emailBody.includes(keyword));
        
        sendResponse({ result: hasPhishing ? 'phishing' : 'safe' });
    }
    return true;
});

console.log('Phishing Detector loaded');'''
    
    with open(os.path.join(base, 'content.js'), 'w', encoding='utf-8') as f:
        f.write(content_js)
    print("✅ content.js")
    
    # 5. CREATE BACKGROUND.JS
    print("\n📄 Creating background.js...")
    background_js = '''chrome.runtime.onInstalled.addListener(() => {
    console.log('Phishing Email Detector installed');
});'''
    
    with open(os.path.join(base, 'background.js'), 'w', encoding='utf-8') as f:
        f.write(background_js)
    print("✅ background.js")
    
    # 6. CREATE STYLES.CSS
    print("\n📄 Creating styles.css...")
    styles_css = '''body { margin: 0; padding: 0; }'''
    
    with open(os.path.join(base, 'styles.css'), 'w', encoding='utf-8') as f:
        f.write(styles_css)
    print("✅ styles.css")
    
    # 7. CREATE ICONS (using existing or create new)
    print("\n🎨 Creating icons...")
    for size in [16, 48, 128]:
        icon_path = os.path.join(base, 'icons', f'icon{size}.png')
        
        # Check if icon already exists
        if os.path.exists(icon_path) and os.path.getsize(icon_path) > 0:
            print(f"✅ icon{size}.png (already exists)")
        else:
            # Create new icon
            img = Image.new('RGBA', (size, size), (26, 115, 232, 255))
            draw = ImageDraw.Draw(img)
            
            margin = size // 6
            center = size // 2
            
            points = [
                (center, margin),
                (size - margin, margin + margin//2),
                (size - margin, center + margin),
                (center, size - margin),
                (margin, center + margin),
                (margin, margin + margin//2)
            ]
            draw.polygon(points, fill='white')
            
            img.save(icon_path, 'PNG')
            print(f"✅ icon{size}.png (created)")
    
    # VERIFICATION
    print("\n" + "="*70)
    print("🔍 VERIFYING ALL FILES...")
    print("="*70)
    
    files_to_check = [
        'manifest.json', 'popup.html', 'popup.js', 
        'content.js', 'background.js', 'styles.css',
        'icons/icon16.png', 'icons/icon48.png', 'icons/icon128.png'
    ]
    
    all_good = True
    for file in files_to_check:
        path = os.path.join(base, file)
        if os.path.exists(path):
            size = os.path.getsize(path)
            print(f"✅ {file} ({size} bytes)")
        else:
            print(f"❌ {file} MISSING!")
            all_good = False
    
    # FINAL MESSAGE
    print("\n" + "="*70)
    if all_good:
        print("✅ EXTENSION SETUP COMPLETE!")
        print("="*70)
        print(f"\n📂 Extension folder: {os.path.abspath(base)}")
        print("\n🚀 LOAD IN CHROME:")
        print("   1. Open Chrome")
        print("   2. Go to: chrome://extensions/")
        print("   3. Enable 'Developer mode' (top-right toggle)")
        print("   4. Click 'Load unpacked'")
        print(f"   5. Select this folder:")
        print(f"      {os.path.abspath(base)}")
        print("\n   ✅ Done! Extension will appear in Chrome!")
    else:
        print("❌ SOME FILES MISSING!")
        print("Run this script again")
    print("="*70)

if __name__ == "__main__":
    setup_complete_extension()