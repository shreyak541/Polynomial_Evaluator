def evaluate_polynomial(coeffs, x):
    result = 0
    power = len(coeffs) - 1   
    for c in coeffs:
        result += c * (x ** power)
        power -= 1
    return result

print("                     Polynomial Evaluator                   ")
print("------------------------------------------------------------")

degree = int(input("\nEnter the degree of the polynomial: "))

coeffs = []
print("\nEnter the coefficients from highest degree to constant term:")
for i in range(degree, -1, -1):
    c = int(input(f"Coefficient for x^{i}: "))
    coeffs.append(c)

x = int(input("\nEnter the value of x: "))

result = evaluate_polynomial(coeffs, x)

# Pretty print polynomial
poly_str = " + ".join([f"{coeffs[i]}x^{degree-i}" if degree-i > 1 else 
                       (f"{coeffs[i]}x" if degree-i == 1 else f"{coeffs[i]}") 
                       for i in range(len(coeffs)) if coeffs[i] != 0])

print(f"\nPolynomial: {poly_str}")
print(f"Value at x = {x} → {result}")
