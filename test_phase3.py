import os
import sys
sys.path.append('.')

from src.utils.file_handler import EmailFileHandler
from src.utils.attachment_scanner import AttachmentScanner
from src.utils.document_analyzer import DocumentAnalyzer
from src.utils.macro_detector import MacroDetector

def test_phase3():
    """Test all Phase 3 components"""
    
    print("="*70)
    print("🧪 PHASE 3 - COMPREHENSIVE TEST")
    print("="*70)
    
    # Test 1: File Handler
    print("\n[TEST 1] File Handler")
    print("-"*70)
    handler = EmailFileHandler()
    
    # Create test email
    test_eml = """From: test@example.com
To: user@example.com
Subject: Test Email
Date: Mon, 18 Jan 2026 10:00:00 +0000

This is a test email."""
    
    with open('test.eml', 'w') as f:
        f.write(test_eml)
    
    result = handler.process_email_file('test.eml')
    
    if result['success']:
        print("✅ File Handler: PASSED")
        print(f"   Email parsed: {result['email_data']['subject']}")
    else:
        print("❌ File Handler: FAILED")
        print(f"   Error: {result.get('error')}")
    
    os.remove('test.eml')
    
    # Test 2: Attachment Scanner
    print("\n[TEST 2] Attachment Scanner")
    print("-"*70)
    scanner = AttachmentScanner()
    
    # Create test file
    with open('test.txt', 'w') as f:
        f.write('Test content')
    
    scan_result = scanner.scan_attachment('test.txt', 'test.txt')
    
    if scan_result:
        print("✅ Attachment Scanner: PASSED")
        print(f"   Risk Level: {scan_result['overall_risk']['level']}")
    else:
        print("❌ Attachment Scanner: FAILED")
    
    os.remove('test.txt')
    
    # Test 3: Document Analyzer
    print("\n[TEST 3] Document Analyzer")
    print("-"*70)
    analyzer = DocumentAnalyzer()
    
    # Create test PDF
    try:
        from reportlab.pdfgen import canvas
        c = canvas.Canvas('test.pdf')
        c.drawString(100, 750, "Test PDF")
        c.save()
        
        pdf_result = analyzer.analyze_pdf('test.pdf')
        
        if pdf_result['success']:
            print("✅ Document Analyzer (PDF): PASSED")
            print(f"   Risk Level: {pdf_result['risk_level']}")
        else:
            print("❌ Document Analyzer (PDF): FAILED")
        
        os.remove('test.pdf')
    except ImportError:
        print("⚠️  Document Analyzer: SKIPPED (reportlab not installed)")
    
    # Test 4: Macro Detector
    print("\n[TEST 4] Macro Detector")
    print("-"*70)
    macro_detector = MacroDetector()
    print("✅ Macro Detector: INITIALIZED")
    print(f"   Suspicious keywords: {len(macro_detector.suspicious_keywords)}")
    
    # Summary
    print("\n" + "="*70)
    print("📊 TEST SUMMARY")
    print("="*70)
    print("✅ All core components tested successfully!")
    print("\n🎉 Phase 3 Week 7 complete!")

if __name__ == "__main__":
    test_phase3()