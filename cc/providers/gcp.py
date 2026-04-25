# GCP Provider 구현
from libcloud.compute.types import Provider
from libcloud.compute.providers import get_driver
from .base import CloudProvider


class GCPProvider(CloudProvider):
    """GCP Provider"""
    
    def _create_driver(self):
        driver = get_driver(Provider.GCE)
        return driver(
            user_id=self.credentials.get('gcp_svc_acct_email'),
            key=self.credentials.get('gcp_pem_file'),
            project=self.credentials['gcp_proj_id'],
            auth_type='SA'
        )
    
    def list_nodes(self):
        nodes = self.driver.list_nodes()
        for node in nodes:
            node.cloud = "gcp"
            node.cloud_disp = "GCP"
            node.private_ips = node.private_ips[0] if node.private_ips else None
            node.public_ips = node.public_ips[0] if node.public_ips else None
            node.zone = node.extra.get('zone', '')
        return nodes
    
    def start_instance(self, instance_id: str):
        node = self.driver.ex_get_node(instance_id)
        return self.driver.ex_start_node(node)
    
    def stop_instance(self, instance_id: str):
        node = self.driver.ex_get_node(instance_id)
        return self.driver.ex_stop_node(node)