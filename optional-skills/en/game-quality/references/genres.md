# Genre Criteria

Adjust the weight of the shared axes to the genre. This prevents the mistake of marking down a turn-based game by the standards of an action game.

- Read every row that applies. For a deck-building roguelike, read both board and card games and roguelikes. If no row fits, pick the closest and say why.
- The table lists conventions. If this game departs from one on purpose, follow the game's intent; if the intent is unclear, add it to the questions chapter.
- "Look at less" means do not lower the score for it. If the game does not need the axis, write `not applicable`.

## 1. Genre Table

| Genre | Look at more | Look at less, and cautions |
|---|---|---|
| 2D platformer | Jump arc, input buffering, collision, camera tracking, time until retry | Growth and economy |
| Action and fighting | Attack telegraphs, hit feedback, hurtboxes, evasion, recovery time | Separate intended weight from input latency |
| FPS and TPS | Aim sensitivity, input latency, recoil, field of view, direction of damage | Whether shake gets in the way of aiming |
| Puzzle | The order in which rules are discovered, undo and reset, fairness of solutions | Reaction speed and flashy impact |
| Board and card | Correct rules, showing the turn and legal actions, card readability, hidden information | Screen shake and hit stop. Follow §2 |
| Strategy and RTS | Issuing orders, selection feedback, information density, resource flow | Reading the battlefield matters more than the feel of one unit |
| RPG | Growth curve, rewards, gear comparison, inventory, quest guidance | Growth in which only the numbers get bigger |
| Roguelike | Range of randomness, build variety, what remains after failure, length of a run | Separate runs lost to luck from runs lost to mistakes |
| Simulation and management | Tracing causes, state changes, time control, economic balance | Accurate information matters more than control response |
| Narrative | Dialogue readability, consequences of choices, progress control, replaying scenes | Difficulty. Never getting stuck may be the goal |
| Racing and sports | Inertia and sense of speed, input response, consistent physics | If realism conflicts with fun to control, check the intent |
| Rhythm | Audio latency calibration, timing windows, agreement between beat and screen | Weigh frame hitches more heavily than in other genres |
| Online competitive | Latency and reconnection, state synchronization, handling leavers, fairness | Whether hidden forgiveness is unfair to the opponent |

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
