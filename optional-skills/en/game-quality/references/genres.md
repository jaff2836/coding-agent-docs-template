# Genre Criteria

Adjust the weight of the shared axes to the genre. This prevents the mistake of marking down a turn-based game by the standards of an action game.

- Read every row that applies. For a deck-building roguelike, read both board and card games and roguelikes. If no row fits, pick the closest and say why. If rows disagree, follow the one that lists it under "Look at more".
- The table lists conventions. If this game departs from one on purpose, follow the game's intent; if the intent is unclear, add it to the questions chapter.
- Do not lower the score because something under "Look at less" is missing or simple. If something that exists actually gets in the way of play, reflect it in the score whichever column it is in.
- "Caution" lists problems that are easy to miss in this genre, so always check them during the diagnosis.
- If the game does not need the axis, write `not applicable`.

## 1. Genre Table

| Genre | Look at more | Look at less | Caution |
|---|---|---|---|
| 2D platformer | Jump arc, input buffering, collision, camera tracking, time until retry | Growth and economy | Whether hidden correction gets in the way of precise control |
| Action and fighting | Attack telegraphs, hit feedback, hurtboxes, evasion, recovery time | Economy and collection | Separate intended weight from input latency |
| FPS and TPS | Aim sensitivity, input latency, recoil, field of view, direction of damage | Growth and economy | Whether shake gets in the way of aiming |
| Puzzle | The order in which rules are discovered, undo and reset, fairness of solutions | Reaction speed and flashy impact | Separate being stuck on a rule from being stuck on unclear display |
| Board and card | Correct rules, showing the turn and legal actions, card readability, hidden information | Screen shake and hit stop | Follow §2 |
| Strategy and RTS | Issuing orders, selection feedback, information density, resource flow | The feel of a single unit | Whether the battlefield stays readable with many units |
| RPG | Growth curve, rewards, gear comparison, inventory, quest guidance | Frame-level game feel (if turn-based) | Whether growth only makes the numbers bigger |
| Roguelike | Range of randomness, build variety, what remains after failure, length of a run | A fixed level order | Separate runs lost to luck from runs lost to mistakes |
| Simulation and management | Tracing causes, state changes, time control, economic balance | Speed of control response | Whether the numbers on screen match the actual calculation |
| Narrative | Dialogue readability, consequences of choices, progress control, replaying scenes | Difficulty. Never getting stuck may be the goal | Whether it promises consequences that choices do not have |
| Racing and sports | Inertia and sense of speed, input response, consistent physics | Story and collection | If realism conflicts with fun to control, check the intent |
| Rhythm | Audio latency calibration, timing windows, agreement between beat and screen | Movement and camera | Weigh frame hitches more heavily than in other genres |
| Online competitive | Latency and reconnection, state synchronization, handling leavers, fairness | Story and presentation | Whether hidden forgiveness is unfair to the opponent |

## 2. Board, Card, and Turn-Based Games

"What can I do now, and what just happened" comes before spectacle.

- **Turn:** Are whose turn it is, the time left, and the actions left always visible?
- **Legal actions:** Are playable positions and cards distinguishable, and is a reason given for an illegal action?
- **Results:** When effects chain, can the player follow the cause and order? Is there a log for what was missed?
- **Mistakes:** Is it easy to press something irreversible by accident? Do undo and confirmation fit the rules of the game?
- **Boundaries of information:** Does the screen separate what only I know, what everyone knows, and what no one knows?
- **Waiting:** How long is the opponent's turn, can animations be skipped or sped up, and what happens when the opponent is away?
- **Learning the rules:** Can someone reading the rules for the first time finish a game without anyone explaining?
- **AI opponents:** Can the player feel the difference between levels? Do the mistakes of lower levels look human?

Draw the difficulty curve with the part on games without stages in the [difficulty curve](difficulty.md).
