import xlrd 

loc ="a1.xlt" 

wb = xlrd.open_workbook(loc) 
sheet = wb.sheet_by_index(0) 
sheet.cell_value(0, 0) 

for i in range(sheet.ncols): 
	print(sheet.cell_value(0, i)) 