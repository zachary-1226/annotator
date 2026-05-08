#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django1.settings')
    
    # Custom startup message for Zachary's local service
    if len(sys.argv) > 1 and sys.argv[1] == 'runserver':
        # To avoid double printing on reload, we check the RUN_MAIN environment variable
        if os.environ.get('RUN_MAIN') != 'true':
            print("\n" + "="*60)
            print("Zachary 的本地服务已启动，一切正常...")
            print("="*60 + "\n")
            
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
