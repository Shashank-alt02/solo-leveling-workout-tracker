from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import List, Dict, Optional

# ---- Data Models ----

@dataclass
class Workout:
    day_number: int  # 1..30
    name: str
    description: str
    difficulty: int  # 1..5

@dataclass
class Program:
    program_id: int
    name: str
    rank_required: str  # "E", "D", "C", ...
    workouts: List[Workout]

@dataclass
class WorkoutLog:
    day_number: int
    done_on: date
    completed: bool
    notes: str = ""

@dataclass
class LevelProgress:
    level: int = 1
    xp: int = 0
    rank: str = "E"  # E, D, C, B, A, S

    def add_xp(self, amount: int):
        self.xp += amount
        self._check_level_up()

    def _check_level_up(self):
        # Simple XP curve: every 100 XP = +1 level
        while self.xp >= self.level * 100:
            self.xp -= self.level * 100
            self.level += 1
            self._update_rank()

    def _update_rank(self):
        if self.level < 5:
            self.rank = "E"
        elif self.level < 10:
            self.rank = "D"
        elif self.level < 15:
            self.rank = "C"
        elif self.level < 20:
            self.rank = "B"
        elif self.level < 25:
            self.rank = "A"
        else:
            self.rank = "S"

@dataclass
class User:
    user_id: int
    name: str
    progress: LevelProgress = field(default_factory=LevelProgress)
    active_program: Optional[Program] = None
    logs: Dict[int, WorkoutLog] = field(default_factory=dict)  # key = day_number

    def start_program(self, program: Program):
        self.active_program = program
        self.logs.clear()

    def complete_day(self, day_number: int, notes: str = ""):
        if self.active_program is None:
            raise ValueError("No active program selected.")

        # Find the workout for that day
        workout = next(
            (w for w in self.active_program.workouts if w.day_number == day_number),
            None
        )
        if workout is None:
            raise ValueError(f"No workout defined for day {day_number}.")

        # XP reward can depend on difficulty
        xp_reward = 20 * workout.difficulty
        self.progress.add_xp(xp_reward)
        self.logs[day_number] = WorkoutLog(
            day_number=day_number,
            done_on=date.today(),
            completed=True,
            notes=notes
        )

    def get_streak(self) -> int:
        """Return current completion streak (consecutive days)."""
        if not self.logs:
            return 0
        completed_days = sorted(self.logs.keys())
        streak = 1
        for i in range(len(completed_days) - 1, 0, -1):
            if completed_days[i] - completed_days[i - 1] == 1:
                streak += 1
            else:
                break
        return streak

    def get_summary(self) -> dict:
        completed_days = len(self.logs)
        return {
            "name": self.name,
            "level": self.progress.level,
            "xp": self.progress.xp,
            "rank": self.progress.rank,
            "completed_days": completed_days,
            "streak": self.get_streak()
        }

# ---- Helper to create a sample 30-day program ----

def create_sample_program(program_id: int, name: str, rank_required: str = "E") -> Program:
    workouts = []
    for day in range(1, 31):
        difficulty = 1 + (day - 1) // 6  # increases every 6 days
        workouts.append(
            Workout(
                day_number=day,
                name=f"Day {day} Training",
                description=f"Solo training routine for day {day}.",
                difficulty=min(difficulty, 5)
            )
        )
    return Program(program_id=program_id, name=name, rank_required=rank_required, workouts=workouts)

# ---- Example usage (CLI demo) ----

if __name__ == "__main__":
    # Create user and program
    user = User(user_id=1, name="Jinwoo")
    beginner_program = create_sample_program(program_id=101, name="E-Rank 30-Day Training")
    user.start_program(beginner_program)

    # Simulate completing first 3 days
    user.complete_day(1, notes="Felt easy.")
    user.complete_day(2, notes="Getting warmed up.")
    user.complete_day(3, notes="Slightly harder.")

    # Show summary
    summary = user.get_summary()
    print("User summary:")
    for k, v in summary.items():
        print(f"{k}: {v}")
