import sys
import time


# Ask user for work and rest time and rounds.
work_seconds = int(input("Work Time:"))
rest_seconds = int(input("Rest Time:"))
rounds = int(input("Rounds: "))

# error check & parse later ^^^
start_status = input("Type Start to Start")
if start_status.lower().strip():
    ...



def countdown(rest_seconds, work_seconds, phase, current_round, total_rounds):
    # if phase = "work"
    while work_seconds > 0:
        work_mins, work_rem_seconds = divmod(work_seconds, 60)
        timer_display = f"{work_mins:02d}:{work_rem_seconds:02d}"
        print(f"/rRound {current_round}/{total_rounds} | {phase} | {timer_display}", end="", flush=True)
        time.sleep(1)
        work_seconds -= 1
    while rest_seconds > 0:
        rest_mins, rest_rem_seconds = divmod(rest_seconds, 60)
        timer_display = f"{rest_mins:02d}:{rest_rem_seconds:02d}"
        print(f"/rRound {current_round}/{total_rounds} | {}")




