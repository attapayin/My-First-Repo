""""Determains if a shopping list item is eligible for free shipping"""

def main():
    """"Assignment opertors"""
    # Set item_name, item_price, quantity, discount_rate, and eligible_items
    item_name = 'banana'
    quantity = 5
    discount_rate = 0.1
    eligible_item ="orange banana corrot"
    item_price = 2 #USD

    """"Arithmetic opertors"""
    #Calculte subtotal as item_price * quantity
    subtotal = item_price * quantity
    # print item_name, subtotal
    print(f"item_name: {item_name}, subtotal: {subtotal}")

    #Initialize discount to 0
    discount = 0

    """Membership opertors"""
    # Check if item is in eligiable_item string
    # (used to check if an item is eligible for discount)
    if item_name in eligible_item:
        discount = subtotal * discount_rate
    # print discount
    print(f"discount: {discount}")

    """Comparison operators"""
    # check if discount is applied ( discount > 0)
    was_discount_apply = discount > 0
    print(f"Was the discount appled? {was_discount_apply}")
    
    """Logical opertors"""
    # check if free shipping shoulld be applied (quantity > 5 AND item_name = 'banana')
    dose_free_shipping_apply = quantity >= 5 and item_name == 'banana'
    print(f"Is this item eligible for free shipping? {dose_free_shipping_apply}")

if __name__ == '__main__':
    main()