sports = [
    ("1", "Football", "Team Sport"),
    ("2", "Basketball", "Team Sport"),
    ("3", "Tennis", "Individual Sport"),
    ("4", "Badminton", "Individual Sport"),
    ("5", "Volleyball", "Team Sport")
]

section_name = input("Enter the class section name: ")
coordinator_name = input("Enter the sports coordinator's name: ")

print("\nSports Events List:")
for num, sport, category in sports:
    print(f"{num}. {sport} ({category})")

games = []
for i in range(1, 5):
    sport_num = input(f"\nEnter sport number for game {i} (1-5) or 0 to skip: ")
    if sport_num == '0':
        continue
    if sport_num not in [s[0] for s in sports]:
        print("Invalid sport number, skipping this entry.")
        continue
    opponent = input("Enter opposing section name: ")
    result = input("Enter game result (W for win, L for loss): ").upper()
    if result not in ['W', 'L']:
        print("Invalid result, skipping this entry.")
        continue
    points = 3 if result == 'W' else 0
    sport_name = next(s[1] for s in sports if s[0] == sport_num)
    category = next(s[2] for s in sports if s[0] == sport_num)
    games.append((sport_name, category, opponent, result, points))

total_points = sum(g[4] for g in games)

if total_points >= 9:
    standing = "GOLD CONTENDER"
elif total_points >= 6:
    standing = "SILVER PUSH"
else:
    standing = "KEEP FIGHTING!"

print("\nGame Results Board")
print(f"Section: {section_name}")
print(f"Coordinator: {coordinator_name}")
print("-" * 70)
print(f"{'No.':<4} {'Sport':<12} {'Category':<15} {'Opponent':<15} {'Result':<7} {'Points':<6}")
print("-" * 70)
for idx, (sport_name, category, opponent, result, points) in enumerate(games, 1):
    print(f"{idx:<4} {sport_name:<12} {category:<15} {opponent:<15} {result:<7} {points:<6}")
print("-" * 70)
print(f"Total Points: {total_points}")
print(f"Section Standing: {standing}")
