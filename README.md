# 🌥️ Cloud Control (cc)

**AWS · Azure · GCP** 멀티 클라우드 인스턴스 관리 도구

> **현재 상태**: AWS 기능만 완전히 검증된 **MVP(Minimum Viable Product)** 버전입니다.  
> 회사에서 실제로 운영 중인 멀티 클라우드 관리 시스템의 **미니 버전**으로 제작하였습니다.

---

## ✨ 현재 구현된 기능 (AWS 중심)

- ✅ **AWS EC2** 인스턴스 목록 조회
- ✅ 인스턴스 Start / Stop / **Terminate(완전 종료)**
- 🔄 Azure, GCP는 기본 구조만 구현 (향후 확장 예정)

---

## 🚀 빠른 시작

### 1. 프로젝트 다운로드 및 설치

```powershell
git clone https://github.com/wotjr511/Cloud-Control.git
cd Cloud-Control

# 가상환경 생성 및 활성화
python -m venv venv
venv\Scripts\activate

# 패키지 설치
pip install -e .


# 설정 저장
python main.py -sc --cloud aws

# 설정 확인
python main.py -rc

# 모든 인스턴스 조회
python main.py -ri

# AWS만 조회
python main.py -ri --cloud aws

# 인스턴스 시작 / 중지 / 종료
python main.py -st INSTANCE_ID --provider aws
python main.py -sp INSTANCE_ID --provider aws
python main.py -t INSTANCE_ID --provider aws
```
