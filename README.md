# bmt - DB BMT automation platform (Phase 1/2)

GitHub 원격 저장소: `git@github.com:jinhyukPark87/bmt.git`

이 저장소는 Phase 1 BMT 자동화 플랫폼 골격과 Phase 2 Markdown 보고서 중심 개선을 함께 포함합니다.

현재 구현은 Markdown 리포트를 기본 출력으로 유지하면서, 향후 Redshift / Aurora PostgreSQL / PostgreSQL / Oracle / MySQL 등의 DB 엔진 확장을 지원할 수 있는 공통 플랫폼 구조를 만드는 데 초점을 맞추고 있습니다.

## 설치 및 팀 설정

### 1. 요구 사항

- Python 3.8 이상
- Windows 환경에서 작업하는 경우 PowerShell 또는 cmd 사용
- AWS S3 업로드를 실제로 쓰려면 나중에 `boto3` 설치 및 AWS 자격 증명이 필요합니다. 현재 기본 `--dry-run` 모드에서는 AWS 계정 없이도 실행 가능합니다.

### 2. 로컬 개발 환경 준비

```powershell
cd C:\dataTeam\bmt
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
```

### 3. 의존성 설치

이 프로젝트는 현재 Python 표준 라이브러리 기반으로 구성되어 있어 별도 패키지가 없습니다. 하지만 `poetry`를 사용하는 경우 아래 명령으로 의존성 관리를 할 수 있습니다.

```powershell
pip install poetry
poetry install
```

### 4. 설정 파일

기본 설정은 `bmt_config.json` 또는 환경 변수 `BMT_CONFIG`로 지정한 파일에서 읽습니다.

기본 설정 파일 예:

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

- `metadata_db`: SQLite 메타데이터 저장 파일
- `s3.bucket`: 증적 업로드 S3 버킷 (현재 Phase 1/2에서는 업로드 스텁)
- `s3.prefix`: S3 경로 접두사
- `evidence_dir`: 로컬 증적 저장 폴더

환경 변수로 설정하려면 PowerShell에서:

```powershell
$env:BMT_CONFIG = "C:\dataTeam\bmt\bmt_config.json"
```

Windows 영구 설정은:

```powershell
setx BMT_CONFIG "C:\dataTeam\bmt\bmt_config.json"
```

### 5. 실행 방법

```powershell
python -m bmt.cli.main run --engine redshift --suite 07 --dry-run
```

- `--engine`: 현재는 `redshift` 기본 테스트 값
- `--suite`: 시나리오 묶음 ID, 예: `07`
- `--dry-run`: 실제 DB 접속 없이 전체 흐름과 리포트만 생성

### 6. 실행 결과 위치

실행하면 아래 경로에 증적 파일과 Markdown 리포트가 생성됩니다.

- `evidence\YYYY-MM-DD\<run_id>\run_report.md`
- `evidence\YYYY-MM-DD\<run_id>\summary.md`

생성되는 주요 파일:

- `original.sql`
- `base.sql`
- `tuned.sql`
- `explain.txt`
- `metrics.json`
- `ddl_snapshot.sql`
- `run_report.md`
- `summary.md`

## 팀원들이 꼭 확인해야 할 설정

- `engine` 값: 현재 테스트는 `redshift`로 고정되어 있으나, 다른 DB 엔진 확장을 염두에 두고 설계됨.
- `suite` 값: BMT 시나리오 묶음 번호. 예: `07`
- `metadata_db`: 실행 시 생성/갱신되는 SQLite 메타데이터 파일 경로.
- `evidence_dir`: 로컬 증적과 리포트를 저장할 폴더.
- `BMT_CONFIG` 환경 변수: 커스텀 설정 파일 사용 시 반드시 지정.

## AWS / 추가 설치

현재 이 저장소의 Phase 1/2 상태에서는 `--dry-run` 모드로 AWS 없이 동작합니다.

실제 S3 업로드를 사용하려면 나중에 다음을 설치하고 AWS 자격 증명을 구성해야 합니다.

```powershell
python -m pip install boto3
aws configure
```

> 현재 코드는 S3 evidence uploader를 스텁으로 구현하고 있으므로, 실제 업로드 기능은 추후 확장이 필요합니다.

## 빠른 시작 요약

1. `cd C:\dataTeam\bmt`
2. `python -m venv .venv`
3. `.\.venv\Scripts\Activate.ps1`
4. `python -m pip install --upgrade pip`
5. `python -m bmt.cli.main run --engine redshift --suite 07 --dry-run`

---

위 내용을 참고하면 팀원들이 로컬 실행 환경을 맞추고, 설정 파일과 실행 커맨드를 이해하는 데 도움이 됩니다.
