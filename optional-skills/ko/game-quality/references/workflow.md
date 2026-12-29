# 맥락과 분석 기준

분석을 시작하기 전에 읽습니다. 무엇을 근거로 삼고 어느 상태를 분석할지 정합니다.

## 1. 맥락 출처

항목마다 문서가 있으면 문서를 쓰고, 없으면 코드·데이터에서 직접 확인합니다. 문서가 있는데 비어 있거나 양식 그대로면 "미기재"로 적고 코드에서 확인한 내용으로 대신합니다. 코드에서도 확인할 수 없으면 "미확인"으로 적습니다.

| 항목 | 문서가 있을 때 | 문서가 없을 때 |
|---|---|---|
| 게임 정체성(장르, 핵심 판타지, 필러, 코어 루프, 타깃 플레이어·플랫폼·입력 장치·세션 길이) | 기획서(GDD)·피치 문서, `AGENTS.md`의 Project Overview, `docs/00-PROJECT.md`의 Context 절 | `README.md`, 스토어 페이지 초안, 타이틀·튜토리얼·첫 스테이지의 코드와 데이터 |
| 엔진·렌더·오디오 구성 | 기술 설계 문서 | `ProjectSettings/`, `project.godot`, `*.uproject`와 `Config/*.ini`, `Cargo.toml` features, 렌더 파이프라인 설정, FMOD·Wwise 프로젝트, 오디오 버스·믹서 설정 |
| 튜닝 데이터 | 밸런스·레벨 디자인 문서 | 레벨·적·무기·드롭 테이블(CSV·JSON·YAML, ScriptableObject, `.tres`, DataTable 등), 코드에 박힌 매직 넘버 |
| 입력 처리 | 조작 사양 문서 | 입력 맵(Input Actions, `project.godot`의 `[input]`, Enhanced Input 등), 입력을 읽는 위치(렌더 프레임·고정 틱), 버퍼링·재매핑 유무 |
| 성능 목표와 측정 | 성능 예산 문서 | 타깃 FPS·해상도·플랫폼, 기존 프로파일 캡처, 벤치마크 씬 |
| 플레이어 증거 | 플레이테스트 기록, 텔레메트리, 리뷰·피드백 정리 | 사용자가 준 자료만. 없으면 "미확인" |
| 검사 명령 | `AGENTS.md`의 Commands | 설정 파일과 스크립트, CI 설정에 정의된 Lint·Typecheck·Test·Build 명령, 엔진의 헤드리스 테스트 명령 |
| 유지할 외부 계약 | `docs/00-PROJECT.md`의 Constraints 절, Current Architecture 절의 External Boundaries와 Contracts and Core Design, Target Architecture 절의 Compatibility Requirements(그 절에 `**Status:** Proposed`로 시작하는 줄이 있으면 제외) | 세이브 데이터 형식, 네트워크 프로토콜, 리플레이·락스텝 결정론, 모드·스크립트 API, 리더보드 규칙, 플랫폼 인증 요구사항 |
| 불변조건 | `docs/REVIEW.md`의 Project-specific Invariants 절 | 깨지면 세이브 손상·진행 불가·치트 가능·동기화 붕괴를 일으키는 핵심 규칙을 코드에서 확인 |
| 하지 않기로 한 것 | `docs/00-PROJECT.md`의 Non-goals 절 | 기획서·`README.md`에 명시된 비목표 |
| 이미 합의된 구조와 결정 | `docs/00-PROJECT.md`의 Target Architecture 절(`**Status:** Proposed`로 시작하는 줄이 있으면 제외), Transition Plan 절, Decisions 절에서 `Accepted`인 결정, 설계 문서 인덱스 절, Status가 `Accepted`인 장기 설계 문서 | 기획서, 기존 설계 문서·ADR, 코드 주석에서 확인되는 구조·디자인 결정 |
| 아직 합의되지 않은 것 | `docs/00-PROJECT.md`의 Open Questions 절, `**Status:** Proposed`로 시작하는 줄이 있는 Target Architecture 절, Decisions 절에서 `Proposed`인 결정, Status가 `Accepted`·`Rejected`·`Superseded`가 아닌 장기 설계 문서 | 없음 |
| 기각·보류된 방향 | `docs/00-PROJECT.md`의 Rejected or Deferred Ideas 절, Status가 `Rejected`·`Superseded`인 장기 설계 문서 | 문서·주석에서 확인되는 기각·보류 이력 |
| 앞으로 하려는 것 | `docs/02-TODO.md`의 In Progress·Next·Blocked·Backlog, 있으면 Status가 `Accepted`인 장기 설계 문서의 단계 가운데 실행 정본(TODO 항목이나 변경별 PLAN)이 완료·취소로 표시하지 않은 단계 | 로드맵·콘텐츠 계획 문서, 구조에 영향을 주는 `TODO`·`FIXME`·`HACK` 주석 |
| 진행 중인 변경 | `docs/changes/` 아래에서 완료·취소되지 않은 변경 폴더 | 없음 |
| 품질 게이트 | `docs/CI.md` | 프로젝트에 이미 설정된 린트·타입 검사·테스트·빌드 기준 |

- `{{...}}` placeholder가 남았거나 `N/A`인 명령은 실행하지 않고 "미설정"으로 기록합니다.
- `docs/02-TODO.md`의 Completed·Cancelled 항목, `docs/template/` 아래의 복사용 양식, 자리 표시용 `T-001`·`D-001` 같은 예시는 계획이나 결정으로 세지 않습니다.
- 장기 설계 문서는 PROJECT의 설계 문서 인덱스 절이 장기 설계로 연결한 문서, `docs/designs/` 아래의 문서, 옛 경로 `docs/10-EXTENSION.md`입니다. 인덱스에 있어도 합의 여부는 문서의 Status로 가립니다.
- 문서의 절은 헤딩 이름으로 찾습니다. 번호가 달라졌어도 이름이 같은 절을 씁니다.

## 2. 분석 기준

### 2.1 기준 정하기

1. 인자가 기준을 지정했으면 그것을 따릅니다. "현재 작업 트리 기준"이면 §2.3을, "기획 단계 기준"이면 §2.4를, 특정 branch·tag·commit이면 그 ref를 통합 대상 자리에 놓고 §2.2를 따릅니다.
2. 지정이 없고 게임 코드가 사실상 없으면 **기획 단계**를 기준으로 삼습니다(§2.4). 현재 디렉터리에 코드가 없어도 3번의 통합 대상에 있으면 3번을 따릅니다.
3. 지정이 없고 Git 저장소에 `docs/02-TODO.md`가 있으면 **통합 대상**을 기준으로 삼습니다. 통합 대상은 그 문서 Metadata의 `Integration target`이 가리키는 ref이고, 값이 비어 있거나 양식 그대로면 원격 기본 branch(`refs/remotes/<원격>/HEAD`)입니다. 어느 쪽으로도 ref를 정할 수 없으면 4번으로 갑니다.
4. 그 밖에는 Git 저장소인지와 관계없이 **현재 작업 트리**를 기준으로 삼습니다.

분석을 시작하기 전에 정한 기준(경로, ref, commit 또는 기획 자료 목록)과 제안서 경로를 한 줄로 알립니다.

### 2.2 통합 대상 기준

1. 통합 대상이 원격 ref이면 그 원격만 `git fetch <원격>`으로 받습니다. `SKILL.md` §2가 막는 외부 서비스 호출 가운데 이 fetch는 허용합니다. 실패하면 로컬에 있는 ref를 그대로 쓰고 fetch 실패를 제안서에 기록합니다.
2. `git worktree add --detach <경로> <ref>`로 분석용 worktree를 만듭니다. 저장소가 Git LFS를 쓰면 이 명령에 환경 변수 `GIT_LFS_SKIP_SMUDGE=1`을 주어 에셋을 내려받지 않게 합니다. branch는 만들지 않습니다. 경로는 현재 작업 트리 최상위 폴더의 부모 아래 `<저장소 폴더 이름>-game-quality-<YYYYMMDD-HHMM>`입니다.
3. 같은 경로가 이미 있으면 지우지 말고 멈춰서 보고합니다.
4. 이후의 읽기와 명령은 모두 그 worktree 안에서 합니다. 원래 작업 트리의 미커밋 변경은 분석 대상이 아닙니다.
5. 새 worktree에는 가상환경, `node_modules`, 엔진 캐시, 빌드 산출물, Git LFS로 받지 않은 에셋 같은 미추적·미취득 파일이 없을 수 있습니다. LFS 에셋은 내용 대신 pointer 파일로 남을 수 있습니다. 설치하거나 받지 말고 실행·확인하지 못한 이유를 기록합니다.

### 2.3 현재 작업 트리 기준

- 현재 디렉터리의 파일 상태를 그대로 분석합니다. Git 저장소이면 branch, `HEAD` commit, 미커밋 변경 유무를 기록하고, 미커밋 변경이 분석에 포함됐다고 제안서에 밝힙니다.
- Git 저장소가 아니면 대상 디렉터리 경로와 분석 시각을 기준으로 기록합니다.

### 2.4 기획 단계 기준

- 사용자가 준 기획서·설명·영상·스크린샷과 요청 문장을 근거로 삼고, 근거 목록을 제안서에 적습니다.
- 구현에 관한 내용은 모두 "미확인"입니다. 기준 상태 검사([분석 절차](analysis.md) §1)와 코드 근거 수집은 건너뛰고, 구조 제안([분석 절차](analysis.md) §5)은 "처음부터 이렇게 세우면 다듬기 쉬운" 최소 골격으로 대신합니다.
- 제안서는 현재 디렉터리에 씁니다([제안서 형식](proposal.md) §1).
