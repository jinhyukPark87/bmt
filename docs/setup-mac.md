# Mac 개발 환경 설정

## 1. 사전 요구 사항

- Python 3.8 이상 설치
- Terminal 사용
- Git으로 저장소가 로컬에 복제된 상태

## 2. Python 설치 방법

Homebrew가 설치된 경우 아래 명령으로 Python을 설치할 수 있습니다.

```bash
brew install python@3.11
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

현재 프로젝트는 Python 표준 라이브러리 기반입니다. 필요한 경우 `poetry`를 사용할 수 있습니다.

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
