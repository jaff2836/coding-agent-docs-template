# 레퍼런스 출발점

출발점일 뿐입니다. 이 게임에 더 맞는 레퍼런스를 새로 찾는 쪽을 우선합니다. 표의 내용은 2026-12-29에 확인했습니다. 게임별 사례는 [설계 사례](cases.md)에 따로 있습니다. 제안서에 인용하기 전에 링크를 열어 다시 확인하고 레퍼런스 상태를 붙입니다. 표에 없는 수치를 기억으로 채우지 않습니다.

## 1. 찾아볼 곳

| 알고 싶은 것 | 볼 곳 | 쓸 때 알아 둘 것 |
|---|---|---|
| 게임 화면 | [Game UI Database](https://www.gameuidatabase.com/), [Interface In Game](https://interfaceingame.com/) | 앞은 화면 종류와 색으로, 뒤는 장르로 찾음. 모습만 있고 의도는 없음 |
| 개발자 발표 | [GDC Vault](https://gdcvault.com/free), [Valve Publications](https://www.valvesoftware.com/en/publications) | GDC Vault는 일부가 유료 |
| 한국어 발표 | [NDC Replay](https://ndcreplay.nexon.com/) | 2013~2022년 발표. 타격감, 레벨 디자인, 튜토리얼, 최적화 등을 제목으로 찾을 수 있음 |
| 인디 개발자 인터뷰 | [Road to the IGF](https://www.gamedeveloper.com/program/road-to-the-igf) | 후보작마다 설계 의도를 물음 |
| 배울 게임 고르기 | [GMTK 100선](https://gmtk.substack.com/p/the-100-games-that-taught-me-game), [Riot의 게임 디자인 자료](https://www.riotgames.com/en/artedu/game-design) | 후보를 고르는 데만 쓰고, 의도는 개발자 자료에서 다시 확인 |
| 설계 패턴 | [Gameplay Design Patterns](https://gdp.cse.chalmers.se/index.php?title=Main_Page), [2D 레벨 디자인 패턴](https://www.gamedeveloper.com/design/level-design-patterns-in-2d-games) | 뒤는 게임 30여 개에서 안내, 안전지대, 예고, 겹치기, 갈림길, 흐름 끊기의 여섯 패턴을 뽑음 |
| 3D 레벨 | [The Level Design Book](https://book.leveldesignbook.com/) | 아직 비어 있는 장이 있음 |
| 애니메이션 | [Game Anim](https://www.gameanim.com/) | 『Game Anim』 저자 Jonathan Cooper의 사이트 |
| 플레이테스트 방법 | [Games User Research](https://gamesuserresearch.com/resources/) | 관찰과 질문 방법, 안내서 모음 |

## 2. 손맛과 피드백

| 레퍼런스 | 만든 사람·연도 | 볼 것 | 상태 |
|---|---|---|---|
| [Juice It or Lose It](https://gdcvault.com/play/1016487/Juice-It-or-Lose) | Martin Jonasson, Petri Purho, 2012 | 단순한 벽돌 깨기에 피드백을 하나씩 더해 같은 규칙이 얼마나 다르게 느껴지는지 보여 줌 | `primary` |
| [The art of screenshake](https://www.youtube.com/watch?v=AJdEqssNZ-U) | Jan Willem Nijman(Vlambeer), 2013 | 밋밋한 슈터에 반동, 흔들림, 효과를 단계적으로 쌓음 | `primary` |
| [Nuclear Throne의 총 한 발](https://www.rockpapershotgun.com/interview-jan-willem-nijman-on-nuclear-thrones-feel) | Jan Willem Nijman, Rock Paper Shotgun, 2013 | 30fps, 320×240 기준. 탄속 프레임당 16px, 좌우 0~4도 오차, 카메라 반동 6px, 명중 시 약 10~20ms 정지. 소리를 가장 중요한 요소로 꼽음 | `primary` |
| [Game Feel](https://www.taylorfrancis.com/books/mono/10.1201/9781482267334/game-feel-steve-swink) | Steve Swink, CRC Press, 2008 | 조작감을 다루는 책. 이 목록을 만들 때 서지 정보만 확인함 | `primary` |
| [Celeste & Forgiveness](https://www.maddymakesgames.com/articles/celeste_and_forgiveness/index.html) | Maddy Thorson | 코요테 타임, 점프 버퍼, 점프 정점의 중력 절반, 모서리 보정 등 열 가지. 프레임 수치는 적혀 있지 않음 | `primary` |
| [Eight Hit Stop Techniques](https://www.youtube.com/watch?v=tycbMSjDDLg) | Masahiro Sakurai, 2022 | 히트스톱을 쓰는 방법을 Super Smash Bros. Ultimate 사례로 설명 | `primary` |
| [Secrets of Game Feel and Juice](https://www.youtube.com/watch?v=216_5nu4aVQ) | Game Maker's Toolkit, 2015 | 손맛을 분석한 영상 | `secondary` |
| [50 Camera Mistakes](https://gdcvault.com/play/1020460/50-Camera) | John Nesky, GDC 2014 | 흔한 카메라 실수 목록. YouTube 제목은 50 Game Camera Mistakes | `primary` |
| [Scroll Back](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers) | Itay Keren, 2015 | 2D 횡스크롤 카메라의 창, 고정, 부드럽게 따라가기를 게임별 예로 비교 | `primary` |
| [Designing Game Feel: A Survey](https://arxiv.org/abs/2011.09201) | Martin Pichlmair, Mads Johansen, 2020 | 자료 200여 개를 살펴 손맛 작업을 물리감 조율(tuning), 강조(juicing), 의도 지원(streamlining)으로 나눔. 초록만 확인함 | `secondary` |
| [Programming Responsiveness](https://www.gamedeveloper.com/programming/programming-responsiveness), [측정편](https://www.gamedeveloper.com/design/measuring-responsiveness-in-video-games) | Mick West, 2008 | 입력이 화면에 나오기까지 최선의 경우에도 최대 3프레임(30fps 100ms, 60fps 50ms). 그 글의 처리 구조에서 나온 값이며 허용 기준이 아님. 측정편은 디지털카메라로 재는 법 | `primary` |
| [Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) | Riot Games, 2021 | 실루엣이 가장 중요하고, 피해가 큰 기술일수록 눈에 띄어야 하며, 소음은 적어야 한다고 설명 | `primary` |

## 3. 난이도, 학습, 페이싱

| 레퍼런스 | 만든 사람·연도 | 볼 것 | 상태 |
|---|---|---|---|
| [Flow in Games](https://web.cs.wpi.edu/~gogo/courses/cs525H/papers/Flow_in_games_final.pdf) | Jenova Chen, USC, 2006 | 플레이어가 플레이 속 선택으로 난이도를 조절하는 구조. flOw로 시험함 | `primary` |
| [The Chemistry Of Game Design](https://www.gamedeveloper.com/design/the-chemistry-of-game-design) | Daniel Cook, 2007 | skill atom과 skill chain | `primary` |
| [The Structure of Fun](https://www.gamedeveloper.com/design/the-structure-of-fun-learning-from-i-super-mario-3d-land-i-s-director) | Koichi Hayashida, 2012 | Super Mario 3D Land의 네 단계 레벨 구조(기승전결) | `primary` |
| [The AI Systems of Left 4 Dead](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf) | Michael Booth(Valve), 2009 | 강도의 정점 3~5초 뒤 30~45초 이완. 난이도가 아니라 페이싱을 조절하며 보스 조우는 대상이 아님 | `primary` |
| [Making Crash Bandicoot – part 6](https://all-things-andy-gavin.com/2011/02/07/making-crash-bandicoot-part-6) | Jason Rubin, 2011 | 반복해서 죽으면 보호 아이템을 주거나 바위를 느리게 하는 식으로 약한 플레이어만 도움 | `primary` |
| [Hades의 God Mode](https://www.inverse.com/gaming/hades-god-mode-interview) | Inverse, 2021 | 피해 저항 20%로 시작해 사망마다 2%씩, 최대 80%. 수치는 기자의 설명임 | `secondary` |
| [Celeste의 Assist Mode](https://www.vice.com/en/article/celeste-assist-mode-change-and-accessibility) | Vice | 게임 속도, 무적, 스태미나 등 플레이어가 고르는 보조 옵션 | `secondary` |
| [Embracing Push Forward Combat in 'DOOM'](https://gdcvault.com/play/1024940/Embracing-Push-Forward-Combat-in) | Kurt Loudy, Jake Campbell(id Software), GDC 2018 | 필러를 아이디어의 필터로 쓰는 법. 플레이어가 움직이면 적의 공격을 일부러 빗나가게 함 | `primary` |
| [Difficult Games by Data and Design](https://www.gdcvault.com/play/1034478/UX-Summit-Difficult-Games-by) | Lanie Dixon, Sebastian Long, GDC 2024 | 내부 플레이, 분석 데이터, 사용자 조사, QA를 함께 써서 난이도를 맞춤 | `primary` |
| [Making a Modern Metroidvania Both Challenging and Accessible](https://gdcvault.com/play/1035518/-Prince-of-Persia-The) | Rémi Boutin(Ubisoft), GDC 2025 | Prince of Persia: The Lost Crown 사례 | `primary` |
| [Flavors of Challenge](https://gdcvault.com/free/gdc-26) | Brett Moody(Infinity Ward), GDC 2026 | 어려움을 여덟 요소로 나눔. 발표 목록만 확인함 | `primary` |
| [MDA](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/) | Robin Hunicke, Marc LeBlanc, Robert Zubek, 2004 | 규칙, 플레이 양상, 경험의 관계로 게임을 나눠 보는 틀. 초록만 확인함 | `primary` |
| [Game Balance](https://gamedesignconcepts.wordpress.com/2009/08/20/level-16-game-balance/) | Ian Schreiber, 2009 | 지배 전략, 비용 곡선, 상성 관계로 균형을 보는 강의 | `primary` |
| [Valve's Approach to Playtesting](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) | Mike Ambinder(Valve), GDC 2009 | 설계를 가설로, 플레이테스트를 실험으로 봄. 관찰, 생각 말하기, 질문, 통계의 장단점. 68쪽 중 40쪽까지 확인함 | `primary` |
| [Find usability issues with playtests](https://gamesuserresearch.com/find-usability-issues-in-games-with-playtests/) | Games User Research | 설계 의도를 먼저 확인하고, 진행 중에는 답을 주지 않으며 예상과 다른 행동을 적음 | `primary` |
| [How to Playtest like a Boss](https://boardgamedesignlab.com/playtest-like-a-boss/) | Gabe Barrett(Board Game Design Lab) | 보드게임 시험. 가설을 세우고 차례 시간, 점수, 선공 승률, 이긴 전략을 기록 | `primary` |

## 4. 기술, 사운드, 연출

| 레퍼런스 | 만든 사람·연도 | 볼 것 | 상태 |
|---|---|---|---|
| [Noita](https://noitagame.com/), [GDC 2019](https://www.gdcvault.com/play/1025695/Exploring-the-Tech-and-Design) | Petri Purho(Nolla Games) | 모든 픽셀을 시뮬레이션한다고 소개함. 발표에서는 가만히 있는 영역의 갱신을 건너뛴다고 설명 | `primary` |
| [Return of the Obra Dinn devlog](https://dukope.com/devlogs/obra-dinn/tig-32/) | Lucas Pope, 2017 | 1비트 디더링을 구면에 입혀 카메라 회전에도 안정시킴. 카메라 이동에는 해당하지 않음 | `primary` |
| [Developing 'Hi-Fi RUSH' Backwards](https://gdcvault.com/play/1034256/Developing-Hi-Fi-RUSH-Backwards) | John Johanas(Tango Gameworks), GDC 2024 | 공격이 닿는 순간을 박자에 맞춤. 박자를 놓쳐도 벌하지 않고 맞추면 보상함. 점프, 회피, 패링은 박자에 맞추지 않음 | `primary` |
| [Untitled Goose Game의 음악](https://online.ucpress.edu/jsmg/article/2/1/1/115922/Finding-Untitled-Goose-Game-s-Dynamic-Music-in-the) | Dan Golding, 2021 | 드뷔시 전주곡을 두 에너지로 연주해 박자 단위로 나누고 마을 사람의 관심도에 따라 바꿈 | `primary` |
| [Nemesis System 특허](https://patents.google.com/patent/US10926179B2/en) | Warner Bros. Entertainment, 2021 | 미국 특허 10,926,179. 2021-02-23 등록, 2036-08-11 만료 예정으로 표시됨 | `primary` |
| [Play by Sound](https://www.gdcvault.com/play/1023317/Overwatch-The-Elusive-Goal-Play) | Scott Lawlor, Tomas Neumann(Blizzard), GDC 2016 | Overwatch를 소리만으로도 플레이할 수 있게 하려던 목표. 발표 소개만 확인함 | `primary` |
| [Diablo IV 오디오 시스템](https://gdcvault.com/play/1034343/-Diablo-IV-Audio-Systems) | Kris Giampa, Michael Bartnett(Blizzard), GDC 2024 | 반복되는 기술 소리의 층 쌓기, 몬스터 소리의 동시 발음 제한과 중요도, 더킹. 발표 소개만 확인함 | `primary` |
| [Fix Your Timestep!](https://gafferongames.com/post/fix_your_timestep/) | Glenn Fiedler | 고정 틱으로 시뮬레이션하고 남은 시간만큼 화면을 보간해 떨림을 줄임 | `primary` |
| [Animation smoothness metric](https://web.dev/articles/smoothness) | web.dev(Google) | 웹 게임용. 평균 FPS 대신 놓친 프레임 비율을 평균, 1초 구간의 최악값, 95번째 백분위로 봄 | `primary` |

## 5. 접근성과 기본서

| 레퍼런스 | 만든 사람·연도 | 볼 것 | 상태 |
|---|---|---|---|
| [Xbox Accessibility Guidelines](https://docs.xbox.com/build/game-principles/accessibility/xbox-accessibility-guidelines) | Microsoft | 자막(104), 입력 재매핑(107), 흔들림과 움직임 설정(117), 광과민성(118) | `primary` |
| [Avoid flickering images and repetitive patterns](https://gameaccessibilityguidelines.com/avoid-flickering-images-and-repetitive-patterns/) | Game Accessibility Guidelines | 번쩍임 기준. 화면 면적 기준이 Xbox 지침과 다르므로 어느 쪽을 썼는지 적음 | `primary` |
| [The Art of Game Design](https://www.routledge.com/The-Art-of-Game-Design-A-Book-of-Lenses-Third-Edition/Schell/p/book/9781138632059) | Jesse Schell, 3rd ed. | 여러 관점(lens)으로 설계를 점검하는 책 | `primary` |
| [Theory of Fun for Game Design](https://www.oreilly.com/library/view/theory-of-fun/9781449363208/) | Raph Koster, 2nd ed. | 재미와 학습의 관계를 다루는 책 | `primary` |
