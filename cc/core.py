from typing import List, Dict, Any

from .config import load_config
from .providers import get_provider_manager


class CloudControl:
    def __init__(self, requested_providers=None):
        print("CloudControl 초기화 시작...")
        self.config = load_config()
        
        # 사용자가 입력한 providers만 필터링
        if requested_providers:
            self.providers_to_use = [p.strip().lower() for p in requested_providers 
                                   if p.strip().lower() in self.config.get('providers', [])]
        else:
            self.providers_to_use = self.config.get('providers', [])
        
        print(f"   선택된 Providers: {self.providers_to_use}")
        
        self.managers = {}
        self._init_providers()

    def _init_providers(self):
        for provider_name in self.providers_to_use:
            print(f"{provider_name.upper()} 프로바이더 초기화 중...")
            try:
                cred = self.config['credentials'].get(provider_name)
                if not cred:
                    print(f"{provider_name} credential이 없습니다.")
                    continue
                
                manager = get_provider_manager(provider_name, {provider_name: cred})
                self.managers[provider_name] = manager
                print(f"{provider_name.upper()} 연결 성공")
            except Exception as e:
                print(f"{provider_name.upper()} 초기화 실패 → {type(e).__name__}: {e}")

    def list_instances(self) -> List[Dict[str, Any]]:
        print("\n인스턴스 조회 시작...")
        all_nodes = []
        
        for name, manager in self.managers.items():
            print(f"{name.upper()} 조회 중...")
            try:
                nodes = manager.list_nodes()
                print(f"{name.upper()}: {len(nodes)}개 인스턴스")
                all_nodes.extend(nodes)
            except Exception as e:
                print(f"{name.upper()} 조회 실패: {e}")
        
        return all_nodes
    
    def terminate_instance(self, instance_id: str, provider: str = None):
        """인스턴스 삭제"""
        if not provider and len(self.managers) == 1:
            provider = list(self.managers.keys())[0]
        
        if provider and provider in self.managers:
            print(f"🗑️  {provider.upper()} 인스턴스 삭제 중: {instance_id}")
            return self.managers[provider].terminate_instance(instance_id)
        else:
            raise ValueError(f"프로바이더를 지정해주세요. (현재: {list(self.managers.keys())})")