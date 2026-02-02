"""
API Merger Script
Automatically adds Phase 3 endpoints to your existing api/app.py
"""

import os
import shutil
from datetime import datetime

def backup_existing_api():
    """Backup your current API file"""
    api_path = 'api/app.py'
    
    if not os.path.exists(api_path):
        print("❌ api/app.py not found!")
        print("   Please make sure you're running this from project root")
        return None
    
    # Create backup
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_path = f'api/app.py.backup_{timestamp}'
    
    shutil.copy2(api_path, backup_path)
    print(f"✅ Backed up existing API to: {backup_path}")
    
    return api_path


def add_phase3_imports(api_content):
    """Add Phase 3 imports to the API file"""
    
    # Check if Phase 3 imports already exist
    if 'from email_monitor import EmailMonitor' in api_content:
        print("⚠️  Phase 3 imports already present, skipping...")
        return api_content
    
    # Find where to insert imports (after existing imports)
    import_section = """
# ==================== PHASE 3 IMPORTS ====================
# Import Phase 3 modules
try:
    from email_monitor import EmailMonitor
    from neural_network import PhishingNeuralNetwork
    from report_generator import PhishingReportGenerator
    PHASE3_AVAILABLE = True
    print("✅ Phase 3 modules loaded")
except ImportError as e:
    print(f"⚠️  Phase 3 modules not found: {e}")
    print("   Some features will be disabled.")
    PHASE3_AVAILABLE = False
    EmailMonitor = None
    PhishingNeuralNetwork = None
    PhishingReportGenerator = None

"""
    
    # Find the best place to insert (after imports, before app creation)
    if 'app = Flask' in api_content:
        # Insert before Flask app creation
        parts = api_content.split('app = Flask', 1)
        return parts[0] + import_section + 'app = Flask' + parts[1]
    else:
        # Just add after imports
        lines = api_content.split('\n')
        for i, line in enumerate(lines):
            if line.startswith('from ') or line.startswith('import '):
                continue
            else:
                # Found first non-import line
                lines.insert(i, import_section)
                break
        return '\n'.join(lines)


def add_phase3_initialization(api_content):
    """Add Phase 3 component initialization"""
    
    if 'monitor = EmailMonitor' in api_content:
        print("⚠️  Phase 3 initialization already present, skipping...")
        return api_content
    
    init_section = """
# ==================== PHASE 3 INITIALIZATION ====================
# Initialize Phase 3 components
if PHASE3_AVAILABLE:
    try:
        monitor = EmailMonitor(db_path='data/phishing_detector.db')
        report_gen = PhishingReportGenerator(db_path='data/phishing_detector.db')
        print("✅ Email monitor initialized")
        print("✅ Report generator initialized")
        
        # Load Neural Network (if trained)
        try:
            nn_model = PhishingNeuralNetwork()
            nn_model.load_model()
            print("✅ Neural Network model loaded")
        except Exception as e:
            nn_model = None
            print(f"⚠️  Neural Network not loaded: {e}")
            print("   Train with: python neural_network.py")
    except Exception as e:
        print(f"❌ Phase 3 initialization error: {e}")
        monitor = None
        report_gen = None
        nn_model = None
else:
    monitor = None
    report_gen = None
    nn_model = None

"""
    
    # Insert after CORS initialization or after app creation
    if 'CORS(app)' in api_content:
        parts = api_content.split('CORS(app)', 1)
        return parts[0] + 'CORS(app)' + init_section + parts[1]
    elif 'app = Flask' in api_content:
        # Find the line after Flask app creation
        lines = api_content.split('\n')
        for i, line in enumerate(lines):
            if 'app = Flask' in line:
                lines.insert(i + 1, init_section)
                break
        return '\n'.join(lines)
    
    return api_content


def add_phase3_endpoints(api_content):
    """Add Phase 3 endpoints to the API"""
    
    if '/api/monitoring/add-account' in api_content:
        print("⚠️  Phase 3 endpoints already present, skipping...")
        return api_content
    
    endpoints_section = """

# ==================== PHASE 3: MONITORING ENDPOINTS ====================

@app.route('/api/monitoring/add-account', methods=['POST'])
def add_monitoring_account():
    \"\"\"Add email account to monitoring\"\"\"
    if not monitor:
        return jsonify({'error': 'Monitoring service not available'}), 503
    
    data = request.json
    try:
        monitor.add_email_account(
            email_address=data['email'],
            imap_server=data['imap_server'],
            imap_port=data.get('imap_port', 993),
            auto_quarantine=data.get('auto_quarantine', True),
            quarantine_threshold=data.get('quarantine_threshold', 0.7)
        )
        return jsonify({'success': True, 'message': 'Email account added for monitoring'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/monitoring/scan-mailbox', methods=['POST'])
def scan_mailbox():
    \"\"\"Manually trigger mailbox scan\"\"\"
    if not monitor:
        return jsonify({'error': 'Monitoring service not available'}), 503
    
    data = request.json
    try:
        monitor.process_mailbox(
            email_address=data['email'],
            password=data['password'],
            imap_server=data['imap_server'],
            imap_port=data.get('imap_port', 993),
            folder=data.get('folder', 'INBOX'),
            limit=data.get('limit', 10)
        )
        return jsonify({'success': True, 'message': 'Mailbox scan completed'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/monitoring/stats', methods=['GET'])
def get_monitoring_stats():
    \"\"\"Get monitoring statistics\"\"\"
    if not monitor:
        return jsonify({'error': 'Monitoring service not available'}), 503
    
    try:
        stats = monitor.get_monitoring_stats()
        return jsonify({'success': True, 'stats': stats})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ==================== PHASE 3: QUARANTINE ENDPOINTS ====================

@app.route('/api/quarantine/list', methods=['GET'])
def list_quarantine():
    \"\"\"Get quarantined emails\"\"\"
    if not monitor:
        return jsonify({'error': 'Quarantine service not available'}), 503
    
    try:
        quarantined = monitor.get_quarantined_emails()
        return jsonify({'success': True, 'quarantined_emails': quarantined, 'count': len(quarantined)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/quarantine/release', methods=['POST'])
def release_quarantine():
    \"\"\"Release email from quarantine\"\"\"
    if not monitor:
        return jsonify({'error': 'Quarantine service not available'}), 503
    
    data = request.json
    try:
        monitor.release_from_quarantine(data['email_id'])
        return jsonify({'success': True, 'message': 'Email released from quarantine'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ==================== PHASE 3: NEURAL NETWORK ENDPOINTS ====================

@app.route('/api/nn/predict', methods=['POST'])
def nn_predict():
    \"\"\"Predict using Neural Network\"\"\"
    if not nn_model:
        return jsonify({'error': 'Neural Network not available'}), 503
    
    data = request.json
    try:
        features = data.get('features', {})
        result = nn_model.predict_single(features)
        return jsonify({'success': True, 'prediction': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/nn/scan-email', methods=['POST'])
def nn_scan_email():
    \"\"\"Scan email using Neural Network\"\"\"
    if not nn_model:
        return jsonify({'error': 'Neural Network not available'}), 503
    
    data = request.json
    try:
        # Build features from email data
        urls = data.get('urls', [])
        features = {
            'url_length': len(urls[0]) if urls else 0,
            'num_dots': urls[0].count('.') if urls else 0,
            'num_hyphens': urls[0].count('-') if urls else 0,
            'num_digits': sum(c.isdigit() for c in urls[0]) if urls else 0,
            'has_ip': 0,
            'has_at': 0,
            'suspicious_tld': 0,
            'domain_age': 0,
            'ssl_valid': 1,
            'url_entropy': 3.5,
            'has_suspicious_words': 0,
            'redirect_count': 0,
            'external_links': len(urls),
            'suspicious_port': 0,
            'vt_malicious': 0,
            'reputation_score': 0.5
        }
        
        result = nn_model.predict_single(features)
        return jsonify({
            'success': True,
            'email_data': {'sender': data.get('sender'), 'subject': data.get('subject')},
            'prediction': result,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ==================== PHASE 3: REPORTING ENDPOINTS ====================

@app.route('/api/reports/generate', methods=['POST'])
def generate_report():
    \"\"\"Generate PDF report\"\"\"
    if not report_gen:
        return jsonify({'error': 'Reporting service not available'}), 503
    
    data = request.json
    try:
        report_type = data.get('report_type', 'full')
        output_filename = f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        output_path = os.path.join('reports', output_filename)
        
        os.makedirs('reports', exist_ok=True)
        report_gen.generate_report(output_path=output_path, report_type=report_type)
        
        return jsonify({
            'success': True,
            'report_path': output_path,
            'download_url': f'/api/reports/download/{output_filename}'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/reports/download/<filename>', methods=['GET'])
def download_report(filename):
    \"\"\"Download generated report\"\"\"
    try:
        file_path = os.path.join('reports', filename)
        if not os.path.exists(file_path):
            return jsonify({'error': 'Report not found'}), 404
        
        return send_file(file_path, as_attachment=True, download_name=filename, mimetype='application/pdf')
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/reports/incident', methods=['POST'])
def generate_incident_report():
    \"\"\"Generate incident report for specific email\"\"\"
    if not report_gen:
        return jsonify({'error': 'Reporting service not available'}), 503
    
    data = request.json
    try:
        email_id = data['email_id']
        output_filename = f"incident_{email_id[:8]}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        output_path = os.path.join('reports', output_filename)
        
        os.makedirs('reports', exist_ok=True)
        result = report_gen.generate_incident_report(email_id=email_id, output_path=output_path)
        
        if result:
            return jsonify({
                'success': True,
                'report_path': output_path,
                'download_url': f'/api/reports/download/{output_filename}'
            })
        else:
            return jsonify({'error': 'Email not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ==================== PHASE 3: DASHBOARD ENDPOINTS ====================

@app.route('/api/dashboard/overview', methods=['GET'])
def dashboard_overview():
    \"\"\"Get comprehensive dashboard data\"\"\"
    try:
        overview = {}
        
        if monitor:
            overview['monitoring'] = monitor.get_monitoring_stats()
            
            # Get recent threats
            import sqlite3
            conn = sqlite3.connect('data/phishing_detector.db')
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT sender, subject, threat_score, scan_date, quarantined
                FROM monitored_emails
                WHERE is_phishing = 1
                ORDER BY scan_date DESC
                LIMIT 5
            ''')
            
            recent_threats = []
            for row in cursor.fetchall():
                recent_threats.append({
                    'sender': row[0],
                    'subject': row[1],
                    'threat_score': row[2],
                    'scan_date': row[3],
                    'quarantined': bool(row[4])
                })
            
            conn.close()
            overview['recent_threats'] = recent_threats
        
        overview['models_available'] = {
            'neural_network': nn_model is not None,
            'phase3': PHASE3_AVAILABLE
        }
        
        return jsonify({'success': True, 'overview': overview})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    \"\"\"API health check\"\"\"
    return jsonify({
        'status': 'healthy',
        'components': {
            'neural_network': nn_model is not None,
            'monitoring': monitor is not None,
            'reporting': report_gen is not None,
            'phase3': PHASE3_AVAILABLE
        },
        'timestamp': datetime.now().isoformat()
    })

"""
    
    # Add endpoints before the if __name__ == '__main__' block
    if "if __name__ == '__main__':" in api_content:
        parts = api_content.split("if __name__ == '__main__':", 1)
        return parts[0] + endpoints_section + "\n\nif __name__ == '__main__':" + parts[1]
    else:
        # Just append to the end
        return api_content + endpoints_section


def merge_api():
    """Main function to merge API files"""
    print("="*60)
    print("API Merger - Adding Phase 3 Endpoints")
    print("="*60 + "\n")
    
    # Step 1: Backup
    api_path = backup_existing_api()
    if not api_path:
        return False
    
    # Step 2: Read existing API
    print("\n📖 Reading existing API file...")
    with open(api_path, 'r', encoding='utf-8') as f:
        api_content = f.read()
    
    # Step 3: Add Phase 3 imports
    print("📦 Adding Phase 3 imports...")
    api_content = add_phase3_imports(api_content)
    
    # Step 4: Add Phase 3 initialization
    print("🔧 Adding Phase 3 initialization...")
    api_content = add_phase3_initialization(api_content)
    
    # Step 5: Add Phase 3 endpoints
    print("🌐 Adding Phase 3 endpoints...")
    api_content = add_phase3_endpoints(api_content)
    
    # Step 6: Write merged API
    print("\n💾 Writing merged API file...")
    with open(api_path, 'w', encoding='utf-8') as f:
        f.write(api_content)
    
    print("\n" + "="*60)
    print("✅ API Merge Complete!")
    print("="*60)
    print("\nNew endpoints added:")
    print("  • /api/monitoring/* (3 endpoints)")
    print("  • /api/quarantine/* (2 endpoints)")
    print("  • /api/nn/* (2 endpoints)")
    print("  • /api/reports/* (3 endpoints)")
    print("  • /api/dashboard/* (2 endpoints)")
    print("\nTotal: 12 new endpoints")
    print("\n✅ Your existing endpoints are preserved")
    print("✅ Backup saved with timestamp")
    print("\nNext step: Run your API server!")
    print("  python api/app.py")
    
    return True


if __name__ == "__main__":
    import sys
    
    # Check if running from project root
    if not os.path.exists('api'):
        print("❌ Error: Must run from project root directory")
        print("   (The directory containing 'api/' folder)")
        sys.exit(1)
    
    # Run merger
    success = merge_api()
    sys.exit(0 if success else 1)