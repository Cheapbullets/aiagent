from functions.write_file import write_file

print("\n\nResult for lorem test:")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print("\n\nResult for more lorem test:")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print("\n\nResult for tmp test(expected fail):")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))