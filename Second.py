import xlrd 

 
loc ="a.xlt" 

wb = xlrd.open_workbook(loc) 
sheet = wb.sheet_by_index(0) 
print(sheet.nrows) 
print(sheet.ncols) 