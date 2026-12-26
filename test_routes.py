import unittest
from game_map import GameMap
from data_structures import Point
from pathfinding import get_path_to_point, find_nearest_safe_tile


class RouteTests(unittest.TestCase):
    def setUp(self):
        self.board = GameMap(dict(map_size=[7, 5], arena=dict(
            walls=[[3, 1]], obstacles=[[5, 2]], bombs=[dict(pos=[3, 2], range=3)])))

    def test_blast_stops_at_barrier(self):
        self.assertTrue(self.board.is_safe(3, 0))
        self.assertTrue(self.board.is_safe(6, 2))
        self.assertFalse(self.board.is_safe(4, 2))

    def test_detour(self):
        path = get_path_to_point(Point(2, 1), Point(4, 1), self.board)
        self.assertEqual(len(path), 4)
        self.assertTrue(all(self.board.is_safe(p.x, p.y) for p in path))
        self.assertIsNone(get_path_to_point(Point(2, 1), Point(3, 1), self.board))

    def test_escape(self):
        path = find_nearest_safe_tile(Point(2, 2), self.board)
        self.assertEqual(len(path), 1)
        self.assertTrue(self.board.is_safe(path[0].x, path[0].y))
