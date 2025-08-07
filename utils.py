def validate_input(input_data):
    """Validate user input data"""
    try:
        # Check value ranges
        if not (100 <= input_data['square_feet'] <= 10000):
            return False
        if not (1 <= input_data['bedrooms'] <= 10):
            return False
        if not (1.0 <= input_data['bathrooms'] <= 7.0):
            return False
        if not (0 <= input_data['age'] <= 100):
            return False
        if not (1 <= input_data['location_quality'] <= 10):
            return False

        # Validate location data
        if 'city' not in input_data or not input_data['city']:
            return False
        if 'area' not in input_data or not input_data['area']:
            return False

        return True
    except:
        return False

def format_price(price):
    """Format price in Indian currency format"""
    if price >= 10000000:  # 1 crore or more
        crores = price / 10000000
        return f"₹{crores:.2f} Cr"
    elif price >= 100000:  # 1 lakh or more
        lakhs = price / 100000
        return f"₹{lakhs:.2f} L"
    else:
        return f"₹{price:,.2f}"