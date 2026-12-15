import random

achievements = {
    "First Blood",
    "Dragonslayer",
    "Pack Rat",
    "Master Locksmith",
    "Pacifist",
    "Silver Tongue",
    "Treasure Hunter",
    "Alchemist",
    "Master Smith",
    "Globetrotter",
    "Cartographer",
    "Level Up",
    "Seasoned Adventurer",
    "Living Legend",
    "Bookworm",
    "Angler",
    "The Big One",
    "Merchant Prince",
    "Penniless",
    "Haggler",
    "Untouchable",
    "Glass Cannon",
    "Overkill",
    "Critical Thinker",
    "Shadow Walker",
    "Assassin",
    "Archmage",
    "Pyromaniac",
    "Frostbite",
    "Storm Caller",
    "Necromancer",
    "Beast Tamer",
    "Saddle Up",
    "Stable Master",
    "Homeowner",
    "Landlord",
    "Married Life",
    "Party of Four",
    "Loyal Companions",
    "Heartbreaker",
    "Betrayal",
    "Faction Hero",
    "Diplomat",
    "Wanted",
    "Jailbird",
    "Clean Record",
    "Grave Robber",
    "Dungeon Delver",
    "Spelunker",
    "Monster Hunter",
    "Collector",
    "Fashionista",
    "Naked and Afraid",
    "Scrooge",
    "Hoarder",
    "Gourmet",
    "Botanist",
    "Lumberjack",
    "Miner 49er",
    "Enchanter",
    "Soul Bound",
    "Lucky Seven",
    "Card Shark",
    "Barfly",
    "Drunken Master",
    "Bard's Tale",
    "Speedrunner",
    "Completionist",
    "Side Tracked",
    "Errand Runner",
    "Ironman",
    "Death Wish",
    "Back From the Dead",
    "Medic",
    "Tank",
    "Second Chances",
    "Jack of All Trades",
    "Specialist",
    "Ancient Tongues",
    "Puzzle Master",
    "Riddle Me This",
    "Mimic Surprise",
    "Kill It With Fire",
    "Rat Catcher",
    "Kingmaker",
    "Regicide",
    "Godslayer",
    "Divine Favor",
    "Heretic",
    "Ferryman's Fee",
    "Time Traveler",
    "Portal Hopper",
    "Sailor",
    "Pirate King",
    "Skyward",
    "Into the Abyss",
    "Night Owl",
    "Weatherproof",
    "Cursed",
    "The End?",
}

achievements_list = list(achievements)


def get_achievements(count: int) -> set[str]:
    player_achievements = set[str]()
    current = 0
    while current < count:
        rand = random.randrange(0, len(achievements))
        ach = achievements_list[rand]
        if len(player_achievements & set(ach)) == 0:
            player_achievements.add(ach)
            current += 1
    return player_achievements


def print_common_achievements(players: dict[str, set[str]]) -> None:
    common_achievements = set[str](achievements_list)

    for key in players:
        common_achievements &= players[key]
    print(f"Common achievements: {common_achievements}")
    # print("achievement list:")
    # for key in players:
    #     print(players[key])
    print("")


def get_unique_achievements(players: dict[str, set[str]], player: str) -> None:
    unique = players[player]
    for key in players:
        if key != player:
            unique -= players[key]
    print(f"Unique achievements for {player}: ", end="")
    print(unique)
    print("")


def get_missing(players: dict[str, set[str]], player: str) -> None:
    missing = achievements - players[player]
    print(f"Missing achievements for {player}: ", end="")
    print(missing)
    print("")


if __name__ == "__main__":
    alice = get_achievements(40)
    bob = get_achievements(40)
    samir = get_achievements(40)
    players = {
        "Alice": alice,
        "Bob": bob,
        "Samir": samir
    }
    print_common_achievements(players)
    get_unique_achievements(players, "Alice")
    get_unique_achievements(players, "Bob")
    get_unique_achievements(players, "Samir")
    get_missing(players, "Alice")
    get_missing(players, "Bob")
    get_missing(players, "Samir")
