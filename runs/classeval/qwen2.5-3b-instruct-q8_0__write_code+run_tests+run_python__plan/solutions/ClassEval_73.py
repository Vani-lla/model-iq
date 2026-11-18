class RPGCharacter:
    def __init__(self, name, hp, attack_power, defense, level=1):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power
        self.defense = defense
        self.level = level
        self.exp = 0

    def is_alive(self):
        return self.hp > 0

    def attack(self, other_character):
        damage = max(0, self.attack_power - other_character.defense)
        other_character.hp -= damage
        return other_character.hp

    def heal(self):
        self.hp = min(self.hp + 10, 100)
        return self.hp

    def gain_exp(self, amount):
        self.exp += amount
        while self.exp >= 100 * self.level:
            self.exp -= 100 * self.level
            self.level += 1

    def level_up(self):
        hp_increase = 20
        attack_increase = 5
        defense_increase = 5
        self.hp += hp_increase
        self.attack_power += attack_increase
        self.defense += defense_increase
        self.exp = 0
        return self.level, self.hp, self.attack_power, self.defense