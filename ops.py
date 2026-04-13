my_stats = {"hp" : 80, "mp" : 40, "gold" : 120}



def get_stats(stats, key):
    try:
        return stats[key]
    except KeyError:
        return my_stats[key]

print(get_stats(my_stats, "hp"))
print(get_stats(my_stats, "mp"))
print(get_stats(my_stats, "gold"))


def heal_hero(hero_hp, heal_amount):
    try:
        heal_amount = int(heal_amount)
        new_hp = hero_hp + heal_amount
    except ValueError:
        print("invalid heal amount.")
    else:
        print(f"Healed HP: {new_hp}")
    finally:
            print("Healing attempt over.")

heal_hero(25, 10)
heal_hero(20, "max")

weapons = ["dagger", "sword", "staff", "bow"]
weapon_lengths = [len(w) for w in weapons]
print(weapon_lengths)


# TODO #6: 2
damage = [15, 22, 8, 30, 11]
double_damage = [2 * d for d in damage]
print(double_damage)

party = [
    {"name": "Aria",  "level": 15},
    {"name": "Brom",  "level": 7},
    {"name": "Caela", "level": 22},
    {"name": "Dex",   "level": 3},
]

odd_levels = [h["name"] for h in party if h["level"] % 2 != 0]
print(odd_levels)



