import xlsxwriter 

workbook = xlsxwriter.Workbook('Example3.xlsx') 
worksheet = workbook.add_worksheet("My sheet") 


scores = ( 
	['a', 1000], 
	['b', 100], 
	['c', 300], 
	['d', 50], 
) 


row = 0
col = 0

 
for name, score in (scores): 
	worksheet.write(row, col, name) 
	worksheet.write(row, col + 1, score) 
	row += 1

workbook.close() 