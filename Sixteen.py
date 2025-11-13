import openpyxl 
wb = openpyxl.Workbook() 
  
sheet = wb.active 

 
sheet.title = "ajay"

print("sheet name is renamed as: " + sheet.title) 

wb.save("demo.xlsx") 