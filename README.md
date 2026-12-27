# DatsJingleBang

A team competition agent that plans bomber movements on a grid. A wall can protect a cell from a blast while blocking the shortest route to a target.

## Replay one turn

[![DatsJingleBang agent exits a blast zone in two steps](https://raw.githubusercontent.com/snopshot26/hakaton/5cb07ec6031e8885caa97d56763f276848a924d6/docs/cover.gif)](https://github.com/snopshot26/hakaton#replay-one-turn)

[Team animation by @snopshot26](https://github.com/snopshot26/hakaton#replay-one-turn) · [Local replay](replay.py) · [Pathfinder](pathfinding.py)

**Why move twice?** The crates on either side of the starting tile block horizontal movement. The first step down still leaves the agent within reach of the blast. The second takes it outside the cross.

Run this example from the repository root with Python 3.12. It uses the standard library and local modules. No server or token is needed.

~~~sh
python replay.py
~~~

~~~text
Crates in range: 2
0  (4, 5)  inside blast
1  (4, 6)  inside blast
2  (4, 7)  safe
~~~

This example uses a small static board to reproduce the route with this repository’s breadth-first search. It checks the exit position only. The teammate’s implementation scores the move separately. The linked animation belongs to the team demo and is excluded from this repository’s code license.

## Planning a move

```mermaid
flowchart LR
    Arena --> Blast[Mark blast zones] --> Paths[Find safe routes] --> Strategy --> Moves
```

## Run with Python 3.12

```sh
python -m pip install -r requirements.txt
python -m unittest -v
```

The tests cover blast barriers, detours and escaping a danger zone on a 7 × 5 board. For a live competition session set `DATS_TOKEN` in the environment and run `python main.py`. The default host is the test server. Only override `DATS_URL` with a trusted competition endpoint.

## License

[MIT](LICENSE) for the author’s original contributions only. This permission applies only to original material owned by Vagif Ismayilov. It does not cover other contributors' work, third-party code, competition frameworks, datasets, models, artwork or external services. Their respective terms continue to apply.
