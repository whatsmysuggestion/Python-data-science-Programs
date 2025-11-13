import xlsxwriter 
 
workbook = xlsxwriter.Workbook('chart_pie_rotation.xlsx') 
 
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
 
chart3 = workbook.add_chart({'type': 'pie'}) 

 


chart3.add_series({ 
	'name':	 'Pie sales data', 
	'categories': ['Sheet1', 1, 2, 0, 1], 
	'values':	 ['Sheet1', 0, 1, 3, 1], 
}) 

 
 
chart3.set_title({'name': 'Pie Chart with segment rotation'}) 

 
chart3.set_rotation(90) 
 
worksheet.insert_chart('C2', chart3, {'x_offset': 25, 'y_offset': 10}) 

 
workbook.close()


 
