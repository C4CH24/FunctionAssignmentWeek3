#Create a function named calculate_discount(price, discount_percent) that calculates the final price after applying a discount. The function should take the original price (price) and the discount percentage (discount_percent) as parameters. If the discount is 20% or higher, apply the discount; otherwise, return the original price.
#Using the calculate_discount function, prompt the user to enter the original price of an item and the discount percentage. Print the final price after applying the discount, or if no discount was applied, print the original price.

#1.
# Function to calculate the final price after a discount.
# It takes the original price and a discount percentage as parameters.
def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.

    Args:
        price (float): The original price of the item.
        discount_percent (float): The discount percentage, as a number (e.g., 20 for 20%).

    Returns:
        float: The final price after the discount, or the original price if no discount is applied.
    """
    # Convert the percentage to a decimal for calculation.
    decimal_discount = discount_percent / 100

    # Check if the discount is 20% or higher.
    if decimal_discount >= 0.20:
        # Calculate the discount amount.
        discount_amount = price * decimal_discount
        # Calculate the final price by subtracting the discount amount.
        final_price = price - discount_amount
        return final_price
    else:
        # If the discount is less than 20%, return the original price.
        return price

# --- Example Usage ---
# Call the function with a price and a high discount.
# The discount is 25%, so it should be applied.
price_with_discount = calculate_discount(100, 25)
print(f"Price with 25% discount: Ksh.{price_with_discount}")

# Call the function with a price and a low discount.
# The discount is 15%, so it should not be applied.
price_without_discount = calculate_discount(100, 15)
print(f"Price with 15% discount: Ksh.{price_without_discount}")

