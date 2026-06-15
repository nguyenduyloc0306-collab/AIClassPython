from algorithms.search_algorithm import SearchAlgorithm

from models.search_result import SearchResult

from utils.puzzle_utils import (
    move,
    matrix_key,
    board_to_string
)


class IDAStarAlgorithm(SearchAlgorithm):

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

        self.goal = goal

        self.goal_key = matrix_key(goal)

        self.output = []

        self.step = 0

        threshold = self.heuristic(
            start,
            goal
        )

        while True:

            visited = set()

            result = self.search(
                start,
                [],
                0,
                threshold,
                visited
            )

            if isinstance(
                result,
                SearchResult
            ):
                return result

            if result == float("inf"):

                return SearchResult(
                    "NO SOLUTION",
                    []
                )

            threshold = result

    def search(
        self,
        state,
        path,
        g,
        threshold,
        visited
    ):

        self.step += 1

        h = self.heuristic(
            state,
            self.goal
        )

        f = g + h

        self.output.append(
            f"\nSTEP {self.step}\n"
        )

        self.output.append(
            f"g={g} h={h} f={f}\n\n"
        )

        self.output.append(
            board_to_string(
                state
            )
        )

        self.output.append(
            "\n------------------------\n"
        )

        if f > threshold:

            return f

        key = matrix_key(state)

        if key == self.goal_key:

            self.output.append(
                "\nGOAL FOUND!\n"
            )

            self.output.append(
                f"Path: {path}\n"
            )

            self.output.append(
                f"Cost: {len(path)}\n"
            )

            self.output.append(
                f"Total Steps: {self.step}\n"
            )

            return SearchResult(
                "".join(
                    self.output
                ),
                path
            )

        visited.add(key)

        minimum = float("inf")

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

            if next_key in visited:
                continue

            result = self.search(
                next_state,
                path + [action],
                g + 1,
                threshold,
                visited.copy()
            )

            if isinstance(
                result,
                SearchResult
            ):
                return result

            minimum = min(
                minimum,
                result
            )

        return minimum