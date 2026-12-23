import sys
import time

def main():
    # Ask user for work and rest time and rounds.
    work_seconds = int(input("Work Time:").strip())
    rest_seconds = int(input("Rest Time:").strip())
    rounds = int(input("Rounds: "))
    start_delay_check = int(input("Start Delay? (type 1 if yes; 2 if no)").strip())
    print()
    # error check & parse later ^^^
    if start_delay_check == 1:
        start_delay()

    phase_current = "work"
    countdown(rest_seconds, work_seconds, phase_current, 1, rounds)


def countdown(rest_seconds, work_seconds, phase, current_round, total_rounds):
    re_work_seconds = work_seconds
    re_rest_seconds = rest_seconds
    while current_round <= total_rounds:
        if phase=="work":
            while work_seconds > 0:
                work_mins, work_rem_seconds = divmod(work_seconds, 60)
                timer_display = f"{work_mins:02d}:{work_rem_seconds:02d}"
                print(f"\rRound {current_round}/{total_rounds} | {phase} | {timer_display}", end="", flush=True)
                time.sleep(1)
                work_seconds -= 1
            phase = "rest"
        if phase == "rest":
            while rest_seconds > 0:
                if current_round == total_rounds:
                    break
                rest_mins, rest_rem_seconds = divmod(rest_seconds, 60)
                timer_display = f"{rest_mins:02d}:{rest_rem_seconds:02d}"
                print(f"\rRound {current_round}/{total_rounds} | {phase} | {timer_display}", end="",flush=True)
                time.sleep(1)
                rest_seconds -= 1
            phase = "work"
            current_round += 1
            work_seconds = re_work_seconds
            rest_seconds = re_rest_seconds
    print("\nWorkout Complete!")

def start_delay():
    seconds = 5
    
    while seconds > 0:
        print(f"\rGet Ready | 00:0{seconds}", end="", flush = True)
        time.sleep(1)
        seconds -= 1



if __name__ == "__main__":
    main()
