class OutOfStockError(Exception):
    pass
hardware_stock = {
    "Cement": {"quantity": 50, "price": 350},
    "Paint": {"quantity": 30, "price": 450},
    "Nails": {"quantity": 100, "price": 120},
    "Screws": {"quantity": 80, "price": 150},
    "Hammer": {"quantity": 25, "price": 250},
    "Drill": {"quantity": 15, "price": 1200},
    "Pipe": {"quantity": 40, "price": 300},
    "Wire": {"quantity": 60, "price": 500}
}
# Check available stock
def check_stock(item):
    if item not in hardware_stock:
        raise OutOfStockError("Item not found in hardware shop")
    return hardware_stock[item]["quantity"]

def reduce_stock(item, qty):
    if item not in hardware_stock:
        raise OutOfStockError("Item not found in hardware shop")
    if qty > hardware_stock[item]["quantity"]:
        raise OutOfStockError("Not enough stock available")
    hardware_stock[item]["quantity"] -= qty
    return hardware_stock[item]["quantity"]