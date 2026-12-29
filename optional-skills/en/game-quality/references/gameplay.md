# Diagnosing Rules and Systems

Look at what is left when the presentation is stripped away: whether the rules create interesting choices and run to the end without contradiction. Read the row for this game in the [genre criteria](genres.md) first.

## 1. Working Back from Experience to Rules

MDA divides a game into rules (Mechanics), the patterns of play those rules create (Dynamics), and the experience the player feels (Aesthetics) ([source](sources.md)). Makers see the rules first, but players meet the experience first. So start from the experience and trace a problem backwards.

1. Pick an experience from the game identity that is not coming through now. For example: "tense until the last turn"
2. Write the pattern of play that blocks it. For example: whoever leads early simply wins
3. Find the rule or number that creates that pattern in the code and data. For example: each win gives more resources for the next round

If the chain does not reach the third step, mark the cause "inference" or "unverified".

## 2. Core Loop and Choices

| What to look at | Question to check | Sign of a problem |
|---|---|---|
| Core loop | Does the result of an action give a reason for the next one? | Rewards do not change what to do next |
| Meaningful choices | Does each option differ in cost, benefit, and risk? | Every option gives the same result, or one is always right |
| Dominant strategy | Does one strategy make the others useless? | Only one weapon, card, or line of play is used |
| Risk and reward | Does taking a risk pay back? | The safe path is always better |
| Counterplay | Can the player notice an opponent's action and block or avoid it? | The player learns what it was only after being hit |
| Comeback and closing | Is there something to do when behind, and does a decided game end quickly? | The game drags on with the result settled |

Not every game needs growth or a reward economy. Do not propose adding new systems to games with simple rules and deep choices, such as Go or gomoku.

## 3. Completeness of the Rules

Find and list the states and transitions in the code, then check the following.

- **Ending:** Does every normal flow end in a win, loss, draw, or abort? Include having no legal move, an empty deck, and two conditions met at the same time.
- **Illegal transitions:** Are actions accepted out of turn, during an animation, while paused, or when a button is pressed twice quickly?
- **One source of judgment:** Do what the screen shows as possible and the actual rule check use the same code?
- **Order:** When several effects happen at once, is the resolution order fixed and can the player know it?
- **Save and restore:** Do the state, remaining time, and random sequence continue after loading a save or reconnecting?
- **Hidden information:** Do values that must stay hidden, such as an opponent's hand, leak through the screen, logs, or network responses?
- **Reproduction:** Where the same input and seed must give the same result (replays, match synchronization), do they?

Anything that breaks here is a bug, not a quality problem. Do not fix it; write it in the bug chapter of the proposal.

## 4. Balance

- **Cost and effect:** Line up options of the same kind by cost and effect and find those far off the line.
- **Circular relationships:** If balance rests on counters, as in rock-paper-scissors, check that the counters really change choices.
- **Starting conditions:** Look at win rates by first and second move, faction, and starting position. The first player can have an advantage even under symmetric rules.
- **Basis for numbers:** If records or simulations already exist, state the sample size and conditions. A win rate between bots is not a win rate between people.

For a useless option, consider both strengthening it and removing it. Removing it is often better.
