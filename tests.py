from functions.run_python import run_python_file

if __name__ == "__main__":
    # Test 1
    result1 = run_python_file("calculator", "main.py")
    print(result1)

     # Test 2
    result2 = run_python_file("calculator", "main.py", ["3 + 5"])
    print(result2)

     # Test 3
    result3 = run_python_file("calculator", "tests.py")
    print(result3)
    
     # Test 4
    result4 = run_python_file("calculator", "../main.py")
    print(result4)

     # Test 5
    result5 = run_python_file("calculator", "nonexistent.py")
    print(result5)





     




    
    