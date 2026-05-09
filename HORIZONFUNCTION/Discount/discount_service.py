def calculate_discounted_price(item_name, price, promo_code):
    if price < 0:
        raise ValueError("Price cannot be negative")
   
    if promo_code == "SAVE10":
        discount = 0.10
    elif promo_code == "HALFOFF":
        discount = 0.50
    else:
        discount = 0.0
       
    discounted_price = price * (1 - discount)
    return round(discounted_price, 2)
