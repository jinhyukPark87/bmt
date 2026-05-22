# bmt - DB BMT automation platform (Phase 1/2)

GitHub 원격 저장소: `git@github.com:jinhyukPark87/bmt.git`

이 저장소는 Phase 1 BMT 자동화 플랫폼 골격과 Phase 2 Markdown 보고서 중심 개선을 함께 포함합니다.

현재 구현은 Markdown 리포트를 기본 출력으로 유지하면서, 향후 Redshift / Aurora PostgreSQL / PostgreSQL / Oracle / MySQL 등의 DB 엔진 확장을 지원할 수 있는 공통 플랫폼 구조를 만드는 데 초점을 맞추고 있습니다.

## 설치 및 팀 설정

이 저장소는 Windows / Linux / Mac별로 설치 및 실행 방법을 분리하여 안내합니다.

- Windows: [docs/setup-windows.md](docs/setup-windows.md)
- Linux: [docs/setup-linux.md](docs/setup-linux.md)
- Mac: [docs/setup-mac.md](docs/setup-mac.md)

### 1. 공통 요구 사항

- Python 3.8 이상
- Git으로 저장소를 로컬에 복제한 상태
- AWS S3 업로드를 실제로 사용하려면 `boto3`와 AWS 자격 증명이 필요합니다.
- 현재 기본 `--dry-run` 모드에서는 AWS 계정 없이도 실행 가능합니다.

### 2. 공통 설정

- 설정 파일: `bmt_config.json`
- 환경 변수: `BMT_CONFIG`
- 공통 구성 항목:
  - `metadata_db`: SQLite 메타데이터 저장 파일
  - `s3.bucket`: 증적 업로드 S3 버킷 (현재 Phase 1/2에서는 업로드 스텁)
  - `s3.prefix`: S3 경로 접두사
  - `evidence_dir`: 로컬 증적 저장 폴더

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

환경 변수 설정 예:

- Windows PowerShell:

```powershell
$env:BMT_CONFIG = "C:\path\to\bmt\bmt_config.json"
```

- Linux / Mac Bash:

```bash
export BMT_CONFIG="/path/to/bmt/bmt_config.json"
```

### 3. 의존성 설치

이 프로젝트는 현재 Python 표준 라이브러리 기반으로 구성되어 있어 별도 패키지가 없습니다. 하지만 `poetry`를 사용하는 경우 아래 명령으로 의존성 관리를 할 수 있습니다.

```powershell
pip install poetry
poetry install
```

### 4. 실행 방법

아래 명령은 모든 플랫폼에서 동일하게 실행할 수 있는 공통 명령입니다.

```bash
python -m bmt.cli.main run --engine redshift --suite 07 --dry-run
```

- `--engine`: 현재는 `redshift`를 기본 테스트 값으로 사용
- `--suite`: 시나리오 묶음 ID, 예: `07`
- `--dry-run`: 실제 DB 접속 없이 전체 흐름과 리포트만 생성

### 5. 실행 결과 위치

실행하면 아래 경로에 증적 파일과 Markdown 리포트가 생성됩니다.

- `evidence/YYYY-MM-DD/<run_id>/run_report.md`
- `evidence/YYYY-MM-DD/<run_id>/summary.md`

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

```bash
python -m pip install boto3
aws configure
```

> 현재 코드는 S3 evidence uploader를 스텁으로 구현하고 있으므로, 실제 업로드 기능은 추후 확장이 필요합니다.

## 빠른 시작 요약

1. OS별 설치 가이드를 확인하세요.
   - Windows: [docs/setup-windows.md](docs/setup-windows.md)
   - Linux: [docs/setup-linux.md](docs/setup-linux.md)
   - Mac: [docs/setup-mac.md](docs/setup-mac.md)
2. 가상 환경을 생성하고 활성화하세요.
3. `python -m bmt.cli.main run --engine redshift --suite 07 --dry-run`를 실행하세요.

---

위 내용을 참고하면 팀원들이 공통 설정과 OS별 설치 절차를 분리해서 이해할 수 있습니다.
