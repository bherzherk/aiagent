from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file

# Testing file info
#test_dirs = [".", "pkg", "/bin", "../"]
#for d in test_dirs:
#    label = "current" if d == "." else f"'{d}'"
#    print(f"Result for {label} directory:")
#    print(get_files_info("calculator", d))

# Testing read files
#print(get_file_content("calculator", "lorem.txt"))
# test_files = ["main.py", "pkg/calculator.py", "/bin/cat", "/pkg/does_not_exist.py"]
#for d in test_files:
#    print(f"Result for {d}:")
#    print(get_file_content("calculator", d))

# Teting write files
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
