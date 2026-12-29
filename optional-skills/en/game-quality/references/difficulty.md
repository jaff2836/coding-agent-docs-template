# Designing the Difficulty Curve

The aim is for the player to feel "hard but not unfair, one more try".

For **games without stages** (competitive board games, card battles, sports, and so on), change the horizontal axis and apply the same order. Do not invent stages the game does not have.

- Learning curve: what the player newly understands in the first, fifth, and twentieth game
- Tension curve within one game: the number of choices and how irreversible they are in the opening, middle, and end
- Opponent curve: levels of AI opponents, or matchmaking by skill

Choose those of the three that this game has, and for steps that do not fit, such as section structure and checkpoints, write "not applicable" with the reason.

Design it in this order.

1. **Break down the challenge.** Separate where this game's difficulty comes from: execution (reaction, accuracy, timing), knowledge (learning patterns and rules), judgment (choosing strategy and resources), endurance (keeping focus), and uncertainty (randomness). The mix differs by genre, and changing the mix makes it a different game.
2. **Skill chain.** List the skills the player must learn as atoms and decide the order in which they appear (Daniel Cook's skill atoms and skill chains). Introduce each skill alone, where failure costs little, and combine it with others only after it has been learned.
3. **Section structure.** Give each level or world four steps: introduction → development → twist → combination (the kishōtenketsu that Koichi Hayashida used for level design in Super Mario 3D Land). Bring in only one new element per section.
4. **Intensity curve.** Use a sawtooth as the default: intensity rises within a section, falls in rest sections, and the floor rises with each new section. Always follow a peak (a boss or climax) with a release. The AI Director in Left 4 Dead, which creates peaks and valleys of intensity, is a useful reference. It adjusts pacing, not difficulty.
5. **Cost of failure.** For each section, set the time from death to control, checkpoint spacing, progress and resources lost, how readable the cause of death is, and how long attacks are telegraphed. The harder the section, the faster the retry should be.
6. **Hidden forgiveness.** Consider coyote time, jump and input buffering, corner correction, a player hurtbox smaller than the sprite and a pickup area larger than it, and invincibility after a hit. Maddy Thorson calls such devices a big reason why Celeste can feel kind although it is very difficult. If the game has competition or speedrunning, check that they do not harm determinism and fairness.
7. **Range of difficulty.** One curve cannot fit every player, so decide how to widen the range.
   - Optional, easier: an assist mode (Celeste's Assist Mode) or gradual assistance (the God Mode in Hades starts at 20% damage resistance and gains 2% with each death, up to 80%)
   - Optional, harder: separate hard routes or collectibles, self-imposed restrictions, and higher difficulty levels
   - Automatic adjustment (DDA): the Crash Bandicoot team aimed to help weaker players without changing the game for better ones. When proposing it, also write the metric, the knobs, the upper and lower limits, damping that prevents sudden swings, whether the player is told, and whether it is off in competitive or record modes.
   - Player-led adjustment: a structure like flOw, where players choose whether to go somewhere more dangerous
8. **Knobs.** Show in a table which knob rises in each section: numbers (enemy HP, speed, count, attack frequency), time (telegraph length, timing windows), space (platform width, safe areas), information (telegraphs, UI), resources (healing, ammunition, checkpoints), combination (how many skills are demanded at once), and randomness (variance). Raise only one or two knobs at a time in a section.
9. **Measurement plan.** Form hypotheses for the target number of attempts per section, clear time, drop-off points, a heat map of deaths, and the first 10 and 30 minutes. Playtests (observing without explanation, thinking aloud, recording a first play), telemetry, QA, and internal play are each biased, so use several together. A target number is a hypothesis to test, not an answer to hit.
10. **Result.** Draw the current curve (estimated from level data and code, marked "inference") and the target curve together in a Mermaid `xychart-beta` chart, and attach the section table (chapter 6 of the [proposal format](proposal.md)).
