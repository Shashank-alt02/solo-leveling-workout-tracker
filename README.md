# Solo Leveling Workout Tracker

A Python-based 30-day workout tracker inspired by Solo Leveling's progression system. Level up like Sung Jinwoo by completing daily workouts and watch your stats grow!

## Features

- **30-Day Training Programs**: Structured workout plans with progressive difficulty
- **XP and Leveling System**: Earn experience points for each completed workout
- **Rank Progression**: Start at E-Rank and climb to S-Rank (E → D → C → B → A → S)
- **Streak Tracking**: Monitor your consecutive workout days
- **Difficulty Scaling**: Workouts get harder as you progress through the 30 days
- **Quest Completion**: Each day is a quest with notes and completion tracking

## How It Works

The system is built around these core mechanics:

1. **Users**: Hunters (you) who track their training
2. **Programs**: 30-day workout plans with defined difficulty curves
3. **Workouts**: Daily training sessions (Day 1-30)
4. **XP Rewards**: Earn 20 × difficulty XP per completed workout
5. **Level Ups**: Every 100 XP per level threshold triggers a level up
6. **Rank System**: Automatic rank upgrades based on level milestones

## Getting Started

### Prerequisites

- Python 3.7 or higher
- No external dependencies required (uses only Python standard library)

### Installation

1. Clone this repository:
```bash
git clone https://github.com/Shashank-alt02/solo-leveling-workout-tracker.git
cd solo-leveling-workout-tracker
```

2. Run the program:
```bash
python workout_tracker.py
```

## Usage Example

```python
# Create your hunter profile
user = User(user_id=1, name="Jinwoo")

# Start a 30-day training program
beginner_program = create_sample_program(program_id=101, name="E-Rank 30-Day Training")
user.start_program(beginner_program)

# Complete daily workouts
user.complete_day(1, notes="Felt easy.")
user.complete_day(2, notes="Getting warmed up.")
user.complete_day(3, notes="Slightly harder.")

# Check your progress
summary = user.get_summary()
print(f"Level: {summary['level']}")
print(f"Rank: {summary['rank']}")
print(f"XP: {summary['xp']}")
print(f"Streak: {summary['streak']} days")
```

## Rank Progression System

| Level Range | Rank |
|-------------|------|
| 1-4         | E    |
| 5-9         | D    |
| 10-14       | C    |
| 15-19       | B    |
| 20-24       | A    |
| 25+         | S    |

## Difficulty Scaling

The 30-day program automatically scales difficulty:
- Days 1-6: Difficulty 1 (20 XP per day)
- Days 7-12: Difficulty 2 (40 XP per day)
- Days 13-18: Difficulty 3 (60 XP per day)
- Days 19-24: Difficulty 4 (80 XP per day)
- Days 25-30: Difficulty 5 (100 XP per day)

## Project Structure

- `workout_tracker.py`: Complete implementation with data models and logic
- Data models include: `Workout`, `Program`, `WorkoutLog`, `LevelProgress`, `User`

## Future Enhancements

Possible additions:
- GUI interface with dungeon-style progress map
- Database persistence (SQLite/PostgreSQL)
- Multiple workout program templates
- Achievement system and badges
- REST API for mobile app integration
- Social features (friend rankings, challenges)

## Inspiration

Inspired by the manhwa/anime "Solo Leveling" where the protagonist Sung Jinwoo gains a unique system that allows him to level up endlessly through completing quests and defeating monsters.

## License

MIT License - feel free to use this for your own fitness journey!

## Acknowledgments

- Solo Leveling by Chugong
- Built with Python's `dataclasses` and standard library
