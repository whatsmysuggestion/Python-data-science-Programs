import xlwt 

workbook = xlwt.Workbook() 

sheet = workbook.add_sheet("FirstSheet") 

style = xlwt.easyxf('font: bold 1, color red;') 

sheet.write(0, 0, 'Monica', style) 

workbook.save("result.xls") 