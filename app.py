import openpyxl

workbook = openpyxl.load_workbook('planilha1.xlsx')
vendas_sheet = workbook['Sheet1']

for linha in vendas_sheet.iter_rows(min_row=2):
    print(linha[0].value)
    print(linha[1].value)
    print(linha[2].value)
    print(linha[3].value)