import xlsxwriter 


workbook = xlsxwriter.Workbook('chart_pie.xlsx')
 
worksheet = workbook.add_worksheet() 
bold = workbook.add_format({'bold': 1})   
headings = ['Category', 'Values'] 
data = [ 
	['Apple', 'Cherry', 'Pecan'], 
	[60, 30, 10], 
] 
worksheet.write_row('A1', headings, bold)  
worksheet.write_column('A2', data[0]) 
worksheet.write_column('B2', data[1]) 

 
chart1 = workbook.add_chart({'type': 'pie'}) 


chart1.add_series({ 
	'name':	 'Pie sales data', 
	'categories': ['Sheet1', 1, 0, 3, 0], 
	'values':	 ['Sheet1', 1, 1, 3, 1], 
}) 


chart1.set_title({'name': 'Popular Pie Types'}) 

 
chart1.set_style(10) 

 
worksheet.insert_chart('C2', chart1, {'x_offset': 25, 'y_offset': 10}) 


workbook.close() 
