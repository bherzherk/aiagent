from functions.get_files_info import get_files_info

test_dirs = [".", "pkg", "/bin", "../"]
for d in test_dirs:
    label = "current" if d == "." else f"'{d}'"
    print(f"Result for {label} directory:")
    print(get_files_info("calculator", d))
