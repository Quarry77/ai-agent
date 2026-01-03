from functions.get_files_info import get_files_info

try:
    print("Result for current directory:")
    file_info = get_files_info("calculator", ".")
    for item in file_info:
        print(f"  - {item}")
except Exception as e:
    print(e)

print("")
try:
    print("Result for 'pkg' directory:")
    file_info = get_files_info("calculator", "pkg")
    for item in file_info:
        print(f"  - {item}")
except Exception as e:
    print(e)

print("")
try:
    print("Result for '/bin' directory:")
    get_files_info("calculator", "/bin")
except Exception as e:
    print(f"    {e}")

print("")
try:
    print("Result for 'pkg' directory:")
    get_files_info("calculator", "../")
except Exception as e:
    print(f"    {e}")