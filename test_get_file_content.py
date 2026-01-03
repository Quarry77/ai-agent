from functions.get_file_content import get_file_content

content = get_file_content("calculator", "lorem.txt")
print(f"Length of lorem object: {len(content)}")
if len(content) < 1000:
    print(f"content: {content}")
print("")


print(get_file_content("calculator", "main.py"))
print("")


print(get_file_content("calculator", "pkg/calculator.py"))
print("")

print(get_file_content("calculator", "/bin/cat"))
print("")

print(get_file_content("calculator", "pkg/does_not_exist.py"))