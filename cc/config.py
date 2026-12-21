"""Configuration loader - 프로젝트 루트에 config.ini 사용"""

import os
from pathlib import Path
from typing import Dict, Any
import configparser


def get_config_path() -> Path:
    """프로젝트 루트 디렉토리의 config.ini 경로 반환"""
    # main.py 기준으로 프로젝트 루트 찾기
    current_file = Path(__file__).resolve()
    project_root = current_file.parent.parent  # cc/ 상위 폴더
    return project_root / "config.ini"


def load_config() -> Dict[str, Any]:
    config_path = get_config_path()
    
    if not config_path.exists():
        create_sample_config(config_path)
    
    config = configparser.ConfigParser()
    try:
        with config_path.open(encoding='utf-8') as fh:
            config.read_file(fh)
    except OSError as e:
        raise OSError(f"config.ini를 읽을 수 없습니다: {config_path}") from e
    
    # providers
    providers = []
    if config.has_section('info'):
        providers = [p.strip().lower() for p in config['info'].get('providers', '').split(',') if p.strip()]
    
    # credentials
    credentials = {}
    for section in config.sections():
        if section != 'info':
            credentials[section] = dict(config.items(section))
    
    return {
        'providers': providers or ['aws'],
        'credentials': credentials,
        'config_path': str(config_path)
    }


def create_sample_config(config_path: Path):
    sample = """[info]
# 조회할 클라우드 (aws, azure, gcp 등 쉼표로 구분)
providers = aws

[aws]
aws_access_key_id = YOUR_AWS_ACCESS_KEY_ID
aws_secret_access_key = YOUR_AWS_SECRET_ACCESS_KEY
aws_default_region = ap-northeast-2
"""
    config_path.write_text(sample, encoding='utf-8')
    config_path.chmod(0o600)
    print(f"✅ 샘플 config.ini 생성 완료: {config_path}")
    print("   → 파일을 열어 실제 인증 정보를 입력해주세요.\n")