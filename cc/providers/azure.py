# Azure Provider 구현
from libcloud.compute.types import Provider
from libcloud.compute.providers import get_driver
from .base import CloudProvider


class AzureProvider(CloudProvider):
    """Azure Provider"""
    
    def _create_driver(self):
        driver = get_driver(Provider.AZURE_ARM)
        return driver(
            tenant_id=self.credentials['az_tenant_id'],
            subscription_id=self.credentials['az_sub_id'],
            key=self.credentials['az_app_id'],
            secret=self.credentials['az_app_sec']
        )
    
    def list_nodes(self):
        nodes = self.driver.list_nodes()
        for node in nodes:
            node.cloud = "azure"
            node.cloud_disp = "Azure"
            node.private_ips = node.private_ips[0] if node.private_ips else None
            node.public_ips = node.public_ips[0] if node.public_ips else None
            node.zone = node.extra.get('location', '')
        return nodes
    
    def start_instance(self, instance_id: str):
        node = [n for n in self.driver.list_nodes() if n.id == instance_id or n.name == instance_id]
        if node:
            return self.driver.ex_start_node(node[0])
        raise ValueError(f"Instance {instance_id} not found")
    
    def stop_instance(self, instance_id: str):
        node = [n for n in self.driver.list_nodes() if n.id == instance_id or n.name == instance_id]
        if node:
            return self.driver.ex_stop_node(node[0])
        raise ValueError(f"Instance {instance_id} not found")