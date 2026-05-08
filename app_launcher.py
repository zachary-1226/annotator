# app_launcher.py
# Local launcher for Zachary's application

import os
import sys

if __name__ == '__main__':
    print("正在启动 Zachary 的本地服务...")
    os.system("python zachary_service.py runserver")
