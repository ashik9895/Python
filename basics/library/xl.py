# from openpyxl import Workbook
#
# wb=Workbook()
# ws=wb.active
#
#
# ws['A1']="name"
# ws['b1']="age"
#
# ws.append(["tom",25])
# ws.append(["jerry",22])
#
# wb.save("sample3.xlsx")

                 # EDIT

from openpyxl import load_workbook

wb=load_workbook("../library/sample3.xlsx")
ws=wb.active
ws['c1']="city"

ws['c2']="new york"
ws['c3']="los angeles"
ws['c4']="london"

wb.save("sample3.xlsx")