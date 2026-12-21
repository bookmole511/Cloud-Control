from libcloud.compute.types import Provider
from libcloud.compute.providers import get_driver
from .base import CloudProvider


class AWSProvider(CloudProvider):
    """AWS Provider"""
    
    def _create_driver(self):
        if isinstance(self.credentials, dict) and 'aws' in self.credentials:
            cred = self.credentials['aws']
        else:
            cred = self.credentials

        access_key = cred.get('aws_access_key_id')
        secret_key = cred.get('aws_secret_access_key')
        region = cred.get('aws_default_region')

        if not access_key or not secret_key:
            raise KeyError("aws_access_key_id 또는 aws_secret_access_key가 config.ini에 없습니다.")

        if not region:
            region = 'ap-northeast-2'
            print(f"aws_default_region이 설정되지 않아 기본값(ap-northeast-2)을 사용합니다.")

        print(f"AWS Region: {region}")

        driver = get_driver(Provider.EC2)
        return driver(access_key, secret_key, region=region)
    
    def list_nodes(self):
        nodes = self.driver.list_nodes()
        for node in nodes:
            node.cloud = "aws"
            node.cloud_disp = "AWS"
            node.private_ip = node.private_ips[0] if node.private_ips else None
            node.public_ip = node.public_ips[0] if node.public_ips else None
            node.zone = node.extra.get('availability', '')
        return nodes
    
    def _get_node(self, instance_id: str):
        nodes = self.driver.list_nodes()
        node = next((n for n in nodes if n.id == instance_id or n.name == instance_id), None)
        if not node:
            raise ValueError(f"인스턴스를 찾을 수 없습니다: {instance_id}")
        return node

    def start_instance(self, instance_id: str):
        try:
            node = self._get_node(instance_id)
            return self.driver.ex_start_node(node)
        except Exception as e:
            raise Exception(f"AWS 인스턴스 시작 실패: {e}")
    
    def stop_instance(self, instance_id: str):
        try:
            node = self._get_node(instance_id)
            return self.driver.ex_stop_node(node)
        except Exception as e:
            raise Exception(f"AWS 인스턴스 정지 실패: {e}")
        
    def terminate_instance(self, instance_id: str):
        try:
            # 인스턴스 ID로 Node 객체 찾기
            nodes = self.driver.list_nodes()
            node = next((n for n in nodes if n.id == instance_id or n.name == instance_id), None)
            
            if not node:
                raise ValueError(f"인스턴스를 찾을 수 없습니다: {instance_id}")
            
            result = self.driver.destroy_node(node)
            print(f"AWS 인스턴스 완전 종료 요청 성공: {instance_id}")
            return result
        except Exception as e:
            raise Exception(f"AWS 인스턴스 종료 실패: {e}")