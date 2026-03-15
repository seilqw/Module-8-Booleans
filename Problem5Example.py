# Seil Tekinaeva
# 03/14/2026
# Problem 5
# This program checks if the character can do the task
# based on items and debuff

class Character:
    def __init__(self, nickname, weapons, weaknesses):
        self.nickname = nickname
        self.weapons = weapons
        self.weaknesses = weaknesses


player1 = Character("Dragon Slayer",
                    ["pan", "paper", "idea", "rope", "groceries"],
                    ["slow"])


def check_task(task_name, needed_items, bad_debuff):
    print("\nTask:", task_name)

    for item in needed_items:
        if item not in player1.weapons:
            print("The character cannot perform this task.")
            print("Missing:", item)
            return

    if bad_debuff in player1.weaknesses:
        print("The character cannot perform this task.")
        print("Forbidden debuff:", bad_debuff)
    else:
        print("The character can perform this task.")


check_task("Climb a mountain", ["rope", "coat", "first aid kit"], "slow")
check_task("Cook a meal", ["pan", "groceries"], "small")
check_task("Write a book", ["pen", "paper", "idea"], "confusion")
