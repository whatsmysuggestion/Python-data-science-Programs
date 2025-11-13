import openpyxl 
wb = openpyxl.Workbook() 

sheet = wb.active 
 
c1 = sheet.cell(row = 1, column = 1) 

  
c1.value = "A"

c2 = sheet.cell(row= 1 , column = 2) 
c2.value = "B"


c3 = sheet['A2'] 
c3.value = "C"

c4 = sheet['B2'] 
c4.value = "C"


wb.save("demo.xlsx") 