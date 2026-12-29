# DESIGN.md 형식

`DESIGN.md`는 시각 디자인 규칙을 사람과 AI가 함께 읽도록 적은 문서입니다. [Google 공개 규격](https://github.com/google-labs-code/design.md)을 따릅니다. 개념과 예시는 [Stitch의 DESIGN.md 안내](https://stitch.withgoogle.com/docs/design-md/overview)에서 볼 수 있습니다. 규격 버전은 `alpha`이고 아래 내용은 2026-12-29에 확인했습니다. 규격이 바뀌었을 수 있으므로, 웹을 볼 수 있고 결과가 달라질 만한 항목이면 원문을 다시 확인합니다.

## 1. 구조

- 토큰(YAML)은 정확한 값이고, 본문은 그 값을 언제 왜 쓰는지 설명합니다. 둘이 다르면 토큰이 기준입니다.
- 토큰은 파일 맨 앞의 front matter나 각 절의 `yaml` 코드 블록에 둡니다. 같은 최상위 키를 두 곳에 적으면 오류입니다.
- 본문 절은 `##` 제목을 쓰고 아래 순서를 지킵니다. 필요 없는 절은 뺄 수 있습니다. 제목은 도구가 알아보도록 영어 원문을 씁니다.

| 순서 | 절 | 적을 내용 |
|---|---|---|
| 1 | `Overview` | 제품의 성격, 사용자, 주려는 인상과 표현 방식, 접근성 목표. 규칙이 없을 때 판단할 기준 |
| 2 | `Colors` | 색마다 역할과 쓰지 않을 곳 |
| 3 | `Typography` | 글꼴, 대체 글꼴, 단계별 용도 |
| 4 | `Layout` | 격자, 간격 단계, 콘텐츠 폭, 화면 크기와 입력 방식별 변화 |
| 5 | `Elevation & Depth` | 그림자, 테두리, 색층 중 무엇으로 깊이를 나타내는지 |
| 6 | `Shapes` | 모서리와 모양 규칙 |
| 7 | `Motion & Micro-interaction` | 움직이는 것과 움직이지 않는 것, 길이, 움직임 줄이기 |
| 8 | `Voice & Content Strategy` | 말투, 용어, 버튼·빈 화면·오류 문구 |
| 9 | `Components` | 버튼, 입력, 카드 등의 모양과 상태. 아이콘 계열, 사진·일러스트의 사용 원칙 |
| 10 | `Do's and Don'ts` | 꼭 지킬 것과 피할 것 |

## 2. 토큰

```yaml
---
version: alpha
name: 예시 제품
colors:
  primary: "#1F4B3F"
  on-primary: "#FFFFFF"
  light:
    surface: "#FBFAF7"
    on-surface: "#1C1C1A"
  dark:
    surface: "#141513"
    on-surface: "#ECEBE6"
typography:
  body-md:
    fontFamily: Pretendard
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
rounded:
  md: 8px
spacing:
  sm: 8px
  md: 16px
motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: ease-out
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 12px
---
```

- 색은 CSS 색 문자열입니다. `colors`를 쓰면 `primary`를 둡니다. 길이는 `px`·`em`·`rem`, 시간은 `ms`입니다.
- 다른 토큰은 `{colors.primary}`처럼 중괄호로 가리킵니다.
- 상태별 모양은 `button-primary-hover`처럼 이름이 이어지는 별도 항목으로 적습니다.
- 컴포넌트 속성은 `backgroundColor`, `textColor`, `typography`, `rounded`, `padding`, `size`, `height`, `width`입니다. 그 밖의 속성은 검사 도구가 경고합니다.
- 일부러 정하지 않은 절은 `omitted`에 이름과 이유를 적습니다.
- 앱이나 게임 엔진처럼 단위가 다르면 토큰에는 규격의 단위를 쓰고, 본문에 기준 해상도와 환산 방법을 적습니다.

## 3. 코드에서 기록하기

1. 테마 설정, CSS 변수, 디자인 토큰 파일, 공용 컴포넌트, 게임 엔진의 테마 리소스를 찾습니다.
2. 색, 글꼴, 크기, 간격, 모서리, 모션 값을 쓰인 횟수와 함께 모읍니다. 화면마다 따로 적힌 값도 셉니다.
3. 여러 곳에서 같은 역할로 쓰는 값을 토큰으로 적습니다. 이미 있는 토큰 이름을 우선합니다.
4. 한두 번만 쓰인 값이나 비슷한 값은 규칙으로 만들지 않고, 어긋난 값으로 정리해 답변에 알립니다.
5. 코드에서 확인한 것만 적습니다. `Overview`의 성격이나 의도처럼 추론한 내용은 본문에 "추론"이라고 표시하고 확인을 요청합니다.

기록 작업에서는 값을 고치거나 새로 정하지 않습니다. 대비 부족 같은 문제를 찾으면 답변에 알리고 `DESIGN.md`에는 현재 값을 적습니다.

## 4. 확인

- 토큰 참조가 모두 있는 이름을 가리키는지, 절 순서가 맞는지, 같은 키나 제목이 두 번 나오지 않는지 봅니다.
- 글자색과 배경색 조합의 대비를 계산합니다. 보통 글자는 4.5:1 이상이어야 합니다.
- 공식 검사 도구는 `npx @google/design.md lint DESIGN.md`입니다. 새 패키지를 내려받으므로 이미 설치돼 있거나 사용자가 동의한 경우에만 실행합니다. 실행하지 않았으면 그렇게 보고합니다. Windows에서는 `npx -p @google/design.md designmd lint DESIGN.md`를 씁니다.
