#!/usr/bin/env python3
"""Cloud Control CLI - 단일 명령어 모드"""

import argparse
import sys
from cc.core import CloudControl
from cc.utils import print_instances_table
from cc.config import load_config
from setup_config import setup_config


def main():
    parser = argparse.ArgumentParser(description="Cloud Control - Multi Cloud Instance Manager")
    
    # mutually exclusive group (하나만 선택 가능)
    group = parser.add_mutually_exclusive_group(required=True)
    
    group.add_argument('-rc', '--read-config', action='store_true',
                        help='config.ini 내용 확인')
    group.add_argument('-sc', '--setup-config', action='store_true',
                        help='config.ini 설정 도우미 실행')
    group.add_argument('-ri', '--read-instances', action='store_true',
                        help='인스턴스 목록 조회 (기본)')
    group.add_argument('-st', '--start', type=str, metavar='INSTANCE_ID',
                    help='인스턴스 시작 (ID 입력)')
    group.add_argument('-sp', '--stop', type=str, metavar='INSTANCE_ID',
                    help='인스턴스 중지 (ID 입력)')
    group.add_argument('-t', '--terminate', type=str, metavar='INSTANCE_ID',
                    help='인스턴스 완전 종료 (ID 입력)')
    parser.add_argument('--provider', type=str, default=None, help='프로바이더 지정 (aws)')
    parser.add_argument('--cloud', type=str, default='all',
                        help='조회할 클라우드 (aws / azure / gcp / all) - -ri와 함께 사용')

    args = parser.parse_args()

    # 1. 설정 도우미
    if args.setup_config:
        setup_config()
        return

    # 2. config 확인
    if args.read_config:
        try:
            config = load_config()
            print("config.ini 로드 성공")
            print(f"   경로: {config.get('config_path')}")
            print(f"   Providers: {config.get('providers')}")
            print("\n=== Credentials ===")
            for provider, cred in config['credentials'].items():
                print(f"[{provider.upper()}]")
                for k, v in cred.items():
                    masked = "**********" if ('key' in k.lower() or 'secret' in k.lower()) else v
                    print(f"   {k}: {masked}")
        except Exception as e:
            print(f"config 읽기 실패: {e}")
            sys.exit(1)
        return

    # 3. 인스턴스 조회
    if args.read_instances:
        try:
            requested = None if args.cloud.lower() == 'all' else [args.cloud.lower()]
            cc = CloudControl(requested_providers=requested)
            instances = cc.list_instances()

            if instances:
                print_instances_table(instances)
                print(f"\n총 {len(instances)}개 인스턴스 발견")
            else:
                print("조회된 인스턴스가 없습니다.")
        except Exception as e:
            print(f"인스턴스 조회 실패: {e}")
            sys.exit(1)
        return

    # 4. 인스턴스 시작
    if args.start:
        try:
            cc = CloudControl(requested_providers=[args.provider] if args.provider else None)
            cc.start_instance(args.start, args.provider)
            print(f"인스턴스 {args.start} 시작 요청 완료")
        except Exception as e:
            print(f"시작 실패: {e}")
            sys.exit(1)
        return

    # 5. 인스턴스 중지
    if args.stop:
        try:
            cc = CloudControl(requested_providers=[args.provider] if args.provider else None)
            cc.stop_instance(args.stop, args.provider)
            print(f"인스턴스 {args.stop} 중지 요청 완료")
        except Exception as e:
            print(f"중지 실패: {e}")
            sys.exit(1)
        return

    # 6. 인스턴스 삭제
    if args.terminate:
        try:
            cc = CloudControl(requested_providers=[args.provider] if args.provider else None)
            result = cc.terminate_instance(args.terminate, args.provider)
            print(f"인스턴스 {args.terminate} 삭제 요청 완료")
        except Exception as e:
            print(f"삭제 실패: {e}")
            sys.exit(1)
        return

if __name__ == "__main__":
    main()
