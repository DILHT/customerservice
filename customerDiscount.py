
def calculate_discount(price,discount_percent):
    """
    Calculates the final price of an item after a discount has been applied.

    Parameters
    ----------
    price : float
        The price of the item before the discount is applied.
    discount_percent : float
        The percentage of the discount as a decimal.

    Returns
    -------
    float
        The final price of the item after the discount is applied.

    Notes
    -----
    If the discount percentage is greater than or equal to 20, the discount is applied.
    Otherwise, the original price is returned.
    """
    if discount_percent >= 20:
        discount_percent = price * discount_percent / 100
        final_price = price - discount_percent
        return final_price
    else:
        return price
    
price = float(input("Enter the price of the item: "))
discount_percent = float(input("Enter the discount percentage: "))

# calculate_discount(price,discount_percent)
final_price = calculate_discount(price,discount_percent)
print(f"The final price after discount is: {final_price}")
    