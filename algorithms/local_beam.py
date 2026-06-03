import heapq

from algorithms.search_algorithm import SearchAlgorithm
from models.node import Node
from models.search_result import SearchResult

from utils.puzzle_utils import (
    move,
    matrix_key,
    matrix_to_string
)


class LocalBeamAlgorithm(SearchAlgorithm):

    def __init__(self, beam_width=3):

        self.beam_width = beam_width

    def solve(self, start, goal):

        output = []

        step = 0

        start_node = Node(start)

        beam = [start_node]

        explored = set()

        while beam:

            step += 1

            output.append(
                f"\nSTEP {step}\n"
            )

            output.append(
                f"Beam Size = {len(beam)}\n"
            )

            output.append(
                "====================\n"
            )

            for node in beam:

                output.append(
                    matrix_to_string(
                        node.state
                    )
                )

                output.append(
                    f"h(n) = "
                    f"{self.heuristic(node.state, goal)}\n"
                )

                output.append(
                    "--------------------\n"
                )

                if node.state == goal:

                    path = self.get_path(node)

                    output.append(
                        "\nGOAL FOUND!\n"
                    )

                    output.append(
                        f"Path: {path}\n"
                    )

                    output.append(
                        f"Cost: {node.depth}\n"
                    )

                    return SearchResult(
                        "".join(output),
                        path
                    )

            candidates = []

            for node in beam:

                explored.add(
                    matrix_key(
                        node.state
                    )
                )

                actions = [
                    "UP",
                    "LEFT",
                    "DOWN",
                    "RIGHT"
                ]

                for action in actions:

                    new_state = move(
                        node.state,
                        action
                    )

                    if new_state is None:
                        continue

                    key = matrix_key(
                        new_state
                    )

                    if key in explored:
                        continue

                    child = Node(
                        new_state,
                        node,
                        action,
                        node.depth + 1
                    )

                    candidates.append(
                        child
                    )

            if not candidates:

                break

            candidates.sort(
                key=lambda n:
                self.heuristic(
                    n.state,
                    goal
                )
            )

            beam = candidates[
                :self.beam_width
            ]

        return SearchResult(
            "NO SOLUTION",
            []
        )

    # =====================

    def heuristic(
        self,
        state,
        goal
    ):

        distance = 0

        for value in range(1, 9):

            sx = sy = 0
            gx = gy = 0

            for i in range(3):

                for j in range(3):

                    if state[i][j] == value:
                        sx, sy = i, j

                    if goal[i][j] == value:
                        gx, gy = i, j

            distance += (
                abs(sx - gx)
                +
                abs(sy - gy)
            )

        return distance

    # =====================

    def get_path(self, node):

        path = []

        while node.parent:

            path.append(
                node.action
            )

            node = node.parent

        path.reverse()

        return path