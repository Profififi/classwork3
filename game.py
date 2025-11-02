import random

# Базовый класс для персонажа
class Character:
    def __init__(self, name, hp, attack, defense):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.defense = defense

    def receive_damage(self, dmg):
        actual_dmg = max(0, dmg - self.defense)
        self.hp -= actual_dmg
        print(f"{self.name} получает {actual_dmg} урона! (hp = {self.hp})")

    def is_alive(self):
        return self.hp > 0

# Класс Рыцарь
class Knight(Character):
    def heal(self):
        self.hp += 15
        print(f"{self.name} лечится! (hp = {self.hp})")

    def power_attack(self):
        dmg = self.attack + 10
        print(f"{self.name} делает мощную атаку! (урон = {dmg})")
        return dmg

# Класс Дракон
class Dragon(Character):
    def fire_breath(self):
        print(f"{self.name} использует Огненное дыхание!")
        return self.attack + 12

    def tail_whip(self):
        print(f"{self.name} бьет хвостом!")
        return self.attack

# Игра
def play_game():
    knight = Knight("Рыцарь", hp=60, attack=15, defense=5)
    dragon = Dragon("Дракон", hp=70, attack=17, defense=3)

    turn = 0

    print("Игра началась! Вы - рыцарь, ваш противник - дракон.")

    while knight.is_alive() and dragon.is_alive():
        turn += 1
        print(f"\n--- Ход {turn} ---")
        print(f"Ваш hp: {knight.hp}, hp дракона: {dragon.hp}")

        # Выбор действия игрока
        print("Выберите действие:\n1 - Атака\n2 - Лечение\n3 - Сильная атака")
        player_choise = input("Ваш выбор: ")

        if player_choise == '1':
            dmg = knight.attack
            print("Вы атаковали дракона!")
        elif player_choise == '2':
            knight.heal()
            dmg = 0
        elif player_choise == '3':
            dmg = knight.power_attack()
        else:
            print("Неверный выбор, пропуск хода.")
            dmg = 0

        # Получение урона драконом
        if dmg > 0:
            dragon.receive_damage(dmg)

        # Действие дракона (рандом)
        if dragon.is_alive():
            move = random.choice(['fire_breath', 'tail_whip'])
            if move == 'fire_breath':
                dmg_dragon = dragon.fire_breath()
            else:
                dmg_dragon = dragon.tail_whip()
            knight.receive_damage(dmg_dragon)

    # Концовки
    if knight.is_alive():
        if knight.hp > 30:
            print("Вы победили дракона и спасли деревню! (лучшая концовка)")
        elif knight.hp > 0:
            print("Вы победили, но тяжело ранены... (нейтральная концовка)")
        else:
            print("Вы пали, но сразили дракона ценой жизни. (трагическая концовка)")
    else:
        print("Дракон победил! (плохая концовка)")

if __name__ == '__main__':
    play_game()
