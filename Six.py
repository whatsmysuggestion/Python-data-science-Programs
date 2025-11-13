import xlwt 
from xlwt import Workbook 
wb = Workbook() 
sheet1 = wb.add_sheet('First Sheet') 

sheet1.write(1, 0, 'a') 
sheet1.write(2, 0, 'b') 
sheet1.write(3, 0, 'c') 
sheet1.write(4, 0, 'd') 
sheet1.write(5, 0, 'e') 
sheet1.write(0, 1, 'f') 
sheet1.write(0, 2, 'g') 
sheet1.write(0, 3, 'h') 
sheet1.write(0, 4, 'i') 
sheet1.write(0, 5, 'j') 

wb.save('alphabets.xls') 
