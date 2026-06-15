from algorithms.search_algorithm import SearchAlgorithm

from models.search_result import SearchResult

from utils.puzzle_utils import (
    move,
    matrix_key,
    board_to_string
)


class HillClimbingAlgorithm(SearchAlgorithm):

    def heuristic(
        self,
        state,
        goal
    ):

        goal_pos = {}

        for i in range(3):
            for j in range(3):

                goal_pos[
                    goal[i][j]
                ] = (i, j)

        distance = 0

        for i in range(3):
            for j in range(3):

                value = state[i][j]

                if value == 0:
                    continue

                gi, gj = goal_pos[value]

                distance += (
                    abs(i - gi)
                    +
                    abs(j - gj)
                )

        return distance

    def solve(
        self,
        start,
        goal
    ):

        current = start

        current_h = self.heuristic(
            current,
            goal
        )

        path = []

        output = []

        step = 0

        visited = set()

        while True:

            step += 1

            output.append(
                f"\nSTEP {step}\n"
            )

            output.append(
                f"h = {current_h}\n\n"
            )

            output.append(
                board_to_string(
                    current
                )
            )

            output.append(
                "\n------------------------\n"
            )

            if (
                matrix_key(current)
                ==
                matrix_key(goal)
            ):

                output.append(
                    "\nGOAL FOUND!\n"
                )

                output.append(
                    f"Path: {path}\n"
                )

                output.append(
                    f"Cost: {len(path)}\n"
                )

                return SearchResult(
                    "".join(output),
                    path
                )

            visited.add(
                matrix_key(current)
            )

            best_state = None

            best_action = None

            best_h = current_h

            actions = [
                "UP",
                "LEFT",
                "DOWN",
                "RIGHT"
            ]

            for action in actions:

                next_state = move(
                    current,
                    action
                )

                if next_state is None:
                    continue

                if (
                    matrix_key(next_state)
                    in visited
                ):
                    continue

                h = self.heuristic(
                    next_state,
                    goal
                )

                if h < best_h:

                    best_h = h

                    best_state = next_state

                    best_action = action

            if best_state is None:

                output.append(
                    "\nLOCAL OPTIMUM REACHED\n"
                )

                output.append(
                    f"h = {current_h}\n"
                )

                return SearchResult(
                    "".join(output),
                    path
                )

            current = best_state

            current_h = best_h

            path.append(
                best_action
            )