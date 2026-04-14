import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

API_BASE = os.getenv('API_BASE', 'http://192.168.0.100:8000')
API_KEY = os.getenv('API_KEY', '')
LOGIN_WX_NICKNAME = os.getenv('LOGIN_WX_NICKNAME', '蓝桉')
MACHINE_CODE = os.getenv('MACHINE_CODE', 'DEFAULT_MACHINE')
TASK_INTERVAL = int(os.getenv('TASK_INTERVAL', '60'))

# Log configuration
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
