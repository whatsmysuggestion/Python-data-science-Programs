import xlsxwriter 

workbook = xlsxwriter.Workbook('Example2.xlsx') 
worksheet = workbook.add_worksheet() 

row = 0
column = 0

content = ["a", "b", "c", "d", 
					"e", "f", "g"] 


for item in content : 


	worksheet.write(row, column, item) 


	row += 1
	
workbook.close() 
