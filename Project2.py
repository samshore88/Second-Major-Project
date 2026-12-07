levels = [1, 2, 3, 4, 5]
coins = [5, 8, 3, 10, 7]
enemies = [2, 4, 1, 5, 3]
power_ups = ["Mushroom", "Star", "Flower", "Mushroom", "Star"]

print("===== PLATFORM ADVENTURE =====")

for i in range(len(levels)):
    print(f"\nLevel {levels[i]}")
    print(f"Coins: {coins[i]}")
    print(f"Enemies: {enemies[i]}")
    print(f"Power-Up: {power_ups[i]}")

player_name = "Hero"
lives = 3
score = 0
total_coins = 0

print("\n===== PLAYER INFORMATION =====")
print(f"Player: {player_name}")
print(f"Lives: {lives}")
print(f"Score: {score}")
print(f"Total Coins: {total_coins}")

level_scores = []

for i in range(len(levels)):

    level_score = coins[i] * 10
    level_score = level_score - (enemies[i] * 5)

    if power_ups[i] == "Star":
        level_score = level_score + 25

    level_scores.append(level_score)

print("\n===== LEVEL SCORES =====")

for i in range(len(levels)):
    print(f"Level {levels[i]} Score: {level_scores[i]}")

actions = [0, 1, 0, 2, 1]
action_results = []

print("\n===== ADVENTURE ACTIONS =====")

for i in range(len(actions)):

    if actions[i] == 0:
        action = "Collect Coins"

    elif actions[i] == 1:
        action = "Fight Enemies"

    else:
        action = "Use Power-Up"

    action_results.append(action)

    print(f"Level {levels[i]}: {action}")

life_history = []

for i in range(len(levels)):

    if enemies[i] >= 4 and power_ups[i] != "Star":
        lives = lives - 1

    life_history.append(lives)

print("\n===== LIFE HISTORY =====")

for i in range(len(life_history)):
    print(f"After Level {levels[i]}: {life_history[i]} lives")

total_coins = sum(coins)

bonus_coin_levels = [coin for coin in coins if coin >= 7]

print("\n===== COIN COLLECTION =====")
print(f"Coins collected: {total_coins}")
print(f"Levels with 7 or more coins: {bonus_coin_levels}")

inventory = ["Mushroom", "Star", "Flower"]
used_powerups = ["Mushroom", "Star"]

for i in range(len(used_powerups)):
    inventory.pop(0)

print("\n===== POWER-UP INVENTORY =====")
print(f"Starting Inventory: {['Mushroom', 'Star', 'Flower']}")
print(f"Used Power-Ups: {used_powerups}")
print(f"Remaining Inventory: {inventory}")

total_coins = sum(coins)
most_coins = max(coins)
fewest_coins = min(coins)
average_coins = total_coins / len(coins)

total_enemies = sum(enemies)
most_enemies = max(enemies)

print("\n===== LEVEL ANALYSIS =====")
print(f"Total Coins: {total_coins}")
print(f"Most Coins in One Level: {most_coins}")
print(f"Fewest Coins in One Level: {fewest_coins}")
print(f"Average Coins per Level: {average_coins}")
print(f"Total Enemies: {total_enemies}")
print(f"Most Enemies in One Level: {most_enemies}")

high_scores = [score for score in level_scores if score >= 50]

print("\n===== HIGH SCORES =====")
print(f"Scores of 50 or Higher: {high_scores}")

score_history = []
running_score = 0

for i in range(len(level_scores)):

    running_score = running_score + level_scores[i]
    score_history.append(running_score)

score = running_score

print("\n===== SCORE HISTORY =====")

for i in range(len(score_history)):
    print(f"After Level {levels[i]}: {score_history[i]}")

print(f"\nFirst Two Scores: {score_history[:2]}")
print(f"Last Two Scores: {score_history[-2:]}")

print("\n===== FINAL STATUS =====")

if lives == 0:
    status = "Game Over"

elif score >= 250:
    status = "Adventure Champion"

elif score >= 150:
    status = "Great Adventure"

else:
    status = "Keep Practicing"

print(status)

print("\n===== ADVENTURE RANKING =====")
print(f"Final Score: {score}")
print(f"Final Lives: {lives}")