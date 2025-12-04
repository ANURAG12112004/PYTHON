try:
    with open('unique.txt', 'x') as f:
        f.write("This file was created using 'x' mode.")
except FileExistsError:
    print("File already exists.")

"""
💡 So when should you use 'x'?
Use 'x' when you want to create a file, but fail if it already exists. It's clean and simple for:
Generating a new config file
Exporting data without overwriting
One-time file generation (e.g., activation keys)

🔚 In short:
'x' mode is useful when creation should fail if the file exists.
try-except is a general Python tool for error handling — works with all file modes.
"""