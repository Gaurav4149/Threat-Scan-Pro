import os
from dotenv import load_dotenv

load_dotenv()

print("="*70)
print("🔍 CHECKING GMAIL CONFIGURATION")
print("="*70)

email = os.getenv('GMAIL_EMAIL')
password = os.getenv('GMAIL_APP_PASSWORD')

print(f"\n1. Gmail Email:")
if email:
    print(f"   ✅ {email}")
else:
    print(f"   ❌ NOT SET!")
    print(f"   Add to .env: GMAIL_EMAIL=your.email@gmail.com")

print(f"\n2. Gmail App Password:")
if password:
    # Show only first and last 4 characters for security
    masked = password[:4] + '*' * (len(password) - 8) + password[-4:]
    print(f"   ✅ {masked} (length: {len(password)} characters)")
    
    if len(password) != 16:
        print(f"   ⚠️  WARNING: App passwords are usually 16 characters!")
        print(f"   Your password is {len(password)} characters")
    
    if ' ' in password:
        print(f"   ❌ ERROR: Password contains spaces! Remove them!")
else:
    print(f"   ❌ NOT SET!")
    print(f"   Add to .env: GMAIL_APP_PASSWORD=your_app_password")

print("\n" + "="*70)

if email and password:
    print("✅ Configuration looks good!")
    print("\n🧪 Testing connection...")
    
    try:
        from src.utils.email_monitor import EmailMonitor
        monitor = EmailMonitor()
        
        if monitor.connect():
            print("✅ CONNECTION SUCCESSFUL!")
            print("🎉 You can now use email monitoring!")
            monitor.disconnect()
        else:
            print("❌ Connection failed")
            print("\n💡 Possible reasons:")
            print("   - Wrong email or password")
            print("   - IMAP not enabled in Gmail")
            print("   - 2-Step Verification not enabled")
            print("\n📝 To fix:")
            print("   1. Enable IMAP: https://mail.google.com/mail/u/0/#settings/fwdandpop")
            print("   2. Enable 2-Step Verification: https://myaccount.google.com/security")
            print("   3. Generate new App Password: https://myaccount.google.com/apppasswords")
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
else:
    print("❌ Configuration incomplete!")
    print("\n📝 Steps to fix:")
    print("   1. Get App Password: https://myaccount.google.com/apppasswords")
    print("   2. Open .env file")
    print("   3. Add:")
    print("      GMAIL_EMAIL=your.email@gmail.com")
    print("      GMAIL_APP_PASSWORD=your_16char_password")
    print("   4. Save .env file")
    print("   5. Run this script again")

print("="*70)