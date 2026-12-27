# DatsJingleBang

A team competition agent that plans bomber movements on a grid. A wall can protect a cell from a blast while blocking the shortest route to a target.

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
