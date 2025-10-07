from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import PatternFill

def make_highlight_pair_excel(
    list_a, list_b,
    out_path="outputs/highlight_pair.xlsx",
    name_a="ListA", name_b="ListB"
):
    """
    Creates an Excel with two columns (A,B) and highlights duplicates (pink)
    across the two — same as manual Excel "Highlight Duplicates".
    """
    wb = Workbook()
    ws = wb.active
    ws.title = "duplicates"
    ws["A1"] = name_a
    ws["B1"] = name_b

    for i, g in enumerate(list_a, start=2):
        ws.cell(row=i, column=1, value=g)
    for i, g in enumerate(list_b, start=2):
        ws.cell(row=i, column=2, value=g)

    pink = PatternFill(start_color="FFC0CB", end_color="FFC0CB", fill_type="solid")
    max_row = max(len(list_a), len(list_b)) + 1

    ruleA = FormulaRule(formula=[f'COUNTIF($B:$B,$A2)>0'], fill=pink, stopIfTrue=True)
    ws.conditional_formatting.add(f"A2:A{max_row}", ruleA)

    ruleB = FormulaRule(formula=[f'COUNTIF($A:$A,$B2)>0'], fill=pink, stopIfTrue=True)
    ws.conditional_formatting.add(f"B2:B{max_row}", ruleB)

    wb.save(out_path)
    return out_path
