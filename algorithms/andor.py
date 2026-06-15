from algorithms.search_algorithm import SearchAlgorithm

from models.search_result import SearchResult

from utils.puzzle_utils import (
    move,
    matrix_key,
    board_to_string
)


class AndOrGraphAlgorithm(SearchAlgorithm):

    MAX_DEPTH = 30

    def solve(
        self,
        start,
        goal
    ):

        self.goal = goal

        self.goal_key = matrix_key(
            goal
        )

        self.output = []

        self.step = 0

        plan = self.or_search(
            start,
            []
        )

        if plan is None:

            return SearchResult(
                "NO SOLUTION",
                []
            )

        self.output.append(
            "\nGOAL FOUND!\n"
        )

        self.output.append(
            f"Path: {plan}\n"
        )

        self.output.append(
            f"Cost: {len(plan)}\n"
        )

        self.output.append(
            f"Total Steps: {self.step}\n"
        )

        return SearchResult(
            "".join(self.output),
            plan
        )

    def or_search(
        self,
        state,
        path
    ):

        self.step += 1

        key = matrix_key(state)

        # chống vòng lặp
        if key in path:
            return None

        # giới hạn độ sâu
        if len(path) > self.MAX_DEPTH:
            return None

        self.output.append(
            f"\nSTEP {self.step}\n"
        )

        self.output.append(
            f"Depth = {len(path)}\n\n"
        )

        self.output.append(
            board_to_string(state)
        )

        self.output.append(
            "\n------------------------\n"
        )

        if key == self.goal_key:
            return []

        new_path = path + [key]

        actions = [
            "UP",
            "LEFT",
            "DOWN",
            "RIGHT"
        ]

        for action in actions:

            successors = self.get_successors(
                state,
                action
            )

            if not successors:
                continue

            plan = self.and_search(
                successors,
                new_path
            )

            if plan is not None:

                return (
                    [action]
                    +
                    plan
                )

        return None

    def and_search(
        self,
        states,
        path
    ):

        plans = []

        for state in states:

            plan = self.or_search(
                state,
                path
            )

            if plan is None:
                return None

            plans.extend(plan)

        return plans

    def get_successors(
        self,
        state,
        action
    ):

        next_state = move(
            state,
            action
        )

        if next_state is None:
            return []

        return [
            next_state
        ]