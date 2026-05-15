from functions.run_python_file import run_python_file

print("\n\nResult for main test:".upper())
print(run_python_file("calculator", "main.py"))
print("\n\nResult for main with args test:".upper())
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print("\n\nResult for calc test.py file test:".upper())
print(run_python_file("calculator", "tests.py"))
print("\n\nResult for ..main.py test (expect fail):".upper())
print(run_python_file("calculator", "../main.py"))
print("\n\nResult for missing file test(expect fail):".upper())
print(run_python_file("calculator", "nonexistent.py"))
print("\n\nResult for not a py file test(expect fail):".upper())
print(run_python_file("calculator", "lorem.txt"))