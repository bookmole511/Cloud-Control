"""Custom exceptions for Cloud Control"""

class CCError(Exception):
    """Cloud Control 기본 예외"""
    pass


class ConfigError(CCError):
    """설정 관련 오류"""
    def __init__(self, message: str):
        self.message = message
        super().__init__(f"설정 오류: {message}")


class ProviderError(CCError):
    """프로바이더 관련 오류"""
    def __init__(self, provider: str, message: str):
        self.provider = provider
        super().__init__(f"[{provider}] {message}")


class AuthenticationError(ProviderError):
    """인증 실패"""
    def __init__(self, provider: str):
        super().__init__(provider, "인증 정보가 올바르지 않습니다. config.ini를 확인해주세요.")