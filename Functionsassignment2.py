# Create a function named calculate_discount(price, discount_percent) that calculates the final price after applying a discount.
# The function should take the original price (price) and the discount percentage (discount_percent) as parameters.
# If the discount is 20% or higher, apply the discount; otherwise, return the original price.

def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.

    Args:
        price (float): The original price of the item.
        discount_percent (float): The discount percentage (e.g., 20 for 20%).

    Returns:
        float: The final price after the discount, or the original price if no discount is applied.
    """
    # Convert the percentage to a decimal for calculation.
    # We use a float to handle non-integer percentages.
    decimal_discount = float(discount_percent) / 100

    # Check if the discount is 20% (0.20) or higher.
    if decimal_discount >= 0.20:
        # Calculate the discount amount.
        discount_amount = price * decimal_discount
        # Subtract the discount from the original price to get the final price.
        final_price = price - discount_amount
        return final_price
    else:
        # If the discount is too low, return the original price.
        return price

# --- Main part of the script ---

# Prompt the user to enter the original price.
# The input() function gets a string, so we convert it to a float.
try:
    original_price = float(input("Enter the original price of the item: Ksh."))
    
    # Prompt the user to enter the discount percentage.
    discount_percentage = float(input("Enter the discount percentage (e.g., 20 for 20%): "))

    # Call the calculate_discount function with the user's input.
    final_price = calculate_discount(original_price, discount_percentage)

    # Check if the final price is different from the original to determine if a discount was applied.
    if final_price < original_price:
        print(f"A discount of {discount_percentage}% was applied.")
        print(f"The final price is: Ksh.{final_price:.2f}")
    else:
        print(f"The discount of {discount_percentage}% is too low. No discount was applied.")
        print(f"The original price is: Ksh.{original_price:.2f}")

except ValueError:
    print("Invalid input. Please enter a valid number for the price and discount.")
