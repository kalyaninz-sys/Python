def get_circumference(radius):
    pi = 3.14
    circumference = 2 * pi * radius
    return circumference


user_radius = float(input("Enter the radius of the circle: "))

answer = get_circumference(user_radius)


print("The circumference is ", answer)