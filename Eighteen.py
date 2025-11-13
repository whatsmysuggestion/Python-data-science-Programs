import openpyxl 
wb = openpyxl.Workbook() 

sheet = wb.active 
 
wb.create_sheet(index = 1 , title = "demo sheet2") 

wb.save("demo.xlsx")