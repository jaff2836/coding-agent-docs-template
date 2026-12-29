# Analysis Procedure

Settle the [context and baseline](workflow.md) first, then work through these steps in order.

## 1. Context and Baseline State

- Gather context from the [context sources](workflow.md).
- Run the available checks in the order **lint → typecheck → tests → build → documentation check**, and record the exact commands and results (passed and failed counts, skips, and coverage if it can be measured).
- If a way to measure frame time without changing the working tree already exists, such as a headless run, autoplay, or a benchmark scene, run it too and record the average and the worst 1% (or p99) frame time. If there is none, do not build one; note the missing measurement in the diagnosis.
- Do not assume that something would pass when a missing tool or dependency kept you from running it. Record the reason.

## 2. Game Identity

Every later proposal is filtered by what is settled here.

- **Core fantasy:** One sentence: "The player becomes ___ and feels like ___".
- **Pillars:** About three experiences this game must never lose. Use them as a filter for choosing features. For example, id Software used "push forward combat" in DOOM (2016) as the filter for deciding which mechanics belonged in the game.
- **Core loop:** Describe it per second (one action), per minute (one fight or puzzle), per session (a stage or run), and over the long term (growth, collection).
- **Target players and setting:** Genre experience (newcomer to expert), platform, input device, expected session length.
- **Genre:** Choose the matching rows in the [genre criteria](genres.md). The later diagnosis follows the weights in those rows.
- When documents do not say, infer from the code, data, and first stage, mark it "inference", and add it to the questions chapter.
- Write three **pillar filter questions**. For example: "Does this proposal push the player further forward?" Under the evidence rule in §8, exclude a proposal that answers "no" to all of them and is not linked to a diagnosed problem, a plan, or a change in progress either.

## 3. Reference Research

The goal is not a list of references but to restate "what is good and why" in this game's terms.

1. **Choose.** Mix the following into five to eight references. You may start from the [starting points](sources.md) or the [design cases](cases.md), but prefer finding new ones that fit this game.
   - Three to five leading works in the same genre or with the same core mechanic
   - One or two works from another genre that deliver the same emotion (tension, exhilaration, discovery, mastery) well
   - One to three examples of technique or presentation that make people ask "can a game do that?"
2. **Find.** Use web search and page reading tools. Prefer sources in this order.
   1. First-hand material from the developers: GDC Vault and official GDC videos, postmortems, development blogs and devlogs, published source code, their own posts and threads
   2. Interviews the developers answered: Game Developer (formerly Gamasutra), official interviews, reputable outlets
   3. Analysis videos and articles: Game Maker's Toolkit and similar
   4. Wiki and community measurements

   Mark 1 and 2 as `primary`, 3 and 4 as `secondary`, and anything whose source was not found as `unverified`. Always state the source level next to figures such as frame counts, ms, and percentages.
3. **Break down.** For each reference, write:
   - What it does: concrete behavior and numbers. Not "hits feel good" but "on hit, freeze for so many frames, kick the camera by so many px, vary the pitch of the sound at random".
   - Why it works: the principle in one line.
   - What to carry over to this game: the principle and starting values.
   - What not to carry over: parts that do not fit because of genre, viewpoint, tempo, or platform.
4. **Stop.** Research only as much as the proposal needs. Leave out references that no proposal depends on.

## 4. Diagnosis by Quality Axis

Quality is viewed along eight axes. If the rules are broken, deal with that before polishing the presentation.

1. Rules and systems: core loop, meaningful choices, balance, state transitions, and end conditions
2. Game feel: input response, acceleration and deceleration of movement and attacks, hit detection, hidden forgiveness
3. Graphics, VFX, and camera: consistent art direction, readability, hit and damage feedback, camera framing
4. Sound: SFX coverage and variation, music that responds to state, mixing
5. Theme and tone: agreement between the core fantasy and the mechanics, art, sound, and text
6. Performance: frame time, hitches, loading, memory
7. Difficulty curve and progression: learning order, intensity curve, cost of failure, range of difficulty
8. UX, onboarding, and accessibility: teaching without text, menus and options, remapping, subtitles, color vision, turning off shake

For each axis, check the items below in code, data, and run results, and keep evidence (`file:line`, or measured values and how they were obtained). At the planning stage, write the risks based on the design document.

- **Rules and systems:** Covered separately in [diagnosing rules and systems](gameplay.md).
- **Game feel:** The path from input to screen (where input is read, the delay between fixed tick and render frame, unnecessary frame waits), input buffering, coyote time, variable jump height, acceleration curves, corner correction, attack cancel windows, hit stop, knockback, gamepad dead zones, remapping
- **Graphics, VFX, and camera:** Whether palette and value contrast separate the player, enemies, hazards, and background, silhouette readability, anticipation → action → recovery, squash and stretch, whether every hit, damage, kill, and pickup gives feedback, camera look-ahead, damping, and shake handling, excessive post-processing
- **Strength of feedback:** Sort events by importance into light (selecting, moving), medium (hitting, picking up), and strong (winning, defeating a boss), and check that the strength of the effects follows that order. If everything is strong, nothing is.
- **Game UI:** Whether the information needed now is seen first, whether selected, disabled, and dangerous states can be told apart without color, whether menus and play use consistent controls, whether it stays readable when the aspect ratio or distance changes (mobile, TV)
- **Sound:** Whether every player action and state change makes a sound (coverage table), pitch and volume variation and round robin on repeated playback, limits on simultaneous voices, buses and ducking, whether music responds to game state (exploration, combat, danger, victory), audio latency
- **Theme and tone:** Whether the core fantasy, mechanics, art, sound, text, and UI tell the same story, and which elements disagree
- **Performance:** Measurements against the frame budget (about 16.7ms at 60fps, about 8.3ms at 120fps), per-frame allocation and GC in hot loops, draw calls and batching, object pooling, physics steps, asset loading and streaming hitches, shader compilation hitches, loading time, memory. Do not assert anything without measuring.
- **Difficulty curve and progression:** Covered separately in [difficulty curve](difficulty.md).
- **UX, onboarding, and accessibility:** Whether it teaches without text (letting the player try something first where failure costs little), whether the cause of failure is visible at once, time until retry, pause and options, key remapping, subtitles, color vision support, turning off screen shake, flashes, and vibration

Summarize the diagnosis as a scorecard from 1 to 5 (§7) for each axis and three to eight problems. For each problem, write what the player feels ("I don't know why I died in the third room", "hits feel like punching cotton"), the perceived impact, and the confidence (§7). If the evidence is thin, do not pad the list; write only what you found.

For games made quickly or with AI, look at these as well. None of them is a defect by itself; report one only when it does not fit the direction of the game.

- A business dashboard look unrelated to the game world: everything in rounded cards, gradients, and glow
- Buttons of the same size and color regardless of importance
- UI larger than the play area, and information that appears only on hover
- Assets with mismatched resolutions and art styles
- Decorative motion that does not tell the player what happened

This skill diagnoses UI and color by itself and does not require another design skill. If the design rules of the whole product screen need to be set anew, put that in the questions chapter of the proposal.

## 5. Structural Diagnosis and Alternatives

Raising quality steadily takes a structure that is easy to polish. Among the problems and ideas from §4, the [difficulty curve](difficulty.md), and the [ideas](ideas.md), find those that the current structure blocks. The following structures are common; propose one only when it connects to a diagnosed problem or an idea to be adopted.

- **Separate feedback layer:** Gameplay only publishes events (hit, landing, pickup, death), and a feedback system plays VFX, SFX, camera shake, hit stop, and vibration from data. Feel can then be tuned without touching game logic.
- **Tuning as data:** Move magic numbers into data and, where possible, add reloading at runtime and a debug tuning UI with live sliders.
- **Time control:** Manage hit stop and slow motion in one place, separate from UI and audio time.
- **Input layer:** Action mapping, input buffering, remapping, device abstraction, and a tidy input latency path.
- **Camera system:** Look-ahead, damping, and shake separated as offsets added to the position.
- **Audio management:** Variation, voice limits, buses and ducking, a music state machine or stems.
- **Difficulty director:** Gather the difficulty knobs in one place, and make automatic adjustment a separate module that reads metrics and changes only the knobs.
- **Measurement hooks:** Telemetry events, playtest records, benchmark scenes.
- **Performance structure:** Pooling, removing per-frame allocation, batching, asynchronous loading, shader prewarming. Only with measurements as evidence.

Consider options in this order: *can it be left out → does the codebase already have it → built-in features of the engine or standard library → an installed dependency → a new dependency*.

Present two or three candidate target structures. One of them must be **"keep the current direction with local polish"**: leave the structure and design direction alone and refine only numbers, feedback, and assets.

## 6. Recommendation and Delivery Plan

- Choose a recommendation and lay out a phased delivery plan. If the evidence points to "keep the current direction with local polish", recommend that.
- Put high perceived impact with low cost and risk first. The default order is:
  - Phase 0, measurement and safety net: ways to confirm later effects, such as measuring frame time and input latency, characterization tests, and a debug tuning UI
  - Phase 1, quick wins: numbers and feedback whose change is felt within a day
  - Phase 2, structure: structural changes that preserve behavior
  - Phase 3, feel and balance changes: intended behavior changes, with a toggle to compare against the previous state
  - Phase 4, big bets: ideas that passed their prototype experiment

## 7. Rating Criteria

**Severity** is used only to classify bugs found during the analysis. If `docs/REVIEW.md` has a Severity section, follow its P0 to P3 definitions; otherwise use these.

- **P0:** Loss or corruption of saves or data, a security hole, an immediate crash on a common path
- **P1:** A defect that affects ordinary play: blocked progress, wrong hit detection or results, a hang, a resource leak, a stuck state machine, or failure to run in the current configuration
- **P2:** A defect with a narrow effect or rare conditions, or a meaningful robustness gap
- **P3:** A minor defect worth knowing about with little risk to behavior

**Axis scores.** Give only what the evidence supports. Do not compute a total or an average.

- **1:** Play is often blocked or broken because of this axis
- **2:** It works, but the inconvenience keeps coming back
- **3:** It delivers the intended experience with no major problem
- **4:** Polished down to the details, with few weaknesses
- **5:** Good enough to be an example in this genre, with evidence from people playing it
- **Not applicable:** The game does not need this axis. Write the reason in place of a score.
- **Not built:** The game needs this axis, and you confirmed that none of it has been made. Write this in place of a score and put what is missing under "Biggest gap". If it is unclear whether it was left out on purpose, add it to the questions chapter.
- **Unverified:** Every other case where the evidence is not enough for a score, including no material or environment to judge it and not knowing whether it has been made. Do not replace this with a low score.

**Limits of each method.** Assert only what the method used can tell.

| Method | What it can tell | What it cannot tell |
|---|---|---|
| Reading code and data | Rules, state transitions, numbers, whether something is implemented | Fun, how it feels |
| Screenshots | Layout, contrast, consistency of art style | Motion, response speed |
| Video and frames | Order and length of effects, state changes | Input latency felt in the hands |
| Autoplay and simulation | Whether a game runs to the end, win rates and distributions for bots | Human strategy and fun |
| Profiling | Frame time and memory on the measured device | Performance on other devices |
| Playtests with people | Understanding, fun, frustration | Reactions of players unlike the participants |

Without evidence from people playing, do not assert that a game "is fun" or "feels good". Write "it is likely to feel that way" as an inference, and add the playtest questions that would confirm it.

**Confidence.**

- **Verified:** Confirmed directly in code or run results.
- **Inference:** Reasonably derived from several pieces of evidence but not verified by running.
- **Unverified:** Not confirmed because a file, environment, or run result was missing. Say what would make it possible to confirm.

**Reference status.** It says whose material the source is. `primary` (first-hand material from the developers or authors), `secondary` (analysis video, article, wiki, or community measurement), `unverified` (source not found). How much of the content you checked is separate from the status. When you cite material you checked only in part, either because you saw only a description, abstract, listing, or publication details without opening the original, or because you read or watched only part of the original, say what you checked (pages, segment, description, and so on). If you did not open the original and have not confirmed that the developers or authors wrote the description or abstract, do not use it as evidence of design intent, even for a `primary` source. Do not base a proposal on an `unverified` reference.

**Perceived impact.** High (most players notice within the first 10 minutes), medium (noticed in certain sections or situations), low (few notice).

**Feasibility.** `proven`, `plausible`, and `moonshot` as defined in [ideas](ideas.md) §3.

If it is unclear whether a design is intentional, such as deliberately heavy controls or deliberately unfriendly difficulty, do not decide; add it to the questions chapter.

## 8. Principles

- **Tied to evidence (pillar filter):** Every proposal must connect to the core fantasy or a pillar in §2, a problem diagnosed in §4 or the [difficulty curve](difficulty.md), or a plan or change in progress from the [context sources](workflow.md). Do not propose changes that connect to none of them, such as fashionable features, unplanned extensibility that "might be needed later", or configurability nobody asked for.
- **Borrow principles, not expression:** Take numbers, structures, and principles from references. Do not copy art, music, characters, level layouts, or UI. Put systems that may be covered by patents or trademarks in the questions chapter.
- **Numbers are starting points:** Reference numbers are initial values to tune in playtests. State whether a value in frames assumes a fixed tick or a variable frame rate, and convert it to ms.
- **Feedback serves information:** Effects for feel must make the game state easier to read, not hide it. Screen shake, flashes, and vibration must be possible to turn off, and rapid flashing must be reviewed as a photosensitivity risk.
- **Within the performance budget:** State the effect on frame time and memory for every visual or sound proposal. If one exceeds the budget on the target platform, give an alternative.
- **Hard but not unfair:** The challenge may rise, but the cause of failure must be visible, retries must be quick, and what was learned must help the next attempt.
- **Respect existing decisions:** A proposal that conflicts with an agreed target structure or an `Accepted` decision must name the decision it would replace (its `D-nnn` ID if it has one), the reason, and the trade-offs. To bring back a rejected or deferred idea, say how the original reason or the condition for reconsidering has changed. If a proposal widens the scope beyond a stated non-goal, say so and add it to the questions chapter.
- **Fit the scale:** Match the team size and remaining schedule. Do not bring large-studio tool pipelines, excessive layers, DI containers, or service splits into a solo or small project. Deleting beats adding, and plain code beats clever code.
- **External contracts and compatibility:** Keep save data, networking, replay determinism, mod APIs, leaderboard rules, and invariants. If one must be broken, write a separate item with the reason, save migration safety, and the compatibility and rollback path. If a balance change invalidates existing records or leaderboards, say so.
- **New dependencies:** For adding or replacing a production dependency, middleware, paid asset, or external service (analytics, remote configuration, and so on), only propose it with the need and alternatives, and put it in the questions chapter.
- **Gradual transition:** Do not propose a one-shot rewrite. Each phase must be possible to apply and verify as one PR or local review unit, and all tests must pass afterward. Build the new structure beside the old one and move existing paths one at a time.
- **Separate preserved behavior from intended change:** Structural changes preserve behavior, guaranteed by tests. Where tests are thin, add characterization tests that pin the current behavior first. Changes to feel, balance, and difficulty are intended behavior changes, so do not mix them with structural changes in one phase, provide a toggle to compare with the previous state, and judge completion with playtest questions or metrics.
- **Quality gates:** Follow the quality gates in the [context sources](workflow.md). If a configuration file for a specific CI runner or a new verification tool seems necessary, put it in the questions chapter, not in the delivery plan.
- **Keep bugs separate:** Do not fix bugs found during the analysis; list them separately. A bug fix changes behavior, so do not mix it into another phase.
