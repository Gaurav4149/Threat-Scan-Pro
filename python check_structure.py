"""
Project Structure Checker
Finds your API file and shows your project structure
"""

import os
import sys

def check_structure():
    """Check and display project structure"""
    print("="*60)
    print("Project Structure Checker")
    print("="*60 + "\n")
    
    print("Current directory:", os.getcwd())
    print("\n📁 Files and folders in current directory:\n")
    
    items = os.listdir('.')
    folders = []
    py_files = []
    other_files = []
    
    for item in items:
        if os.path.isdir(item) and not item.startswith('.'):
            folders.append(item)
        elif item.endswith('.py'):
            py_files.append(item)
        elif not item.startswith('.'):
            other_files.append(item)
    
    print("📂 Folders:")
    for folder in sorted(folders):
        print(f"   {folder}/")
    
    print("\n🐍 Python files:")
    for file in sorted(py_files):
        print(f"   {file}")
    
    print("\n📄 Other files:")
    for file in sorted(other_files)[:10]:  # Show first 10
        print(f"   {file}")
    
    # Check for API file locations
    print("\n" + "="*60)
    print("Looking for API file...")
    print("="*60 + "\n")
    
    api_locations = []
    
    # Check common locations
    if os.path.exists('api/app.py'):
        api_locations.append('api/app.py')
        print("✅ Found: api/app.py")
    
    if os.path.exists('src/api/app.py'):
        api_locations.append('src/api/app.py')
        print("✅ Found: src/api/app.py")
    
    if os.path.exists('app.py'):
        api_locations.append('app.py')
        print("✅ Found: app.py (in root)")
    
    if os.path.exists('enhanced_api.py'):
        api_locations.append('enhanced_api.py')
        print("✅ Found: enhanced_api.py (in root)")
    
    # Search in subdirectories
    for folder in folders:
        if folder in ['venv', 'Include', 'Lib', 'Scripts', '.git', '__pycache__']:
            continue
        
        for root, dirs, files in os.walk(folder):
            # Skip venv and other irrelevant folders
            dirs[:] = [d for d in dirs if d not in ['venv', '__pycache__', '.git']]
            
            if 'app.py' in files:
                path = os.path.join(root, 'app.py')
                api_locations.append(path)
                print(f"✅ Found: {path}")
    
    if not api_locations:
        print("❌ No API file found!")
        print("\n💡 Suggestion:")
        print("   You might need to create an API file or")
        print("   Use enhanced_api.py directly")
    
    print("\n" + "="*60)
    print("Checking Phase 3 files...")
    print("="*60 + "\n")
    
    required_files = [
        'email_monitor.py',
        'neural_network.py',
        'report_generator.py',
        'setup.py'
    ]
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING")
    
    print("\n" + "="*60)
    print("RECOMMENDATION:")
    print("="*60 + "\n")
    
    if 'enhanced_api.py' in py_files:
        print("✅ You have enhanced_api.py")
        print("\n🎯 EASIEST OPTION:")
        print("   Just run the enhanced API directly:")
        print("   python enhanced_api.py")
        print("\n   This has everything already merged!")
    
    if api_locations:
        print(f"\n📂 API file(s) found at:")
        for loc in api_locations:
            print(f"   {loc}")
        
        if len(api_locations) == 1 and api_locations[0] != 'api/app.py':
            print(f"\n💡 Your API is at: {api_locations[0]}")
            print("   I'll create a custom merger for your structure")
    
    return api_locations

if __name__ == "__main__":
    api_files = check_structure()
    
    if not api_files and os.path.exists('enhanced_api.py'):
        print("\n" + "="*60)
        print("🚀 QUICK START")
        print("="*60)
        print("\nSince you have enhanced_api.py, just run:")
        print("\n1. python setup.py          # Train neural network")
        print("2. python enhanced_api.py   # Start server")
        print("\nThat's it! No merge needed!")