import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText

import random
import threading

from algorithms.bfs import BFSAlgorithm
from algorithms.dfs import DFSAlgorithm
from algorithms.ids import IDSAlgorithm
from algorithms.greedy import GreedyAlgorithm
from algorithms.astar import AStarAlgorithm
from algorithms.local_beam import LocalBeamAlgorithm
from algorithms.ucs import UCSAlgorithm
from algorithms.hill_climbing import HillClimbingAlgorithm
from algorithms.idastar import IDAStarAlgorithm
from algorithms.andor import AndOrGraphAlgorithm

from utils.puzzle_utils import move, copy_state

import time

from utils.puzzle_utils import (
    is_solvable
)

def apply_path_animation(start, path):

    current = copy_state(start)

    update_board(current)

    def animate():

        for action in path:

            time.sleep(
                speed_var.get() / 1000
            )

            current_state = move(
                current,
                action
            )

            current[:] = current_state

            root.after(
                0,
                lambda s=copy_state(current):
                update_board(s)
            )

    threading.Thread(
        target=animate,
        daemon=True
    ).start()


root = tk.Tk()

root.title("8 Puzzle Solver")

root.geometry("1200x900")


# ==========================
# START
# ==========================

start_frame = tk.LabelFrame(
    root,
    text="Start"
)

start_frame.place(
    x=10,
    y=10,
    width=280,
    height=240
)

start_entries = []

for i in range(3):

    row = []

    for j in range(3):

        e = tk.Entry(
            start_frame,
            width=4,
            font=("Arial", 24),
            justify="center"
        )

        e.grid(
            row=i,
            column=j,
            padx=10,
            pady=10
        )

        row.append(e)

    start_entries.append(row)


# ==========================
# GOAL
# ==========================

goal_frame = tk.LabelFrame(
    root,
    text="Goal"
)

goal_frame.place(
    x=10,
    y=270,
    width=280,
    height=240
)

goal_entries = []

for i in range(3):

    row = []

    for j in range(3):

        e = tk.Entry(
            goal_frame,
            width=4,
            font=("Arial", 24),
            justify="center"
        )

        e.grid(
            row=i,
            column=j,
            padx=10,
            pady=10
        )

        row.append(e)

    goal_entries.append(row)


# ==========================
# OUTPUT
# ==========================

output = ScrolledText(
    root
)

output.place(
    x=310,
    y=10,
    width=820,
    height=380
)


# ==========================
# ALGORITHM
# ==========================

algorithm_box = ttk.Combobox(
    root,
    values=["BFS", "DFS", "IDS", "UCS", "Greedy", "A*", "IDA*", "Hill Climbing", "Local Beam", "AND-OR"]
)

algorithm_box.current(0)

algorithm_box.place(
    x=330,
    y=430,
    width=150
)


# ==========================
# ANIMATION
# ==========================

animation_frame = tk.LabelFrame(
    root,
    text="Animation"
)

animation_frame.place(
    x=310,
    y=500,
    width=820,
    height=350
)

cells = []

for i in range(3):

    row = []

    for j in range(3):

        label = tk.Label(
            animation_frame,
            width=4,
            height=2,
            font=("Arial", 22),
            relief="solid"
        )

        label.grid(
            row=i,
            column=j,
            padx=5,
            pady=5
        )

        row.append(label)

    cells.append(row)


# ==========================
# FUNCTIONS
# ==========================

def read_matrix(entries):

    matrix = []

    for i in range(3):

        row = []

        for j in range(3):

            value = entries[i][j].get()

            if value == "_":
                row.append(0)
            else:
                row.append(int(value))

        matrix.append(row)

    return matrix


def update_board(state):

    for i in range(3):

        for j in range(3):

            if state[i][j] == 0:
                cells[i][j]["text"] = ""
            else:
                cells[i][j]["text"] = str(
                    state[i][j]
                )


def random_fill(entries):

    nums = list(range(9))

    random.shuffle(nums)

    k = 0

    for i in range(3):
        for j in range(3):

            entries[i][j].delete(
                0,
                tk.END
            )

            value = nums[k]

            if value == 0:
                entries[i][j].insert(
                    0,
                    "_"
                )
            else:
                entries[i][j].insert(
                    0,
                    str(value)
                )

            k += 1


def run_search():

    start = read_matrix(
        start_entries
    )

    goal = read_matrix(
        goal_entries
    )

    if not is_solvable(start, goal):

        output.delete(
            "1.0",
            tk.END
        )

        output.insert(
            tk.END,
            "The given puzzle is unsolvable."
        )

        return

    algo_name = (
        algorithm_box.get()
    )

    match algo_name:
        case "BFS":
            algorithm = BFSAlgorithm()
        case "DFS":
            algorithm = DFSAlgorithm()
        case "IDS":
            algorithm = IDSAlgorithm()
        case "Greedy":
            algorithm = GreedyAlgorithm()
        case "A*":
            algorithm = AStarAlgorithm()
        case "Local Beam":
            algorithm = LocalBeamAlgorithm()
        case "UCS":
            algorithm = UCSAlgorithm()
        case "Hill Climbing":
            algorithm = HillClimbingAlgorithm()
        case "IDA*":
            algorithm = IDAStarAlgorithm()
        case "AND-OR":
            algorithm = AndOrGraphAlgorithm()


    output.delete(
        "1.0",
        tk.END
    )

    output.insert(
        tk.END,
        "Running...\n"
    )

    result = algorithm.solve(start, goal)

    output.delete(
        "1.0",
        tk.END
    )

    output.insert(
        tk.END,
        result.log
    )

    apply_path_animation(
        start,
        result.path
    )


def start_search():

    threading.Thread(
        target=run_search
    ).start()


# ==========================
# BUTTONS
# ==========================

start_btn = tk.Button(
    root,
    text="START",
    command=start_search
)

start_btn.place(
    x=550,
    y=425
)

random_start_btn = tk.Button(
    root,
    text="Random Start",
    command=lambda:
    random_fill(start_entries)
)

random_start_btn.place(
    x=620,
    y=425
)

random_goal_btn = tk.Button(
    root,
    text="Random Goal",
    command=lambda:
    random_fill(goal_entries)
)

random_goal_btn.place(
    x=740,
    y=425
)


#==============#
#SPEED CONTROL#
#==============#

speed_var = tk.IntVar(value=500)

speed_label = tk.Label(
    root,
    text="Animation Speed (ms)"
)

speed_label.place(
    x=900,
    y=420
)

speed_scale = tk.Scale(
    root,
    from_=100,
    to=2000,
    orient="horizontal",
    variable=speed_var,
    length=200
)

speed_scale.place(
    x=900,
    y=440
)


root.mainloop()

