from algorithms.search_algorithm import SearchAlgorithm
from models.node import Node
from models.search_result import SearchResult

from utils.puzzle_utils import (
    move,
    get_path,
    matrix_key,
    matrix_to_string
)


class IDSAlgorithm(SearchAlgorithm):

    def solve(self, start, goal):

        max_depth = 50

        output = []

        total_steps = 0

        for depth_limit in range(max_depth + 1):

            output.append(
                f"\n===== DEPTH LIMIT {depth_limit} =====\n"
            )

            result = self.depth_limited_search(
                start,
                goal,
                depth_limit,
                output,
                total_steps
            )

            total_steps = result["steps"]

            if result["goal"] is not None:

                goal_node = result["goal"]

                path = get_path(goal_node)

                output.append(
                    "\nGOAL FOUND!\n"
                )

                output.append(
                    f"Path: {path}\n"
                )

                output.append(
                    f"Cost: {goal_node.depth}\n"
                )

                output.append(
                    f"Total Step: {total_steps}\n"
                )

                return SearchResult(
                    "".join(output),
                    path
                )

        return SearchResult(
            "NO SOLUTION",
            []
        )

    # ====================================

    def depth_limited_search(
        self,
        start,
        goal,
        limit,
        output,
        total_steps
    ):

        frontier = []

        explored = set()

        frontier.append(
            Node(start)
        )

        while frontier:

            current = frontier.pop()

            total_steps += 1

            output.append(
                    f"STEP {total_steps}\n"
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
                f"Limit = {limit}\n"
            )

            output.append(
                "------------------\n"
            )

            if current.state == goal:

                return {
                    "goal": current,
                    "steps": total_steps
                }

            explored.add(
                matrix_key(
                    current.state
                )
            )

            if current.depth >= limit:
                continue

            # Push ngược để khi pop ra sẽ là:
            # UP -> LEFT -> DOWN -> RIGHT

            actions = [
                "RIGHT",
                "DOWN",
                "LEFT",
                "UP"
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

                frontier.append(
                    Node(
                        new_state,
                        current,
                        action,
                        current.depth + 1
                    )
                )

        return {
            "goal": None,
            "steps": total_steps
        }