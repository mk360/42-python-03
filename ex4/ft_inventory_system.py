import sys

inventory: dict[str, int] = dict()


def parse_item(item: str) -> tuple[str, int]:
    item_name = item[:item.index(":")]
    item_count = item[item.index(":") + 1:]
    if int(item_count) == 0 or item_name == "":
        raise NameError
    else:
        return (item_name, int(item_count))


def parse_inventory() -> int:
    total_items = 0
    inventory_set = set[str]()
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        try:
            item, nb = parse_item(arg)
            if inventory_set & set(item):
                print(f"Redundant item {item}, discarding")
            else:
                inventory_set = inventory_set | set(item)
                inventory[item] = nb
                total_items += nb
        except ValueError as e:
            print(f"Quantity error: {e}")
        except NameError:
            print(f"Error: invalid parameter {arg}")
        i += 1
    return total_items


if __name__ == "__main__":
    total_items = parse_inventory()
    print(inventory)
    print(f"Total different items: {len(inventory)}")
    print(f"Total item count: {total_items}")
    max_item = ""
    max_count = 0
    if len(inventory):
        min_item = list(inventory)[0]
        min_count = inventory[min_item]
        for item in inventory:
            percentage = inventory[item] / total_items * 100
            print(f"Item {item} represents {percentage}%")
            if inventory[item] > max_count:
                max_item = item
                max_count = inventory[item]
            if inventory[item] < min_count:
                min_item = item
                min_count = inventory[item]

        print(f"Total different items: {len(inventory)}")
        print(f"Total item count: {total_items}")
        print(f"Max item: {max_item} with {max_count}")
        print(f"Min item: {min_item} with {min_count}")
        inventory["potion"] = 4
        print("Updated inventory:")
        print(inventory)
