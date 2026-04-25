"""Base class for all cloud providers"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any


class CloudProvider(ABC):
    
    def __init__(self, credentials: dict):
        self.credentials = credentials
        self.driver = self._create_driver()
    
    @abstractmethod
    def _create_driver(self):
        pass
    
    @abstractmethod
    def list_nodes(self) -> List[Dict[str, Any]]:
        pass
    
    @abstractmethod
    def start_instance(self, instance_id: str):
        pass
    
    @abstractmethod
    def stop_instance(self, instance_id: str):
        pass

    @abstractmethod
    def terminate_instance(self, instance_id: str):
        pass