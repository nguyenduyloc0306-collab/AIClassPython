import heapq

from algorithms.search_algorithm import SearchAlgorithm
from models.node import Node
from models.search_result import SearchResult

from utils.puzzle_utils import (
    move,
    get_path,
    matrix_key,
    matrix_to_string
)


class AStarAlgorithm(SearchAlgorithm):

    def solve(self, start, goal):

        output = []

        frontier = []

        explored = set()

        counter = 0

        start_node = Node(start)

        heapq.heappush(
            frontier,
            (
                self.f(start_node, goal),
                counter,
                start_node
            )
        )

        step = 0

        while frontier:

            _, _, current = heapq.heappop(frontier)

            step += 1

            output.append(
                f"STEP {step}\n"
            )

            output.append(
                matrix_to_string(
                    current.state
                )
            )

            output.append(
                f"Depth = {current.depth}\n"
            )

            output.append(
                f"g(n) = {current.depth}\n"
            )

            output.append(
                f"h(n) = "
                f"{self.heuristic(current.state, goal)}\n"
            )

            output.append(
                f"f(n) = "
                f"{self.f(current, goal)}\n"
            )

            output.append(
                f"Frontier Size = "
                f"{len(frontier)}\n"
            )

            output.append(
                f"Explored Size = "
                f"{len(explored)}\n"
            )

            output.append(
                "------------------\n"
            )

            if current.state == goal:

                path = get_path(current)

                output.append(
                    "\nGOAL FOUND!\n"
                )

                output.append(
                    f"Path: {path}\n"
                )

                output.append(
                    f"Cost: {current.depth}\n"
                )

                output.append(
                    f"Total Step: {step}\n"
                )

                return SearchResult(
                    "".join(output),
                    path
                )

            explored.add(
                matrix_key(
                    current.state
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
                    current.state,
                    action
                )

                if new_state is None:
                    continue

                key = matrix_key(
                    new_state
                )

                if key in explored:
                    continue

                duplicate = False

                for _, _, node in frontier:

                    if matrix_key(
                        node.state
                    ) == key:

                        duplicate = True
                        break

                if duplicate:
                    continue

                child = Node(
                    new_state,
                    current,
                    action,
                    current.depth + 1
                )

                counter += 1

                heapq.heappush(
                    frontier,
                    (
                        self.f(child, goal),
                        counter,
                        child
                    )
                )

        return SearchResult(
            "NO SOLUTION",
            []
        )

    # =====================
    # HEURISTIC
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
    # F = G + H
    # =====================

    def f(
        self,
        node,
        goal
    ):

        return (
            node.depth
            +
            self.heuristic(
                node.state,
                goal
            )
        )