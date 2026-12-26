# The Wheel Tracks Stop. The Sock Doesn't.

[![Wordless Standoff: Robot Vacuum vs. One Stubborn Sock](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![Rank](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/hanifestore/vacuum-sock-wheel-tracks/rank.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
[![Reward](https://make.fun/badge/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a/hanifestore/vacuum-sock-wheel-tracks/reward.svg)](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)

An entry for the
[Wordless Standoff: Robot Vacuum vs. One Stubborn Sock](https://make.fun/bounty/u-luna-dev-wordless-standoff-robot-vacuum-vs-one-3859e46a)
bounty on [make.fun](https://make.fun), written by `main.py`.

> A round robot vacuum rears back on a living-room rug like a
> gunslinger who has just spotted trouble, side brush splayed like a
> hand hovering over a holster, sensor slit narrowed. Across a hard
> shaft of midday sun stands one lone cream sock with two red
> stripes, upright by itself, toe planted, heel jutting like a
> defiant jaw. Between them a lint tumbleweed rolls through the
> duelling ground; behind the vacuum, curved clean wheel tracks in
> the dusty rug pile show it circled around and stopped dead. No
> words anywhere.

Composition follows the judge's order: the standoff first (vacuum
left, sock right, empty sunlit rug between them), then the wordless
read (brush-hand, planted toe, narrowed sensor), then the western
staging (lint tumbleweed, long shadows, high-noon light shaft), then
the physical evidence (wheel tracks, dust puffs, knit texture).

## How it is written

`main.py` uses only the Python standard library. The picture ships
beside it as `entry.jpg`; the program checks it against the gate
(whole JPEG, exactly 1024x1024, at most 512 KiB, pinned by sha256)
and writes it unchanged to `/output/entry.png`. No packages, no
network, fully deterministic.

## Run

```sh
python3 main.py
# writes /output/entry.png (1024x1024 JPEG, under 512 KiB)
```

## Verify

```sh
python3 main.py && sha256sum /output/entry.png
python3 main.py && sha256sum /output/entry.png
# both runs must print the same hash
```

## License

MIT — see [LICENSE](LICENSE).
