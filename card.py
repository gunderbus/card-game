import math


def split_line():
    print("\n" + "=" * 20 + "\n")


class Card:
    def __init__(self, name: str, rarity: int, desc: str):
        self.name = name
        self.rarity = rarity
        self.desc = desc
        self.level = 1
        self.exp = 0.0

        # Scaling constants
        self.base_threshold = 10  # Starting EXP needed
        self.e = 2.718

        # Map rarity integers to strings
        rarity_map = {1: "Common", 2: "Uncommon", 3: "Rare", 4: "Epic", 5: "Legendary"}
        self.rarity_str = rarity_map.get(rarity, "Unknown")
        print(f"Created card {self.name} successfully.")

    def get_data(self):
        split_line()
        print(f"Card Name: {self.name}")
        print(f"Rarity:    {self.rarity_str}")
        print(f"Level:     {self.level}")
        print(f"Current EXP: {round(self.exp, 2)}")
        split_line()
        print(f"Description: {self.desc}")
        split_line()

    def level_up(self, added_exp: float):
        self.exp += added_exp

        # Calculate threshold based on current level
        # Example formula: 10 * (e ^ level)
        threshold = self.base_threshold * (self.e**self.level)

        while self.exp >= threshold:
            self.exp -= threshold
            self.level += 1
            print(f"✨ Level Up! {self.name} reached Level {self.level}!")

            # Recalculate threshold for the next level
            threshold = self.base_threshold * (self.e**self.level)
