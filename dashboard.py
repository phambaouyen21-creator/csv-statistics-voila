import io
import ipywidgets as widgets
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from IPython.display import HTML, clear_output, display


def tao_ung_dung():
    trang_thai = {"df": None}

    # --- 1. CSS trang trí toàn bộ giao diện & bảng dữ liệu ---
    css_giao_dien = widgets.HTML(
        """
        <style>
            body, .voila-notebook {
                background-color: #f1f5f9 !important;
                font-family: 'Segoe UI', Roboto, Helvetica, Arial, sans-serif !important;
            }
            .widget-button {
                border-radius: 8px !important;
                font-weight: 600 !important;
                box-shadow: 0 2px 4px rgba(0, 0, 0, 0.08) !important;
            }
            .p-Collapse-header {
                background-color: #ffffff !important;
                border-radius: 8px !important;
                font-weight: 600 !important;
                color: #0f172a !important;
            }
            /* Làm đẹp tự động cho mọi bảng pandas */
            table.dataframe {
                width: 100% !important;
                border-collapse: collapse !important;
                margin-top: 8px !important;
                background: #ffffff !important;
                border-radius: 10px !important;
                overflow: hidden !important;
                box-shadow: 0 2px 10px rgba(15, 23, 42, 0.06) !important;
                font-size: 13.5px !important;
                border: none !important;
            }
            table.dataframe thead th {
                background-color: #1e3a8a !important;
                color: #ffffff !important;
                padding: 10px 12px !important;
                text-align: left !important;
                border: none !important;
            }
            table.dataframe tbody td, table.dataframe tbody th {
                padding: 8px 12px !important;
                border-bottom: 1px solid #e2e8f0 !important;
                border-left: none !important;
                border-right: none !important;
                color: #334155 !important;
            }
            table.dataframe tbody tr:nth-child(even) {
                background-color: #f8fafc !important;
            }
            table.dataframe tbody tr:hover {
                background-color: #e0f2fe !important;
            }
            /* Khung thẻ thông số nhanh */
            .luoi-the {
                display: flex;
                gap: 12px;
                flex-wrap: wrap;
                margin: 12px 0;
            }
            .the-chi-so {
                flex: 1;
                min-width: 150px;
                background: #ffffff;
                padding: 12px 16px;
                border-radius: 10px;
                border-left: 4px solid #2563eb;
                box-shadow: 0 2px 6px rgba(0, 0, 0, 0.05);
            }
            .the-chi-so .nhan {
                font-size: 12px;
                color: #64748b;
                text-transform: uppercase;
                font-weight: 600;
            }
            .the-chi-so .gia-tri {
                font-size: 20px;
                font-weight: 700;
                color: #0f172a;
                margin-top: 4px;
            }
        </style>
        """
    )

    # --- 2. Banner tiêu đề ---
    tieu_de = widgets.HTML(
        """
        <div style="padding: 22px 26px; border-radius: 16px;
        background: linear-gradient(135deg, #0f172a 0%, #1d4ed8 55%, #0284c7 100%);
        color: white; margin-bottom: 16px; box-shadow: 0 10px 25px rgba(29, 78, 216, 0.2);">
            <span style="background: rgba(255,255,255,0.18); padding: 4px 10px; border-radius: 20px;
            font-size: 11px; font-weight: 600; letter-spacing: 0.5px;">CSV DATA ANALYTICS</span>
            <h2 style="margin: 8px 0 6px 0; font-size: 24px;">Phân tích thống kê & Trực quan hóa dữ liệu CSV</h2>
            <div style="opacity: 0.9; font-size: 14px;">Tải tệp CSV, kiểm tra cấu trúc, tính toán thống kê mô tả và vẽ biểu đồ tương tác.</div>
        </div>
        """
    )

    # --- 3. Các điều khiển giao diện ---
    hop_tai_len = widgets.FileUpload(
        accept=".csv,text/csv", multiple=False, description="Chọn tệp CSV", button_style="primary", icon="upload"
    )
    chon_phan_cach = widgets.Dropdown(
        options=[("Tự động nhận diện", "auto"), ("Dấu phẩy (,)", ","), ("Dấu chấm phẩy (;)", ";"), ("Tab", "\t")],
        value="auto",
        description="Phân cách:",
    )
    chon_thap_phan = widgets.Dropdown(
        options=[("Dấu chấm (.)", "."), ("Dấu phẩy (,)", ",")],
        value=".",
        description="Thập phân:",
    )
    nhan_trang_thai = widgets.HTML(
        "<div style='padding:10px 14px; background:#e2e8f0; border-radius:8px; color:#475569; margin-top:8px;'>"
        "Chưa có dữ liệu. Hãy bấm <b>Chọn tệp CSV</b> để bắt đầu.</div>"
    )
    vung_tom_tat = widgets.Output()

    # Tab 2: Bảng dữ liệu
    chi_cot_so = widgets.Checkbox(value=False, description="Chỉ hiện các cột dữ liệu số", indent=False)
    chon_cot = widgets.SelectMultiple(options=[], description="Chọn cột:", rows=6, layout=widgets.Layout(width="100%"))
    so_dong = widgets.Dropdown(options=[5, 10, 20, 50, 100], value=10, description="Số dòng:")
    nut_xem_bang = widgets.Button(description="Hiển thị bảng", button_style="primary", icon="table", disabled=True)
    vung_bang = widgets.Output()

    # Tab 3: Thống kê
    tuy_chon_tk = [
        ("Số hợp lệ", "count"),
        ("Số thiếu", "missing"),
        ("Trung bình", "mean"),
        ("Độ lệch chuẩn", "std"),
        ("Nhỏ nhất", "min"),
        ("Q1 (25%)", "q1"),
        ("Trung vị (Median)", "median"),
        ("Q3 (75%)", "q3"),
        ("Lớn nhất", "max"),
        ("Giá trị khác nhau", "nunique"),
    ]
    chon_thong_ke = widgets.SelectMultiple(
        options=tuy_chon_tk,
        value=("count", "missing", "mean", "std", "min", "median", "max"),
        description="Chỉ số:",
        rows=8,
        layout=widgets.Layout(width="100%"),
    )
    nut_thong_ke = widgets.Button(description="Tính thống kê", button_style="success", icon="calculator", disabled=True)
    vung_thong_ke = widgets.Output()

    # Tab 4: Biểu đồ
    loai_bieu_do = widgets.Dropdown(
        options=[
            ("Histogram (Phân phối tần số)", "hist"),
            ("Boxplot (Biểu đồ hộp)", "box"),
            ("Scatter (Biểu đồ phân tán)", "scatter"),
            ("Đường (Line Chart)", "line"),
            ("Cột (Bar Chart)", "bar"),
        ],
        value="hist",
        description="Loại biểu đồ:",
    )
    cot_x = widgets.Dropdown(options=[], description="Trục X:", disabled=True)
    cot_y = widgets.Dropdown(options=[], description="Trục Y:")
    so_lop = widgets.IntSlider(value=20, min=5, max=100, step=5, description="Số lớp:")
    chieu_rong = widgets.FloatSlider(value=8.5, min=5, max=15, step=0.5, description="Chiều rộng:")
    chieu_cao = widgets.FloatSlider(value=4.5, min=3, max=9, step=0.5, description="Chiều cao:")
    nut_ve = widgets.Button(description="Vẽ biểu đồ", button_style="warning", icon="bar-chart", disabled=True)
    vung_bieu_do = widgets.Output()

    # --- 4. Các hàm xử lý ---
    def cap_nhat_danh_sach_cot(_=None):
        df = trang_thai["df"]
        if df is None:
            return
        tat_ca_cot = list(df.columns)
        cot_so = list(df.select_dtypes(include=np.number).columns)
        hien_thi = cot_so if chi_cot_so.value else tat_ca_cot

        chon_cot.options = hien_thi
        chon_cot.value = tuple(hien_thi[:5])
        cot_x.options = tat_ca_cot
        cot_y.options = cot_so or tat_ca_cot
        if tat_ca_cot:
            cot_x.value = tat_ca_cot[0]
        if cot_y.options:
            cot_y.value = cot_y.options[0]

    def doc_file_csv(_=None):
        gia_tri = hop_tai_len.value
        if not gia_tri:
            return

        tep = gia_tri[0] if isinstance(gia_tri, (tuple, list)) else next(iter(gia_tri.values()))
        noi_dung = bytes(tep["content"])
        ten_tep = tep.get("name", "du_lieu.csv")

        if len(noi_dung) > 15 * 1024 * 1024:
            nhan_trang_thai.value = "<div style='color:#b91c1c; padding:10px;'><b>Lỗi:</b> Tệp vượt quá 15 MB.</div>"
            return

        df = None
        for ma_hoa in ["utf-8-sig", "utf-8", "cp1258", "latin1"]:
            try:
                if chon_phan_cach.value == "auto":
                    df = pd.read_csv(
                        io.BytesIO(noi_dung), encoding=ma_hoa, decimal=chon_thap_phan.value, sep=None, engine="python"
                    )
                else:
                    df = pd.read_csv(
                        io.BytesIO(noi_dung), encoding=ma_hoa, decimal=chon_thap_phan.value, sep=chon_phan_cach.value
                    )
                break
            except Exception:
                continue

        if df is None or df.empty:
            nhan_trang_thai.value = "<div style='color:#b91c1c; padding:10px;'><b>Lỗi:</b> Không đọc được dữ liệu CSV.</div>"
            return

        trang_thai["df"] = df
        tong_thieu = int(df.isna().sum().sum())
        nhan_trang_thai.value = f"""
        <div class="luoi-the">
            <div class="the-chi-so" style="border-left-color: #2563eb;">
                <div class="nhan">Tệp đang phân tích</div>
                <div class="gia-tri" style="font-size: 16px;">{ten_tep}</div>
            </div>
            <div class="the-chi-so" style="border-left-color: #059669;">
                <div class="nhan">Tổng số dòng</div>
                <div class="gia-tri">{df.shape[0]:,}</div>
            </div>
            <div class="the-chi-so" style="border-left-color: #0284c7;">
                <div class="nhan">Tổng số cột</div>
                <div class="gia-tri">{df.shape[1]:,}</div>
            </div>
            <div class="the-chi-so" style="border-left-color: #d97706;">
                <div class="nhan">Ô dữ liệu thiếu</div>
                <div class="gia-tri">{tong_thieu:,}</div>
            </div>
        </div>
        """
        for nut in [nut_xem_bang, nut_thong_ke, nut_ve]:
            nut.disabled = False

        cap_nhat_danh_sach_cot()
        with vung_tom_tat:
            clear_output(wait=True)
            tom_tat = pd.DataFrame({
                "Kiểu dữ liệu": df.dtypes.astype(str),
                "Giá trị hợp lệ": df.notna().sum(),
                "Giá trị thiếu": df.isna().sum(),
                "Số giá trị khác nhau": df.nunique(),
            })
            display(HTML("<h4 style='color:#1e293b; margin-bottom:4px;'>Tóm tắt cấu trúc từng cột</h4>"), tom_tat)

    def hien_bang(_):
        df = trang_thai["df"]
        ds_cot = list(chon_cot.value) or list(df.columns)
        bang = df[ds_cot].head(so_dong.value)
        with vung_bang:
            clear_output(wait=True)
            display(HTML(f"<h4 style='color:#1e293b;'>Hiển thị {len(bang)} dòng đầu tiên</h4>"), HTML(bang.to_html(index=False)))

    def tinh_thong_ke(_):
        df = trang_thai["df"]
        ds_cot = list(chon_cot.value) or list(df.columns)
        if not chon_thong_ke.value:
            return

        nhan_cot = {ma: ten for ten, ma in tuy_chon_tk}
        ket_qua = pd.DataFrame(index=ds_cot)
        ket_qua.index.name = "Tên biến"

        for cot in ds_cot:
            s = df[cot]
            s_so = pd.to_numeric(s, errors="coerce")
            co_so = s_so.notna().sum() > 0
            chi_so = {
                "count": s.count(),
                "missing": s.isna().sum(),
                "nunique": s.nunique(),
                "mean": s_so.mean() if co_so else np.nan,
                "std": s_so.std() if co_so else np.nan,
                "min": s_so.min() if co_so else np.nan,
                "q1": s_so.quantile(0.25) if co_so else np.nan,
                "median": s_so.median() if co_so else np.nan,
                "q3": s_so.quantile(0.75) if co_so else np.nan,
                "max": s_so.max() if co_so else np.nan,
            }
            for ma in chon_thong_ke.value:
                ket_qua.loc[cot, nhan_cot[ma]] = chi_so[ma]

        with vung_thong_ke:
            clear_output(wait=True)
            display(HTML("<h4 style='color:#1e293b;'>Bảng thống kê mô tả</h4>"), ket_qua.round(4))

    def doi_loai_bieu_do(_):
        kieu = loai_bieu_do.value
        so_lop.layout.display = "" if kieu == "hist" else "none"
        cot_x.disabled = kieu in {"hist", "box"}

    def ve_bieu_do(_):
        df = trang_thai["df"]
        kieu, x, y = loai_bieu_do.value, cot_x.value, cot_y.value

        with vung_bieu_do:
            clear_output(wait=True)
            try:
                fig, ax = plt.subplots(figsize=(chieu_rong.value, chieu_cao.value))
                fig.patch.set_facecolor("white")
                ax.spines["top"].set_visible(False)
                ax.spines["right"].set_visible(False)

                if kieu == "hist":
                    du_lieu = pd.to_numeric(df[y], errors="coerce").dropna()
                    ax.hist(du_lieu, bins=so_lop.value, color="#2563eb", edgecolor="white", alpha=0.85)
                    ax.set(xlabel=y, ylabel="Tần số", title=f"Phân phối tần số (Histogram) của {y}")
                elif kieu == "box":
                    du_lieu = pd.to_numeric(df[y], errors="coerce").dropna()
                    ax.boxplot(
                        du_lieu,
                        patch_artist=True,
                        boxprops=dict(facecolor="#93c5fd", color="#1d4ed8"),
                        medianprops=dict(color="#dc2626", linewidth=2),
                    )
                    ax.set_xticks([1])
                    ax.set_xticklabels([y])
                    ax.set(ylabel="Giá trị", title=f"Biểu đồ hộp (Boxplot) của {y}")
                else:
                    if x == y:
                        plt.close(fig)
                        print("Vui lòng chọn Trục X và Trục Y khác nhau.")
                        return
                    du_lieu = df[[x, y]].copy()
                    du_lieu[y] = pd.to_numeric(du_lieu[y], errors="coerce")
                    du_lieu = du_lieu.dropna()

                    if kieu == "scatter":
                        ax.scatter(du_lieu[x], du_lieu[y], color="#0284c7", alpha=0.75, s=45)
                        ax.set(xlabel=x, ylabel=y, title=f"Tương quan giữa {y} và {x}")
                    elif kieu == "line":
                        ax.plot(du_lieu[x], du_lieu[y], color="#2563eb", marker="o", linewidth=2, markersize=5)
                        ax.set(xlabel=x, ylabel=y, title=f"Biến thiên của {y} theo {x}")
                    elif kieu == "bar":
                        nhom = du_lieu.groupby(x)[y].mean().head(30)
                        nhom.plot(kind="bar", ax=ax, color="#3b82f6", edgecolor="white")
                        ax.set(xlabel=x, ylabel=f"Trung bình {y}", title=f"Giá trị trung bình {y} theo {x}")

                ax.grid(axis="y", linestyle="--", alpha=0.35)
                plt.tight_layout()
                plt.show()
                plt.close(fig)
            except Exception as loi:
                plt.close("all")
                print(f"Không thể vẽ biểu đồ: {loi}")

    # --- 5. Gắn sự kiện ---
    hop_tai_len.observe(doc_file_csv, names="value")
    chon_phan_cach.observe(doc_file_csv, names="value")
    chon_thap_phan.observe(doc_file_csv, names="value")
    chi_cot_so.observe(cap_nhat_danh_sach_cot, names="value")
    nut_xem_bang.on_click(hien_bang)
    nut_thong_ke.on_click(tinh_thong_ke)
    loai_bieu_do.observe(doi_loai_bieu_do, names="value")
    nut_ve.on_click(ve_bieu_do)

    khung_tab = widgets.Accordion(
        children=[
            widgets.VBox([widgets.HBox([hop_tai_len, chon_phan_cach, chon_thap_phan]), nhan_trang_thai, vung_tom_tat]),
            widgets.VBox([chi_cot_so, chon_cot, widgets.HBox([so_dong, nut_xem_bang]), vung_bang]),
            widgets.VBox([chon_thong_ke, nut_thong_ke, vung_thong_ke]),
            widgets.VBox([loai_bieu_do, widgets.HBox([cot_x, cot_y]), so_lop, chieu_rong, chieu_cao, nut_ve, vung_bieu_do]),
        ],
        selected_index=0,
    )
    for i, ten_tab in enumerate(["1. Tải dữ liệu CSV", "2. Xem bảng dữ liệu", "3. Thống kê mô tả", "4. Vẽ biểu đồ"]):
        khung_tab.set_title(i, ten_tab)

    chan_trang = widgets.HTML(
        "<div style='text-align:center; color:#64748b; font-size:12px; margin-top:14px;'>"
        "Dữ liệu chỉ được xử lý tạm thời trong bộ nhớ phiên làm việc hiện tại.</div>"
    )

    display(
        widgets.VBox(
            [css_giao_dien, tieu_de, khung_tab, chan_trang],
            layout=widgets.Layout(max_width="1080px", margin="16px auto", padding="0 12px"),
        )
    )