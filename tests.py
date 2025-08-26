from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content

#test_dirs = [".", "pkg", "/bin", "../"]
#for d in test_dirs:
#    label = "current" if d == "." else f"'{d}'"
#    print(f"Result for {label} directory:")
#    print(get_files_info("calculator", d))

#print(get_file_content("calculator", "lorem.txt"))
test_files = ["main.py", "pkg/calculator.py", "/bin/cat", "/pkg/does_not_exist.py"]
for d in test_files:
    print(f"Result for {d}:")
    print(get_file_content("calculator", d))
