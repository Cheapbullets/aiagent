from functions.get_file_content import get_file_content

print("\n\nResult for lorem test:")
print(get_file_content("calculator", "lorem.txt"))
print("\n\nResult for main test:")
print(get_file_content("calculator", "main.py"))
print("\n\nResult for calculator.py test:")
print(get_file_content("calculator", "pkg/calculator.py"))
print("\n\nResult for first OoR test:")
print(get_file_content("calculator", "/bin/cat"))
print("\n\nResult for second OoR test:")
print(get_file_content("calculator", "pkg/does_not_exist.py"))