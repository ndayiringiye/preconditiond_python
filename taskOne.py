def format_phone(phone_number):
    """
    Preconditions:
    - phone_number must be a string
    - phone_number must contain exactly 10 digits
    - phone_number should contain only numeric characters
    Postcondition: returns formatted phone as (XXX) XXX-XXXX
    """
    return f"({phone_number[:3]}) {phone_number[3:6]}-{phone_number[6:]}"

print("\n" + "="*60)
print("Correct:", format_phone("1234567890")) 


print("\nViolation - Wrong Length:")
result = format_phone("12345")
print(f"Result: {result}")  
print("Postcondition violated: incomplete phone number")

print("\nViolation - Contains Letters:")
result = format_phone("12345abcde")
print(f"Result: {result}")  
print("Precondition violated: should only contain digits")

