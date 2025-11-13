import openpyxl 
path = "demo.xlsx"
wb_obj = openpyxl.load_workbook(path) 
sheet_obj = wb_obj.active 
print(sheet_obj.max_column) 