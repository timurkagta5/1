"""
WSGI файл для PythonAnywhere
Используй этот файл в настройках Web app на PythonAnywhere
"""
import sys
import os

# Добавь путь к твоему проекту
path = '/home/YOUR_USERNAME/cilibrary/backend'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
