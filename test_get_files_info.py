from functions.get_files_info import get_files_info

result1 = get_files_info("calculator", ".")
print("Result for current directory:")
print("  " + result1.replace("\n", "\n  "))
result2 = get_files_info("calculator", "pkg")
print("Result for 'pkg' directory:")
print("  " + result2.replace("\n", "\n  "))
result3 = get_files_info("calculator", "/bin")
print("Result for '/bin' directory:")
print("  " + result3.replace("\n", "\n  "))
result4 = get_files_info("calculator", "../")
print("Result for '../' directory:")
print("  " + result4.replace("\n", "\n  "))

