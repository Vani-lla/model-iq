def triangle_area(a, h):
    return 0.5 * a * h

# Check function to verify the solution
def check_triangle_area():
    assert triangle_area(5, 3) == 7.5, "Test case failed"
    print("All test cases passed")

# Run the check function
check_triangle_area()