import math

try:
    # Take three side lengths from the user
    a = float(input("Enter the first side: "))
    b = float(input("Enter the second side: "))
    c = float(input("Enter the third side: "))

    # Check whether all sides are positive
    if a <= 0 or b <= 0 or c <= 0:
        print("No triangle can be formed. All sides must be positive.")

    # Check the triangle inequality
    elif a + b <= c or a + c <= b or b + c <= a:
        print("No triangle can be formed with these side lengths.")

    else:
        if a == b == c:
            triangle_type = "Equilateral"

        elif a == b or b == c or a == c:
            triangle_type = "Isosceles"

        else:
            triangle_type = "Scalene"

        # Calculate semi-perimeter
        s = (a + b + c) / 2

        # Calculate area using Heron's formula
        area = math.sqrt(s * (s - a) * (s - b) * (s - c))

        # Display results
        print("Triangle type:", triangle_type)
        print("Area:", f"{area:.2f}")

except ValueError:
    print("Error: Please enter valid numeric side lengths.")
