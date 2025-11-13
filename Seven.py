import xlwt 

workbook = xlwt.Workbook() 

sheet = workbook.add_sheet("monica") 


style = xlwt.easyxf('font: bold 1') 

 
sheet.write(0, 0, 'data', style) 
workbook.save("output.xls") 
