def add_item(item, bag=None):
    if bag is None:
        bag = []
    bag.append(item)
    return bag

print(add_item("apple"))
print(add_item("bread"))
print(add_item("milk"))
