import openpyxl

# Create a sample Excel file
wb = openpyxl.Workbook()
sheet = wb.active
sheet.title = 'Sample Data'
sheet.append(['Name', 'Age', 'Country'])
sheet.append(['John', 25, 'USA'])
sheet.append(['Alice', 30, 'Canada'])
sheet.append(['Bob', 35, 'Australia'])
sheet.append(['Julia', 28, 'Germany'])
wb.save('test_data.xlsx')

# Now run the tests
saved