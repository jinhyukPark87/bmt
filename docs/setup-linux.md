# Linux 개발 환경 설정

## 1. 사전 요구 사항

- Python 3.8 이상 설치
- Bash 셸 사용
- Git으로 저장소가 로컬에 복제된 상태

## 2. Python 설치 방법

Ubuntu/Debian 기반 시스템에서는 아래 명령으로 Python을 설치할 수 있습니다.

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip
```

CentOS/RHEL 기반 시스템에서는 아래 명령을 사용합니다.

```bash
sudo yum install -y python39 python39-venv python39-pip
```

설치 후 버전 확인:

```bash
python3 --version
```

## 3. 저장소 위치

```bash
cd /path/to/bmt
```

## 3. 가상 환경 생성

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

## 4. 의존성 설치

기본적으로 Python 표준 라이브러리를 사용합니다. 필요 시 `poetry`를 사용해 패키지를 관리할 수 있습니다.

```bash
pip install poetry
poetry install
```

## 5. 설정 파일

루트 경로에 `bmt_config.json` 파일을 생성하거나 환경 변수 `BMT_CONFIG`를 설정합니다.

```json
{
  "metadata_db": "bmt_metadata.db",
  "s3": {
    "bucket": "my-bmt-evidence",
    "prefix": "bmt"
  },
  "evidence_dir": "evidence"
}
```

환경 변수 설정 예:

```bash
export BMT_CONFIG="/path/to/bmt/bmt_config.json"
```

## 6. 실행 방법

```bash
python -m bmt.cli.main run --engine redshift --suite 07 --dry-run
```

## 7. 결과 확인

실행 결과는 아래 경로에 생성됩니다.

- `evidence/YYYY-MM-DD/<run_id>/run_report.md`
- `evidence/YYYY-MM-DD/<run_id>/summary.md`
