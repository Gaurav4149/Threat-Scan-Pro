# Phishing Detection Configuration

# Email Monitoring
MONITOR_INTERVAL = 300  # seconds (5 minutes)
AUTO_QUARANTINE = True
QUARANTINE_THRESHOLD = 0.7  # 70%

# API Settings
API_HOST = 'localhost'
API_PORT = 5000
DEBUG_MODE = True

# Model Settings
USE_NEURAL_NETWORK = True
NN_MODEL_PATH = 'models/nn_model.h5'

# Reporting
REPORT_OUTPUT_DIR = 'reports/'
INCLUDE_CHARTS = True

# Logging
LOG_LEVEL = 'INFO'
LOG_FILE = 'logs/phishing_detector.log'
# 

