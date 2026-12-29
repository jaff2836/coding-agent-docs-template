# Design Cases

Use these tables to find a case that resembles a problem and borrow its principle. They do not rank good games.

- Start from a diagnosed problem and read only the matching rows. Do not start from a case and add a feature.
- "What was confirmed" was checked in the linked pages on 2026-12-29. `primary` means the developers wrote it or answered it themselves, and `secondary` means someone else's analysis or an article relaying what the developers said. Cite design intent only from `primary` rows. For some rows only a video or talk description, or an abstract, was checked, and the row says so. Until you open the original, cite such a row no further than what was checked, and unless you confirmed that the developers or authors wrote that description or abstract themselves, do not use it as evidence of design intent even when the row is `primary`.
- "Caution" is this skill's own reading. Do not present it as the developers' words in the proposal.
- For a game not listed here, find a source through the reference research in the [analysis procedure](analysis.md) first.

## 1. Feedback and Controls

| Principle | Example and source | What was confirmed | Caution | Status |
|---|---|---|---|---|
| Big effects only for big results | Balatro, [development timeline](https://localthunk.com/blog/balatro-timeline-3aarh) | A very good hand sets the score on fire. The developer writes that a friend suggested it and that they disliked it at first, but it fit the game perfectly | The distinction disappears if ordinary results get it too | `primary` |
| Answer every input | Hearthstone, [UI picks by developers](https://www.gamedeveloper.com/audio/6-examples-of-ui-design-that-every-game-developer-should-study) | Clicks in menus and card movement, not only combat, get a visual and audio response | Keep it short for repeated actions | `secondary` |

For feel and input forgiveness, see §2 of the [starting points](sources.md).

## 2. Information and Screens

| Principle | Example and source | What was confirmed | Caution | Status |
|---|---|---|---|---|
| Show things in the order they are judged | Team Fortress 2, [Valve talk](https://cdn.fastly.steamstatic.com/apps/valve/2008/MIGS08_ConnectingVisualsToGameplay.pdf) | Team is read by color, class by silhouette, and the held weapon by the strongest contrast, placed at chest height | Whether this survives more skins and backgrounds | `primary` |
| Show everything and let the player choose | Into the Breach, [developer interview](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-subset-games-i-into-the-breach-i-) | Enemy attacks are shown in advance so that every death feels like the player's own fault. A second goal, protecting the city, creates the choices | Does not suit games whose fun is hidden information | `primary` |
| Test how intent is displayed | Slay the Spire, [War Stories](https://arstechnica.com/video/watch/war-stories-slay-the-spire-war-stories/) | The way the enemy's next action is shown was overhauled through playtesting. Only the video description was checked | Giving information is not the same as making it readable | `primary` |
| Reduce eye movement | Overwatch, [UI picks by developers](https://www.gamedeveloper.com/audio/6-examples-of-ui-design-that-every-game-developer-should-study) | Zarya's energy display sits around the crosshair | Too much near the crosshair blocks the view | `secondary` |
| Put the interface inside the world | Dead Space, [GDC 2013 talk](https://www.gamedeveloper.com/design/video-designing-i-dead-space-i-s-immersive-user-interface) | Health, inventory, weapon selection, and navigation appear as devices inside the game. Only the talk description was checked | If it becomes hard to read, an ordinary HUD is better | `primary` |
| Operate it where it is | Factorio, [Friday Facts #238](https://www.factorio.com/blog/post/fff-238) | Puts function and readability before decoration, and explains an element with the element itself, not in another window. The same post publishes an internal objection that buttons do not look like buttons | Whether a clean look hides what can be operated | `primary` |
| Flatten deep menus | Clash Royale, [UI picks by developers](https://www.gamedeveloper.com/audio/6-examples-of-ui-design-that-every-game-developer-should-study) | Players swipe between tabs, so menus are not hidden several levels deep | The first screen can become crowded | `secondary` |

## 3. Learning and Space

| Principle | Example and source | What was confirmed | Caution | Status |
|---|---|---|---|---|
| Do, not read | Plants vs. Zombies, [summary of a talk](https://www.gamedeveloper.com/design/gdc-2012-10-tutorial-tips-from-i-plants-vs-zombies-i-creator-george-fan) | Rules are introduced across the whole game, and money appears only after ten levels. Help is shown only to players who struggle | Whether experienced players get bored | `secondary` |
| Split a concept when players get stuck | Portal, [article by the team](https://www.gamedeveloper.com/design/thinking-with-portals-creating-valve-s-new-ip) | Adding two easier sections before a puzzle that stopped many players made them learn the concept much faster. The team watched first-time players every week | Do not change it because one person got stuck | `primary` |
| Connect space along many routes | Hollow Knight, [developer interview](https://www.pcgamer.com/how-to-design-a-great-metroidvania-map/) | A fixed order of abilities was gradually loosened, and areas were connected in as many ways as possible | More connections make guidance more important | `primary` |
| Let knowledge be the key | Outer Wilds, [GMTK 100](https://gmtk.substack.com/p/the-100-games-that-taught-me-game) | Progress is gated by understanding the world, not by combat or abilities | Once the answer is known, there is less reason to replay | `secondary` |

## 4. Failure, Systems, and Story

| Principle | Example and source | What was confirmed | Caution | Status |
|---|---|---|---|---|
| Let the story continue after death | Hades, [article summarizing an interview](https://www.gamedeveloper.com/design/how-supergiant-weaves-narrative-rewards-into-i-hades-i-cycle-of-perpetual-death) | Easing the pain of dying and restarting was an early goal, and dialogue is chosen to fit the situation | It needs a lot of dialogue | `secondary` |
| Show what was gained, not lost | Everspace, [Deep Dive](https://www.gamedeveloper.com/design/game-design-deep-dive-managing-randomization-frustration-in-i-everspace-i-) | At the moment of death, the game shows what the run earned and lets the player upgrade right away. The goal was one hour to finish, but the average took 30 minutes longer | Whether permanent upgrades replace skill | `primary` |
| Build depth from combinations | Slay the Spire, [GMTK 100](https://gmtk.substack.com/p/the-100-games-that-taught-me-game) | Cards strengthen each other. Because of randomness, a strong combination is not always available | Without randomness, one right combination sets in | `secondary` |
| Reduce the loop to one thing | Vampire Survivors, [GMTK 100](https://gmtk.substack.com/p/the-100-games-that-taught-me-game) | Attacks are automatic, leaving only movement and growth choices | Judge separately whether what holds the player is a good experience | `secondary` |
| Let systems make the story | Rimworld, [GMTK 100](https://gmtk.substack.com/p/the-100-games-that-taught-me-game) | Several systems collide and create unexpected events | If the cause cannot be known, it turns into unfairness | `secondary` |
| Convey emotion through controls | Florence, [GMTK 100](https://gmtk.substack.com/p/the-100-games-that-taught-me-game) | Speech bubbles are assembled as puzzle pieces, which shows how well two people's conversation is going | A repeated metaphor becomes a chore | `secondary` |

## 5. Accessibility

| Principle | Example and source | What was confirmed | Caution | Status |
|---|---|---|---|---|
| Group settings so they are easy to find | The Last of Us Part II, [official guide](https://www.naughtydog.com/blog/THE_LAST_OF_US_PART_II_ACCESSIBILITY_FEATURES_DETAILED) | More than 60 settings are grouped into three presets for vision, hearing, and motor needs, and can also be changed one by one. A high contrast display mutes the background and makes characters and items stand out | A small team should start with remapping, subtitles, and turning off shake | `primary` |
