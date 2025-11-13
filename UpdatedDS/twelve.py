 
import xlsxwriter 

 
workbook = xlsxwriter.Workbook('chart_doughnut1.xlsx') 

 
worksheet = workbook.add_worksheet() 


 
bold = workbook.add_format({'bold': 1}) 

  
headings = ['Category', 'Values'] 
data = [ 
	['Glazed', 'Chocolate', 'Cream'], 
	[50, 35, 15], 
] 


  
worksheet.write_row('A1', headings, bold) 

  
worksheet.write_column('A2', data[0]) 
worksheet.write_column('B2', data[1]) 
  
chart1 = workbook.add_chart({'type': 'doughnut'}) 

 
chart1.add_series({ 
	'name':	 'Doughnut sales data', 
	'categories': ['Sheet1', 1, 0, 3, 0], 
	'values':	 ['Sheet1', 1, 1, 3, 1], 
}) 

 
chart1.set_title({'name': 'Popular Doughnut Types'}) 

 
chart1.set_style(10) 

 
worksheet.insert_chart('C2', chart1, {'x_offset': 25, 'y_offset': 10}) 

 
workbook.close() 
