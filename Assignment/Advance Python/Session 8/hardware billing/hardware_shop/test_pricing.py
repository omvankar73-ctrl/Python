import hardware_shop.pricing as pricing
print("GST Amount:", pricing.gst_amount(1000))
print("Boxes Needed:", pricing.boxes_needed(120, 50))
print("Rounded Amount:", pricing.round_down_to_five(1237))