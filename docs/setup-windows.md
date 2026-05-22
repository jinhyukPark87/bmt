# Windows 개발 환경 설정

## 1. 사전 요구 사항

- Python 3.8 이상 설치
- PowerShell 실행 가능
- Git으로 저장소가 로컬에 복제된 상태

## 2. Python 설치 방법

Windows에서는 공식 Python 설치 프로그램을 사용하거나 `winget`으로 설치할 수 있습니다.

```powershell
winget install Python.Python.3
```

설치 후 버전 확인:

```powershell
python --version
```

## 3. 저장소 위치

```powershell
cd C:\dataTeam\bmt
```

> `C:\dataTeam\bmt`는 예시입니다. 실제로는 로컬 경로를 사용하세요.

## 3. 가상 환경 생성

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

## 4. 의존성 설치

현재 프로젝트는 기본적으로 Python 표준 라이브러리 기반입니다. 추가 패키지를 관리하려면 `poetry`를 사용할 수 있습니다.

```powershell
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

```powershell
$env:BMT_CONFIG = "C:\dataTeam\bmt\bmt_config.json"
```

영구 설정 예:

```powershell
setx BMT_CONFIG "C:\dataTeam\bmt\bmt_config.json"
```

## 6. 실행 방법

```powershell
python -m bmt.cli.main run --engine redshift --suite 07 --dry-run
```

- `--engine`: 현재는 `redshift`를 기본 테스트 값으로 사용
- `--suite`: 시나리오 묶음 ID, 예: `07`
- `--dry-run`: 실제 DB 접속 없이 전체 흐름과 리포트 생성

## 7. 결과 확인

실행 결과는 아래 경로에 생성됩니다.

- `evidence\YYYY-MM-DD\<run_id>\run_report.md`
- `evidence\YYYY-MM-DD\<run_id>\summary.md`
