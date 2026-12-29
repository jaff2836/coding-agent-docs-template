# 설계 사례

문제와 닮은 사례를 찾아 원리를 빌리는 표입니다. 좋은 게임의 순위가 아닙니다.

- 진단한 문제에서 출발해 해당하는 행만 봅니다. 사례에서 출발해 기능을 더하지 않습니다.
- "확인한 내용"은 2026-12-29에 링크한 글에서 확인한 것입니다. `primary`는 개발자가 직접 쓰거나 답한 것이고, `secondary`는 다른 사람의 분석이거나 개발자의 말을 옮긴 기사입니다. 개발 의도는 `primary`에서만 인용합니다. 일부 행은 영상·발표 소개나 초록만 확인했고 그 행에 적었습니다. 그런 행은 원문을 열어 보기 전에는 확인한 범위까지만 인용합니다. 그 소개나 초록을 개발자나 저자가 직접 썼는지 확인하지 못했으면 `primary` 행이어도 개발 의도의 근거로 쓰지 않습니다.
- "조심할 것"은 이 스킬의 해석입니다. 제안서에 옮길 때 개발자의 말처럼 쓰지 않습니다.
- 표에 없는 게임은 [분석 절차](analysis.md)의 레퍼런스 조사로 출처를 찾은 뒤 씁니다.

## 1. 피드백과 조작

| 원리 | 사례와 출처 | 확인한 내용 | 조심할 것 | 상태 |
|---|---|---|---|---|
| 큰 결과에만 큰 연출 | Balatro, [개발 회고](https://localthunk.com/blog/balatro-timeline-3aarh) | 아주 좋은 패를 내면 점수에 불꽃이 붙음. 친구의 제안이었고 처음에는 싫어했으나 게임에 꼭 맞았다고 적음 | 평범한 결과에도 붙이면 구별이 사라짐 | `primary` |
| 모든 조작에 답하기 | Hearthstone, [개발자 추천 UI 6선](https://www.gamedeveloper.com/audio/6-examples-of-ui-design-that-every-game-developer-should-study) | 전투뿐 아니라 메뉴의 클릭과 카드 이동에도 시각·청각 반응이 있음 | 반복 조작에서는 짧아야 함 | `secondary` |

손맛과 입력 보정 사례는 [레퍼런스 출발점](sources.md) §2에 있습니다.

## 2. 정보와 화면

| 원리 | 사례와 출처 | 확인한 내용 | 조심할 것 | 상태 |
|---|---|---|---|---|
| 판단 순서대로 보이기 | Team Fortress 2, [Valve 발표](https://cdn.fastly.steamstatic.com/apps/valve/2008/MIGS08_ConnectingVisualsToGameplay.pdf) | 팀은 색, 직업은 실루엣, 든 무기는 가슴 높이의 가장 강한 대비로 구별 | 스킨과 배경이 늘어도 유지되는지 | `primary` |
| 다 보여 주고 고르게 하기 | Into the Breach, [개발자 인터뷰](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-subset-games-i-into-the-breach-i-) | 모든 죽음이 자기 탓으로 느껴지도록 적의 공격을 예고함. 도시 보호라는 다른 목표로 선택을 만듦 | 숨은 정보가 재미인 게임에는 맞지 않음 | `primary` |
| 의도 표시도 시험하기 | Slay the Spire, [War Stories](https://arstechnica.com/video/watch/war-stories-slay-the-spire-war-stories/) | 적의 다음 행동을 보이는 방식을 플레이테스트로 갈아엎음. 영상 소개만 확인함 | 정보를 주는 것과 읽히는 것은 다름 | `primary` |
| 시선 이동 줄이기 | Overwatch, [개발자 추천 UI 6선](https://www.gamedeveloper.com/audio/6-examples-of-ui-design-that-every-game-developer-should-study) | Zarya의 에너지 표시가 조준점 둘레에 있음 | 조준점 주변에 많이 넣으면 시야를 가림 | `secondary` |
| 화면을 세계 안에 두기 | Dead Space, [GDC 2013 발표](https://www.gamedeveloper.com/design/video-designing-i-dead-space-i-s-immersive-user-interface) | 체력, 인벤토리, 무기 선택, 길 안내를 게임 안의 장치로 표시. 발표 소개만 확인함 | 읽기 어려워지면 일반 HUD가 나음 | `primary` |
| 그 자리에서 조작하기 | Factorio, [Friday Facts #238](https://www.factorio.com/blog/post/fff-238) | 장식보다 기능과 가독성을 앞세우고, 요소를 설명할 때 다른 창이 아니라 그 요소 자체를 씀. 같은 글에서 버튼이 버튼처럼 보이지 않는다는 내부 반론도 공개 | 깔끔함이 조작 가능 여부를 숨기지 않는지 | `primary` |
| 깊은 메뉴 펼치기 | Clash Royale, [개발자 추천 UI 6선](https://www.gamedeveloper.com/audio/6-examples-of-ui-design-that-every-game-developer-should-study) | 메뉴를 여러 단계로 숨기지 않고 탭을 밀어 넘기게 함 | 첫 화면이 복잡해질 수 있음 | `secondary` |

## 3. 학습과 공간

| 원리 | 사례와 출처 | 확인한 내용 | 조심할 것 | 상태 |
|---|---|---|---|---|
| 읽기보다 해 보기 | Plants vs. Zombies, [발표 정리 기사](https://www.gamedeveloper.com/design/gdc-2012-10-tutorial-tips-from-i-plants-vs-zombies-i-creator-george-fan) | 규칙을 게임 전체에 나눠 소개하고, 돈은 열 레벨을 깬 뒤에 나옴. 헤매는 사람에게만 도움말을 보임 | 숙련자가 지루하지 않은지 | `secondary` |
| 막히면 개념을 쪼개기 | Portal, [개발진의 글](https://www.gamedeveloper.com/design/thinking-with-portals-creating-valve-s-new-ip) | 여럿이 막힌 퍼즐 앞에 더 쉬운 구간 두 개를 넣자 개념을 훨씬 빨리 익힘. 매주 처음 하는 사람을 불러 지켜봄 | 한 사람이 막힌 것만으로 바꾸지 않음 | `primary` |
| 공간을 여러 길로 잇기 | Hollow Knight, [개발자 인터뷰](https://www.pcgamer.com/how-to-design-a-great-metroidvania-map/) | 정해 둔 능력 순서를 점차 느슨하게 하고 지역 사이의 연결을 되도록 많이 만듦 | 연결이 많을수록 길 안내가 중요해짐 | `primary` |
| 아는 것이 열쇠가 되기 | Outer Wilds, [GMTK 100선](https://gmtk.substack.com/p/the-100-games-that-taught-me-game) | 전투나 능력이 아니라 세계에 대한 이해가 진행을 막고 엶 | 답을 알면 다시 할 이유가 줄어듦 | `secondary` |

## 4. 실패, 시스템, 이야기

| 원리 | 사례와 출처 | 확인한 내용 | 조심할 것 | 상태 |
|---|---|---|---|---|
| 죽어도 이야기가 이어지기 | Hades, [인터뷰 요약 기사](https://www.gamedeveloper.com/design/how-supergiant-weaves-narrative-rewards-into-i-hades-i-cycle-of-perpetual-death) | 죽고 다시 시작하는 고통을 더는 것이 초기 목표였고, 상황에 맞는 대화를 골라 보여 줌 | 대사가 많이 필요함 | `secondary` |
| 잃은 것보다 얻은 것 보이기 | Everspace, [Deep Dive](https://www.gamedeveloper.com/design/game-design-deep-dive-managing-randomization-frustration-in-i-everspace-i-) | 죽는 순간 그 판에서 얻은 것을 보여 주고 바로 강화하게 함. 완주에 1시간을 목표로 했으나 평균은 30분 더 걸림 | 영구 강화가 실력을 대신하지 않는지 | `primary` |
| 조합으로 깊이 만들기 | Slay the Spire, [GMTK 100선](https://gmtk.substack.com/p/the-100-games-that-taught-me-game) | 카드끼리 힘을 키움. 무작위라 강한 조합을 늘 얻을 수는 없음 | 무작위가 없으면 정답 조합이 굳어짐 | `secondary` |
| 루프를 하나로 줄이기 | Vampire Survivors, [GMTK 100선](https://gmtk.substack.com/p/the-100-games-that-taught-me-game) | 공격은 자동이고 이동과 성장 선택만 남김 | 붙잡아 두는 힘이 좋은 경험인지 따로 판단 | `secondary` |
| 시스템이 이야기를 만들기 | Rimworld, [GMTK 100선](https://gmtk.substack.com/p/the-100-games-that-taught-me-game) | 여러 시스템이 부딪쳐 예상하지 못한 사건을 만듦 | 원인을 알 수 없으면 억울함으로 바뀜 | `secondary` |
| 조작으로 감정 전하기 | Florence, [GMTK 100선](https://gmtk.substack.com/p/the-100-games-that-taught-me-game) | 말풍선을 퍼즐 조각으로 맞추게 해 두 사람의 대화가 얼마나 통하는지 표현 | 은유가 반복되면 숙제가 됨 | `secondary` |

## 5. 접근성

| 원리 | 사례와 출처 | 확인한 내용 | 조심할 것 | 상태 |
|---|---|---|---|---|
| 설정을 묶어서 찾기 쉽게 | The Last of Us Part II, [공식 안내](https://www.naughtydog.com/blog/THE_LAST_OF_US_PART_II_ACCESSIBILITY_FEATURES_DETAILED) | 60개가 넘는 설정을 시각, 청각, 운동 프리셋 세 개로 묶고 하나씩 바꿀 수도 있음. 배경을 죽이고 인물과 물건을 도드라지게 하는 고대비 표시가 있음 | 작은 팀은 재매핑, 자막, 흔들림 끄기부터 | `primary` |
