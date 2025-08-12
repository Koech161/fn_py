def calculate_discount(price, discount_percentage):
    
    if not isinstance(price, (int, float)) or not isinstance(discount_percentage, (int, float)):
        raise ValueError("Price and discount percentage must be numbers.")
    if discount_percentage > 20:
        final_price = price * (100 - discount_percentage) / 100
        return final_price
    else:
        return price
    
price = int(input("Enter the original price: "))
discount_percentage = int(input("Enter the discount percentage: "))
final_price = calculate_discount(price, discount_percentage)

print(final_price)    