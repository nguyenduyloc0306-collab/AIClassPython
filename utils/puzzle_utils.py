from copy import deepcopy


def copy_state(state):

    return deepcopy(state)


def matrix_key(state):

    return tuple(
        tuple(row)
        for row in state
    )


def matrix_to_string(state):

    text = ""

    for row in state:

        for value in row:

            if value == 0:
                text += "_ "
            else:
                text += str(value) + " "

        text += "\n"

    return text


def find_blank(state):

    for i in range(3):
        for j in range(3):

            if state[i][j] == 0:
                return i, j


def move(state, direction):

    new_state = copy_state(state)

    x, y = find_blank(new_state)

    moves = {
        "UP": (-1, 0),
        "LEFT": (0, -1),
        "DOWN": (1, 0),
        "RIGHT": (0, 1)
    }

    dx, dy = moves[direction]

    nx = x + dx
    ny = y + dy

    if nx < 0 or nx >= 3:
        return None

    if ny < 0 or ny >= 3:
        return None

    new_state[x][y], new_state[nx][ny] = \
        new_state[nx][ny], new_state[x][y]

    return new_state


def get_path(node):

    path = []

    while node.parent:

        path.append(node.action)

        node = node.parent

    path.reverse()

    return path

def inversion_count(state):

    arr = []

    for row in state:
        for value in row:

            if value != 0:
                arr.append(value)

    inv = 0

    for i in range(len(arr)):

        for j in range(i + 1, len(arr)):

            if arr[i] > arr[j]:
                inv += 1

    return inv


def is_solvable(start, goal):

    start_inv = inversion_count(start)

    goal_inv = inversion_count(goal)

    return (
        start_inv % 2
        ==
        goal_inv % 2
    )

def board_to_string(state):

    text = ""

    for row in state:

        for value in row:

            if value == 0:
                text += "_ "
            else:
                text += str(value) + " "

        text += "\n"

    return text