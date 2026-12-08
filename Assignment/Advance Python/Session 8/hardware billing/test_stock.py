import hardware_shop.stock as stock
print("Cement Stock:", stock.check_stock("Cement"))
remaining = stock.reduce_stock("Cement", 10)
print("Remaining Cement Stock:", remaining)
try:
    stock.reduce_stock("Drill", 100)
except stock.OutOfStockError as e:
    print("Error:", e)