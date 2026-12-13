import nbformat as nbf

nb = nbf.v4.new_notebook()
nb["cells"] = [
    nbf.v4.new_markdown_cell("# Ứng dụng phân tích thống kê CSV"),
    nbf.v4.new_code_cell("from dashboard import tao_ung_dung\ntao_ung_dung()"),
]
with open("app.ipynb", "w", encoding="utf-8") as f:
    nbf.write(nb, f)
print("Đã tạo xong app.ipynb")