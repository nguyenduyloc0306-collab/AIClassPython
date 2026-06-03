from algorithms.search_algorithm import SearchAlgorithm
from models.node import Node
from models.search_result import SearchResult

from utils.puzzle_utils import (
    move,
    get_path,
    matrix_key,
    matrix_to_string
)


class DFSAlgorithm(SearchAlgorithm):

    def solve(self, start, goal):

        output = []

        frontier = []

        explored = set()

        frontier.append(
            Node(start)
        )

        step = 0

        while frontier:

            current = frontier.pop()

            step += 1

            if step % 100 == 0:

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
                    f"Frontier Size = {len(frontier)}\n"
                )

                output.append(
                    f"Explored Size = {len(explored)}\n"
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

            # Push ngược để pop ra theo:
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

                found = False

                for node in frontier:

                    if matrix_key(
                        node.state
                    ) == key:

                        found = True
                        break

                if found:
                    continue

                frontier.append(
                    Node(
                        new_state,
                        current,
                        action,
                        current.depth + 1
                    )
                )

        return SearchResult(
            "NO SOLUTION",
            []
        )