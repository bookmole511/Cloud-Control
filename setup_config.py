#!/usr/bin/env python3

import sys
from pathlib import Path
import configparser

# Allow `python setup_config.py` from another working directory.
_PROJECT_ROOT = Path(__file__).resolve().parent
if str(_PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(_PROJECT_ROOT))

from cc.config import get_config_path

def setup_config():
    print("=== Cloud Control 설정 도우미 ===\n")
    
    config_path = get_config_path()
    
    if config_path.exists():
        print(f"config.ini이 이미 존재합니다: {config_path}")
        overwrite = input("덮어쓰시겠습니까? (y/N): ").strip().lower()
        if overwrite != 'y':
            return
    
    print("AWS 설정을 입력해주세요.\n")
    
    aws_key = input("AWS Access Key ID: ").strip()
    aws_secret = input("AWS Secret Access Key: ").strip()
    region = input("Default Region (기본: ap-northeast-2): ").strip() or "ap-northeast-2"
    
    config = configparser.ConfigParser()
    config['info'] = {'providers': 'aws'}
    config['aws'] = {
        'aws_access_key_id': aws_key,
        'aws_secret_access_key': aws_secret,
        'aws_default_region': region
    }
    
    with open(config_path, 'w', encoding='utf-8') as f:
        config.write(f)
    config_path.chmod(0o600)
    
    print(f"\nconfig.ini 설정 완료: {config_path.absolute()}")
    print("   이제 `python main.py`를 실행할 수 있습니다.")

if __name__ == "__main__":
    setup_config()
