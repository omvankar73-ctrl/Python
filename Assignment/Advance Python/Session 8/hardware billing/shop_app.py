import hardware_shop.pricing as pricing
from hardware_shop.stock import reduce_stock, OutOfStockError
from hardware_shop import new_bill_number
def generate_bill(customer, item, boxes, price):

    print("\n================================")
    print("       HARDWARE SHOP BILL")
    print("================================")

    print("Customer:", customer)
    print("Bill Number:", new_bill_number())

    try:
        remaining = reduce_stock(item, boxes)
        amount = boxes * price
        gst = pricing.gst_amount(amount)
        # Calculate total
        total = amount + gst
        final_total = pricing.round_down_to_five(total)
        print("Item:", item)
        print("Boxes:", boxes)
        print("Price per Box: ₹", price)
        print("Amount: ₹", amount)
        print("GST (18%): ₹", gst)
        print("Final Total: ₹", final_total)
        print("Remaining Stock:", remaining)
        print("================================")
    except OutOfStockError as e:
        print("Item:", item)
        print("Requested Boxes:", boxes)
        print("Billing Failed:", e)
        print("================================")
generate_bill("Rahul Patel", "Cement", 5, 350)
generate_bill("Meera Shah", "Paint", 3, 450)
generate_bill("Aarav Mehta", "Drill", 100, 1200)