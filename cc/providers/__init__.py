from .aws import AWSProvider
from .azure import AzureProvider
from .gcp import GCPProvider

def get_provider_manager(provider_name: str, credentials: dict):
    name = provider_name.lower()
    if name.startswith('aws'):
        return AWSProvider(credentials)
    elif name.startswith('azure'):
        return AzureProvider(credentials)
    elif name.startswith('gcp'):
        return GCPProvider(credentials)
    else:
        raise ValueError(f"Unsupported provider: {provider_name}")
