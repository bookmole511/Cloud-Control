from cc.config import load_config

def test_config():
    try:
        config = load_config()
        
        print("load_config() 실행 성공!")
        print(f"   * Config 파일 경로: {config.get('config_path', '알 수 없음')}")
        print(f"   * Providers: {config.get('providers')}")
        print(f"   * 등록된 클라우드 수: {len(config.get('credentials', {}))}")
        
        # 상세 출력
        print("\n=== Credentials 정보 ===")
        for provider, cred in config['credentials'].items():
            print(f"[{provider.upper()}]")
            for key, value in cred.items():
                if 'key' in key.lower() or 'secret' in key.lower() or 'password' in key.lower():
                    print(f"   {key} = ********** (숨김)")
                else:
                    print(f"   {key} = {value}")
            print()
            
    except Exception as e:
        print(f"load_config() 실패: {e}")

if __name__ == "__main__":
    test_config()