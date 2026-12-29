# Reference Starting Points

These are only starting points; prefer finding new references that fit this game better. The tables were checked on 2026-12-29. Cases by game are listed separately in the [design cases](cases.md). Before citing one in the proposal, open the link, confirm it again, and add its reference status. Do not fill in numbers that are not in the tables from memory.

## 1. Where to Look

| What you want to know | Where to look | What to know before using it |
|---|---|---|
| Game screens | [Game UI Database](https://www.gameuidatabase.com/), [Interface In Game](https://interfaceingame.com/) | The first is searched by screen type and color, the second by genre. They show the look, not the intent |
| Developer talks | [GDC Vault](https://gdcvault.com/free), [Valve Publications](https://www.valvesoftware.com/en/publications) | Part of GDC Vault is paid |
| Talks in Korean | [NDC Replay](https://ndcreplay.nexon.com/) | Talks from 2013 to 2022. Titles can be searched for hit feel, level design, tutorials, optimization, and more |
| Interviews with indie developers | [Road to the IGF](https://www.gamedeveloper.com/program/road-to-the-igf) | Asks each nominee about design intent |
| Choosing games to learn from | [GMTK 100](https://gmtk.substack.com/p/the-100-games-that-taught-me-game), [game design material from Riot](https://www.riotgames.com/en/artedu/game-design) | Use them only to pick candidates, and confirm intent in material from the developers |
| Design patterns | [Gameplay Design Patterns](https://gdp.cse.chalmers.se/index.php?title=Main_Page), [level design patterns in 2D games](https://www.gamedeveloper.com/design/level-design-patterns-in-2d-games) | The second draws six patterns from about 30 games: guidance, safe zone, foreshadowing, layering, branching, and pace breaking |
| 3D levels | [The Level Design Book](https://book.leveldesignbook.com/) | Some chapters are still empty |
| Animation | [Game Anim](https://www.gameanim.com/) | The site of Jonathan Cooper, author of *Game Anim* |
| Playtest methods | [Games User Research](https://gamesuserresearch.com/resources/) | A collection of guides on observing and asking |

## 2. Feel and Feedback

| Reference | By, year | What to look at | Status |
|---|---|---|---|
| [Juice It or Lose It](https://gdcvault.com/play/1016487/Juice-It-or-Lose) | Martin Jonasson, Petri Purho, 2012 | Adds feedback step by step to a simple brick breaker and shows how different the same rules feel | `primary` |
| [The art of screenshake](https://www.youtube.com/watch?v=AJdEqssNZ-U) | Jan Willem Nijman (Vlambeer), 2013 | Builds kick, shake, and effects onto a flat shooter one at a time | `primary` |
| [One shot in Nuclear Throne](https://www.rockpapershotgun.com/interview-jan-willem-nijman-on-nuclear-thrones-feel) | Jan Willem Nijman, Rock Paper Shotgun, 2013 | At 30fps and 320×240: bullets at 16px per frame, 0 to 4 degrees of spread, 6px camera kick, about 10 to 20ms freeze on hit. Names sound as probably the most important part | `primary` |
| [Game Feel](https://www.taylorfrancis.com/books/mono/10.1201/9781482267334/game-feel-steve-swink) | Steve Swink, CRC Press, 2008 | A book on game feel. Only its publication details were checked for this list | `primary` |
| [Celeste & Forgiveness](https://www.maddymakesgames.com/articles/celeste_and_forgiveness/index.html) | Maddy Thorson | Ten devices, including coyote time, jump buffering, halved gravity at the jump peak, and corner correction. It gives no frame counts | `primary` |
| [Eight Hit Stop Techniques](https://www.youtube.com/watch?v=tycbMSjDDLg) | Masahiro Sakurai, 2022 | Explains ways to use hit stop with examples from Super Smash Bros. Ultimate | `primary` |
| [Secrets of Game Feel and Juice](https://www.youtube.com/watch?v=216_5nu4aVQ) | Game Maker's Toolkit, 2015 | A video analysis of game feel | `secondary` |
| [50 Camera Mistakes](https://gdcvault.com/play/1020460/50-Camera) | John Nesky, GDC 2014 | A list of common camera mistakes. Titled 50 Game Camera Mistakes on YouTube | `primary` |
| [Scroll Back](https://www.gamedeveloper.com/design/scroll-back-the-theory-and-practice-of-cameras-in-side-scrollers) | Itay Keren, 2015 | Compares windows, snapping, and smooth following in 2D side-scrolling cameras with examples from games | `primary` |
| [Designing Game Feel: A Survey](https://arxiv.org/abs/2011.09201) | Martin Pichlmair, Mads Johansen, 2020 | Surveys over 200 sources and divides work on feel into tuning physicality, juicing for amplification, and streamlining for support. Only the abstract was checked | `secondary` |
| [Programming Responsiveness](https://www.gamedeveloper.com/programming/programming-responsiveness), [on measuring it](https://www.gamedeveloper.com/design/measuring-responsiveness-in-video-games) | Mick West, 2008 | Even in the best case, input takes up to three frames to reach the screen (100ms at 30fps, 50ms at 60fps). The value comes from the processing structure in the article and is not an acceptance threshold. The second article measures it with a digital camera | `primary` |
| [Clarity in League](https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/) | Riot Games, 2021 | Explains that silhouette matters most, that abilities dealing more damage must stand out more, and that noise must be low | `primary` |

## 3. Difficulty, Learning, and Pacing

| Reference | By, year | What to look at | Status |
|---|---|---|---|
| [Flow in Games](https://web.cs.wpi.edu/~gogo/courses/cs525H/papers/Flow_in_games_final.pdf) | Jenova Chen, USC, 2006 | Players adjust difficulty through choices made in play, tested with flOw | `primary` |
| [The Chemistry Of Game Design](https://www.gamedeveloper.com/design/the-chemistry-of-game-design) | Daniel Cook, 2007 | Skill atoms and skill chains | `primary` |
| [The Structure of Fun](https://www.gamedeveloper.com/design/the-structure-of-fun-learning-from-i-super-mario-3d-land-i-s-director) | Koichi Hayashida, 2012 | The four-step level structure of Super Mario 3D Land (kishōtenketsu) | `primary` |
| [The AI Systems of Left 4 Dead](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf) | Michael Booth (Valve), 2009 | A 3 to 5 second peak, then 30 to 45 seconds of relaxation. It adjusts pacing, not difficulty, and leaves boss encounters alone | `primary` |
| [Making Crash Bandicoot – part 6](https://all-things-andy-gavin.com/2011/02/07/making-crash-bandicoot-part-6) | Jason Rubin, 2011 | Helps only weaker players, for example by giving a protective item or slowing boulders after repeated deaths | `primary` |
| [God Mode in Hades](https://www.inverse.com/gaming/hades-god-mode-interview) | Inverse, 2021 | Starts at 20% damage resistance and gains 2% per death, up to 80%. The figures are the reporter's | `secondary` |
| [Assist Mode in Celeste](https://www.vice.com/en/article/celeste-assist-mode-change-and-accessibility) | Vice | Assistance that players choose, such as game speed, invincibility, and stamina | `secondary` |
| [Embracing Push Forward Combat in 'DOOM'](https://gdcvault.com/play/1024940/Embracing-Push-Forward-Combat-in) | Kurt Loudy, Jake Campbell (id Software), GDC 2018 | Using a pillar as a filter for ideas. Enemies miss on purpose while the player is moving | `primary` |
| [Difficult Games by Data and Design](https://www.gdcvault.com/play/1034478/UX-Summit-Difficult-Games-by) | Lanie Dixon, Sebastian Long, GDC 2024 | Combines internal play, analytics, user research, and QA to tune difficulty | `primary` |
| [Making a Modern Metroidvania Both Challenging and Accessible](https://gdcvault.com/play/1035518/-Prince-of-Persia-The) | Rémi Boutin (Ubisoft), GDC 2025 | The case of Prince of Persia: The Lost Crown | `primary` |
| [Flavors of Challenge](https://gdcvault.com/free/gdc-26) | Brett Moody (Infinity Ward), GDC 2026 | Divides difficulty into eight elements. Only the talk listing was checked | `primary` |
| [MDA](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/) | Robin Hunicke, Marc LeBlanc, Robert Zubek, 2004 | A framework that views a game through the relationship between rules, patterns of play, and experience. Only the abstract was checked | `primary` |
| [Game Balance](https://gamedesignconcepts.wordpress.com/2009/08/20/level-16-game-balance/) | Ian Schreiber, 2009 | A lesson on balance through dominant strategies, cost curves, and counters | `primary` |
| [Valve's Approach to Playtesting](https://cdn.fastly.steamstatic.com/apps/valve/2009/GDC2009_ValvesApproachToPlaytesting.pdf) | Mike Ambinder (Valve), GDC 2009 | Treats a design as a hypothesis and a playtest as an experiment. Strengths and weaknesses of observation, thinking aloud, questions, and statistics. Checked up to page 40 of 68 | `primary` |
| [Find usability issues with playtests](https://gamesuserresearch.com/find-usability-issues-in-games-with-playtests/) | Games User Research | Confirm the design intent first, give no answers during the session, and write down behavior that differs from what was expected | `primary` |
| [How to Playtest like a Boss](https://boardgamedesignlab.com/playtest-like-a-boss/) | Gabe Barrett (Board Game Design Lab) | Testing board games. Form a hypothesis and record turn time, scores, first-player win rate, and the winning strategy | `primary` |

## 4. Technique, Sound, and Presentation

| Reference | By, year | What to look at | Status |
|---|---|---|---|
| [Noita](https://noitagame.com/), [GDC 2019](https://www.gdcvault.com/play/1025695/Exploring-the-Tech-and-Design) | Petri Purho (Nolla Games) | Described as simulating every pixel. The talk explains that settled areas are skipped | `primary` |
| [Return of the Obra Dinn devlog](https://dukope.com/devlogs/obra-dinn/tig-32/) | Lucas Pope, 2017 | Maps 1-bit dithering onto a sphere so it stays stable while the camera rotates. This does not cover camera translation | `primary` |
| [Developing 'Hi-Fi RUSH' Backwards](https://gdcvault.com/play/1034256/Developing-Hi-Fi-RUSH-Backwards) | John Johanas (Tango Gameworks), GDC 2024 | Lands attacks on the beat, does not punish missing it, and rewards hitting it. Jumps, dashes, and parries are not adjusted to the beat | `primary` |
| [The music of Untitled Goose Game](https://online.ucpress.edu/jsmg/article/2/1/1/115922/Finding-Untitled-Goose-Game-s-Dynamic-Music-in-the) | Dan Golding, 2021 | Debussy preludes performed at two energy levels, cut roughly per beat, and switched by the villagers' interest level | `primary` |
| [Nemesis System patent](https://patents.google.com/patent/US10926179B2/en) | Warner Bros. Entertainment, 2021 | US patent 10,926,179, granted on 2021-02-23 and shown as expiring on 2036-08-11 | `primary` |
| [Play by Sound](https://www.gdcvault.com/play/1023317/Overwatch-The-Elusive-Goal-Play) | Scott Lawlor, Tomas Neumann (Blizzard), GDC 2016 | The goal of making Overwatch playable by sound alone. Only the talk description was checked | `primary` |
| [Diablo IV audio systems](https://gdcvault.com/play/1034343/-Diablo-IV-Audio-Systems) | Kris Giampa, Michael Bartnett (Blizzard), GDC 2024 | Layering for repeated skill sounds, voice limits and importance for monster sounds, and ducking. Only the talk description was checked | `primary` |
| [Fix Your Timestep!](https://gafferongames.com/post/fix_your_timestep/) | Glenn Fiedler | Simulates on a fixed tick and interpolates the picture by the remaining time to reduce stutter | `primary` |
| [Animation smoothness metric](https://web.dev/articles/smoothness) | web.dev (Google) | For web games. Looks at the share of dropped frames, not average FPS: the average, the worst value over a one-second window, and the 95th percentile | `primary` |

## 5. Accessibility and Books

| Reference | By, year | What to look at | Status |
|---|---|---|---|
| [Xbox Accessibility Guidelines](https://docs.xbox.com/build/game-principles/accessibility/xbox-accessibility-guidelines) | Microsoft | Subtitles (104), input remapping (107), shake and motion settings (117), photosensitivity (118) | `primary` |
| [Avoid flickering images and repetitive patterns](https://gameaccessibilityguidelines.com/avoid-flickering-images-and-repetitive-patterns/) | Game Accessibility Guidelines | Thresholds for flashing. The screen area threshold differs from the Xbox guideline, so state which one you used | `primary` |
| [The Art of Game Design](https://www.routledge.com/The-Art-of-Game-Design-A-Book-of-Lenses-Third-Edition/Schell/p/book/9781138632059) | Jesse Schell, 3rd ed. | A book that examines a design through many lenses | `primary` |
| [Theory of Fun for Game Design](https://www.oreilly.com/library/view/theory-of-fun/9781449363208/) | Raph Koster, 2nd ed. | A book on the relationship between fun and learning | `primary` |
