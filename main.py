# Store values in `v`, `w`, `x`, `y`, and `z`.

# 2) Calculate the expression (v + w) * x / y and store the result back in `z`.

# 3) Print the value of `z` with a message.

# 4) Store a name in `name` and a number in `age`.

# 5) Check this condition using `or` and `and`:

# - The code checks if `name` is "Alex"

# OR (if `name` is "John" AND `age` is 2 or more).

# - If the condition is true, print the welcome message.

# - Otherwise, print the goodbye message.


v=int(input("Enter your V"))
w=int(input("Enter your w"))
x=int(input("Enter your x"))
y=int(input("Enter your y"))
print((v+w)*x/y)
name=str(input("Enter your name"))
age=int(input("Enter your age"))
if name=="John" and age>=2:
    print("welcome")
else:
    print("goodbye")