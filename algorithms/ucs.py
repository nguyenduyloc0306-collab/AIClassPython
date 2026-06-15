from heapq import heappush, heappop

from algorithms.search_algorithm import SearchAlgorithm
from models.search_result import SearchResult

from utils.puzzle_utils import (
    move,
    matrix_key,
    board_to_string
)


class UCSAlgorithm(SearchAlgorithm):

    def solve(self, start, goal):

        frontier = []

        heappush(
            frontier,
            (
                0,                  # cost
                matrix_key(start),  # tie breaker
                start,
                []
            )
        )

        explored = set()

        output = []

        step = 0

        goal_key = matrix_key(goal)

        while frontier:

            cost, _, state, path = heappop(frontier)

            key = matrix_key(state)

            if key in explored:
                continue

            explored.add(key)

            step += 1

            output.append(
                f"\nSTEP {step}\n"
            )

            output.append(
                f"Cost = {cost}\n"
            )

            output.append(
                f"Frontier Size = {len(frontier)}\n"
            )

            output.append(
                f"Explored Size = {len(explored)}\n\n"
            )

            output.append(
                board_to_string(state)
            )

            output.append(
                "\n------------------------\n"
            )

            if key == goal_key:

                output.append(
                    "\nGOAL FOUND!\n"
                )

                output.append(
                    f"Path: {path}\n"
                )

                output.append(
                    f"Cost: {cost}\n"
                )

                output.append(
                    f"Total Steps: {step}\n"
                )

                return SearchResult(
                    "".join(output),
                    path
                )

            actions = [
                "UP",
                "LEFT",
                "DOWN",
                "RIGHT"
            ]

            for action in actions:

                next_state = move(
                    state,
                    action
                )

                if next_state is None:
                    continue

                next_key = matrix_key(
                    next_state
                )

                if next_key in explored:
                    continue

                heappush(
                    frontier,
                    (
                        cost + 1,
                        next_key,
                        next_state,
                        path + [action]
                    )
                )

        return SearchResult(
            "NO SOLUTION",
            []
        )