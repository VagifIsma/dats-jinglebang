"""Replay the team demo with this repository's breadth-first escape search."""
from data_structures import Point
from game_map import GameMap
from pathfinding import find_nearest_safe_tile


def main():
    start = Point(4, 5)
    crates = [[3, 5], [5, 5]]
    board = GameMap({
        "map_size": [9, 9],
        "arena": {
            "walls": [],
            "obstacles": crates,
            "bombs": [{"pos": [start.x, start.y], "range": 1}],
        },
    })
    path = find_nearest_safe_tile(start, board)
    print("Crates in range:", sum(not board.is_safe(x, y) for x, y in crates))
    if not path:
        raise SystemExit("No exit found")
    for step, cell in enumerate([start, *path]):
        status = "safe" if board.is_safe(cell.x, cell.y) else "inside blast"
        print(f"{step}  ({cell.x}, {cell.y})  {status}")


if __name__ == "__main__":
    main()
