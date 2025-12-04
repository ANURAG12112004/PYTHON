# Lambda (Anonymous) Functions

square = lambda x: x * x        #lambda is a keyword
print("Square:", square(7))

add = lambda a, b: a + b
print("Addition:", add(3, 4))


"""
What is a Lambda Function?

A lambda function is a small, one-line function without a name.
Normally, we use def to define a function.
But for short, simple tasks, we can use lambda.

🧾 Syntax:
lambda arguments: expression

⚠️ Limitations:
Only one expression
No statements like loops, if, or return
Not good for complex logic
"""