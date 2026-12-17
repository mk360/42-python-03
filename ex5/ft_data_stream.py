import random
import typing

names = [
    "Shadowheart",
    "Gale",
    "Astarion",
    "Wyll",
    "Minthara",
    "Karlach",
    "Lae'zel"
]

actions = [
    "Attack",
    "Parry",
    "Cast Spell",
    "Dodge",
    "Sneak",
    "Use Item",
    "Pick Lock",
    "Persuade",
    "Flee",
    "Rest"
]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        name = names[random.randrange(0, len(names))]
        action = actions[random.randrange(0, len(actions))]
        yield (name, action)


if __name__ == "__main__":
    generator = gen_event()
    print("=== Game Data Stream Processor ===")
    for i in range(0, 1000):
        next_event = next(generator)
        print(f"Event #{i}: {next_event[0]} used {next_event[1]}")
    event_list: list[tuple[str, str]] = []
    for i in range(0, 10):
        event_list.append(next(gen_event()))
    for i in range(0, 10):
        next_event = event_list[random.randrange(0, len(event_list))]
        event_list.remove(next_event)
        print(next_event)
