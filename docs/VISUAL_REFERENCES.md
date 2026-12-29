# 그래픽 디자인 레퍼런스

> UI, 모션, 테마·색을 정할 때 참고하는 외부 사이트 모음입니다. 템플릿 artifact와 스킬에는 포함하지 않습니다.

## Metadata

- **Status:** Active
- **Owner:** Chae Sangwon
- **Last reviewed:** 2026-12-28
- **Review cadence:** `visual-design` 스킬을 고칠 때

## 1. 쓰는 방법

- 갤러리로 방향을 잡고, 실제 서비스 화면으로 흐름을 확인한 뒤, `DESIGN.md`로 규칙을 정리하고 컴포넌트와 세부를 채웁니다.
- 레퍼런스마다 가져올 원리와 버릴 것을 적습니다. 특정 브랜드의 화면, 로고, 문구를 그대로 복제하지 않습니다.
- 코드나 에셋을 가져올 때는 해당 사이트의 라이선스와 요금을 그때 확인합니다.

## 2. 방향 잡기

| 종류 | 사이트 | 용도 |
|---|---|---|
| 웹사이트 갤러리 | [Awwwards](https://www.awwwards.com/) | 웹사이트 시상. 화려한 인터랙션과 모션 |
| 웹사이트 갤러리 | [Land-book](https://land-book.com/) | 랜딩 페이지 중심, 페이지 종류별 필터 |
| 웹사이트 갤러리 | [Recent](https://recent.design/) | 웹, 브랜딩, 모션 등 디자인 전반(구 Godly) |
| 웹사이트 갤러리 | [Best Website Gallery](https://bestwebsite.gallery/) | 2008년부터 한 사람이 고른 모음 |
| 웹사이트 갤러리 | [웹쟁이](https://webjangi.com/artwork) | 국내 웹 작품, 한글 타이포 |
| 화면 조각 시안 | [Dribbble](https://dribbble.com/) | 카드, 대시보드 등. 컨셉 작업이 많음 |
| 실제 서비스 화면 | [Mobbin](https://mobbin.com/) | 앱·웹 화면과 사용 흐름 |
| 실제 서비스 화면 | [유아이볼](https://uibowl.io/) | 국내 앱, 웹, 게임 화면 |
| 세부와 모션 | [Design Spells](https://designspells.com/) | 마이크로 인터랙션 사례 |

## 3. AI에 넘기기

| 종류 | 사이트 | 용도 |
|---|---|---|
| 형식 | [Google DESIGN.md 규격](https://github.com/google-labs-code/design.md) | 시각 디자인 문서의 형식과 검사 도구(Apache-2.0, `alpha`) |
| `DESIGN.md` 모음 | [Refero Styles](https://styles.refero.design/) | 웹사이트 스타일 2,000개 이상 |
| `DESIGN.md` 모음 | [getdesign.md](https://getdesign.md/) | 카탈로그, 템플릿, 유료 편집 도구 |
| `DESIGN.md` 모음 | [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) | GitHub 모음(MIT) |
| `DESIGN.md` 모음 | [designmd.supply](https://www.designmd.supply/) | 유명 기업 목록, 도메인으로 생성 |
| `DESIGN.md` 추출 | [Dembrandt](https://www.dembrandt.com/) | CLI, 디자인 토큰 변화 추적 |
| `DESIGN.md` 추출 | [DesignMD](https://designmd.me/) | 웹에서 추출하고 편집 |
| `DESIGN.md` 추출 | [Hyperbrowser DESIGNMD](https://design-md.hyperbrowser.ai/) | URL에서 추출 |
| 디자인 스킬 | [Impeccable](https://impeccable.style/) | 화면 목적별 기준과 AI 티 점검(Apache-2.0) |
| 디자인 스킬 | [TypeUI](https://www.typeui.sh/) | 코딩 도구용 스킬, 프롬프트, MCP |
| 디자인 도구 | [OpenDesign](https://open-design.ai/ko/) | 오픈소스 디자인 작업 환경(Apache-2.0) |
| 디자인 도구 | [Aura](https://www.aura.build/) | 랜딩 페이지 생성, HTML·Figma 내보내기 |

## 4. 구현 재료

| 종류 | 사이트 | 용도 |
|---|---|---|
| 컴포넌트 | [shadcn/ui](https://ui.shadcn.com/) | 기본 뼈대 |
| 컴포넌트 | [21st.dev](https://21st.dev/) | React 컴포넌트, 템플릿, 테마 |
| 컴포넌트 | [Aceternity UI](https://ui.aceternity.com/) | 랜딩 페이지용 화려한 섹션 |
| 컴포넌트 | [Magic UI](https://magicui.design/) | 애니메이션 컴포넌트 |
| 아이콘 | [Lucide](https://lucide.dev/) | 오픈소스 UI 아이콘 |
| 아이콘 | [Reicon](https://reicon.dev/) | UI 아이콘 2,700개 이상. §6 확인 |
| 로고 | [theSVG](https://thesvg.org/) | 브랜드 로고 SVG |

## 5. 종합 안내

- [leevigong 블로그 글](https://leevigong.tistory.com/52): 위 사이트 다수의 용도, 작업 순서, 프롬프트 예시

## 6. 확인 한계와 제외

- Dribbble은 자동 접근이 막혀 §5 글의 설명을 따랐습니다. Aura와 Hyperbrowser DESIGNMD는 페이지 제목과 소개문만 확인했습니다.
- Reicon은 §5 글에 2026-11-04 기준 종료 가능 공지가 있었다고 적혀 있습니다. 2026-12-28에는 그 공지를 찾지 못했습니다.
- [Variant](https://variant.com/)는 2027-01-01에 종료한다고 공지해 제외했습니다.
- `variantai.app`은 Shopify 상품 이미지 앱이고 `newform.com`은 광고 소재 서비스라서 제외했습니다.
