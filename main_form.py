import tkinter as tk
from tkinter import ttk, messagebox
from database import *
from change_password import show_change_pw

def show_main_form(empno, name, purview, Dept):
    app = tk.Tk()
    app.title(f"{name} ({empno})")
    app.geometry("1000x500")

    # Giao diện đầu vào
    is_faulty = tk.BooleanVar()
    checkbox_faulty = tk.Checkbutton(app, text="Verify_test", variable=is_faulty)
    checkbox_faulty.grid(row=0, column=2, sticky='w', padx=5, pady=5)
    
    tk.Label(app, text="IDX:").grid(row=0, column=0, sticky='e', padx=5, pady=5)
    entry_idx = tk.Entry(app)
    entry_idx.grid(row=0, column=1, sticky='we', padx=5, pady=5)
    app.grid_columnconfigure(1, weight=1)
    
    tk.Label(app, text="PN:").grid(row=1, column=0, sticky='e', padx=5, pady=5)
    entry_pn = tk.Entry(app)
    entry_pn.grid(row=1, column=1, sticky='we', padx=5, pady=5)
    app.grid_columnconfigure(2, weight=1)
    
    tk.Label(app, text="HW Version:").grid(row=2, column=0, sticky='e', padx=5, pady=5)
    entry_hw = tk.Entry(app)
    entry_hw.grid(row=2, column=1, sticky='we', padx=5, pady=5)
    app.grid_columnconfigure(3, weight=1)
    
    tk.Label(app, text="SW Version:").grid(row=3, column=0, sticky='e', padx=5, pady=5)
    entry_sw = tk.Entry(app)
    entry_sw.grid(row=3, column=1, sticky='we', padx=5, pady=5)
    app.grid_columnconfigure(4, weight=1)
    
    tk.Label(app, text="MFG_SW Version:").grid(row=4, column=0, sticky='e', padx=5, pady=5)
    entry_mfgsw = tk.Entry(app)
    entry_mfgsw.grid(row=4, column=1, sticky='we', padx=5, pady=5)
    app.grid_columnconfigure(5, weight=1)
    
    tk.Label(app, text="Production Image:").grid(row=5, column=0, sticky='e', padx=5, pady=5)
    entry_pr = tk.Entry(app)
    entry_pr.grid(row=5, column=1, sticky='we', padx=5, pady=5)
    app.grid_columnconfigure(6, weight=1)
    
    tk.Label(app, text="Shipping Image:").grid(row=6, column=0, sticky='e', padx=5, pady=5)
    entry_sp = tk.Entry(app)
    entry_sp.grid(row=6, column=1, sticky='we', padx=5, pady=5)
    app.grid_columnconfigure(7, weight=1)
    
    tk.Label(app, text="Remark").grid(row=7, column=0, sticky='e', padx=5, pady=5)
    entry_rm = tk.Entry(app)
    entry_rm.grid(row=7, column=1, sticky='we', padx=5, pady=5)
    app.grid_columnconfigure(8, weight=1)
    
    tk.Label(app, text="Bootloader").grid(row=8, column=0, sticky='e', padx=5, pady=5)
    entry_bl = tk.Entry(app)
    entry_bl.grid(row=8, column=1, sticky='we', padx=5, pady=5)
    app.grid_columnconfigure(9, weight=1)
    
    tk.Label(app, text="Last Download File Name").grid(row=9, column=0, sticky='e', padx=5, pady=5)
    entry_sw_date = tk.Entry(app)
    entry_sw_date.grid(row=9, column=1, sticky='we', padx=5, pady=5)
    app.grid_columnconfigure(10, weight=1)
    
    tk.Label(app, text="SW Build Date").grid(row=10, column=0, sticky='e', padx=5, pady=5)
    entry_ldf = tk.Entry(app)
    entry_ldf.grid(row=10, column=1, sticky='we', padx=5, pady=5)
    app.grid_columnconfigure(11, weight=1)
    
    tk.Label(app, text="Model").grid(row=11, column=0, sticky='e', padx=5, pady=5)
    entry_model = tk.Entry(app)
    entry_model.grid(row=11, column=1, sticky='we', padx=5, pady=5)
    app.grid_columnconfigure(12, weight=1)
    
    tk.Label(app, text="Work Order").grid(row=12, column=0, sticky='e', padx=5, pady=5)
    entry_wo = tk.Entry(app)
    entry_wo.grid(row=12, column=1, sticky='we', padx=5, pady=5)
    app.grid_columnconfigure(13, weight=1)
    
    # Bảng Treeview hiển thị kết quả
    columns = ["IDX","PN", "HW", "SW" , "MFG_SW", "DATATIME", "EMPNO", "REMARK", "Production Image", "Shipping Image", "Bootloader Version", "SW Build Date", "Last Download File Name", "Model", "Work Order"]
    tree = ttk.Treeview(app, columns=columns, show='headings')
    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=150, anchor='center')
    tree.grid(row=13, column=0, columnspan=3, sticky='nsew', padx=10, pady=10)

    scrollbar = ttk.Scrollbar(app, orient='vertical', command=tree.yview)
    tree.configure(yscroll=scrollbar.set)
    scrollbar.grid(row=14, column=3, sticky='ns')

    app.grid_rowconfigure(15, weight=1)
    app.grid_columnconfigure(16, weight=1)

    # Hàm tìm kiếm theo PN
    def search_pn():
        faulty = is_faulty.get()
        if faulty:
            table = 'VersionControl_VRY'
        else:
            table = 'VersionControl'
        pn = entry_pn.get().strip()
        if not pn:
            messagebox.showwarning("PN", "Please Input PN.")
            return

        # Xóa bảng cũ
        for item in tree.get_children():
            tree.delete(item)

        # Tìm dữ liệu
        rows = search_by_pn(pn, table)

        if not rows:
            messagebox.showinfo("Not Found", f"Not Found PN: {pn}")
        else:
            for row in rows:
                print(row)
                dt = row.DATATIME
                values = (row.idx, row.PN, row.HW, row.SW, row.MFGSW, str(dt), row.EMPNO, row.REMARK, row.PRODUCTION_IMAGE, row.SHIPPING_IMAGE, row.BOOTLOADER, row.SW_BUILD_DATE, row.LAST_DLOAD_FILE, row.MODEL, row.WORK_ORDER)
                tree.insert('', 'end', values=values)
        
        if rows:
            # Tìm dòng có idx lớn nhất
            row_latest = max(rows, key=lambda r: r.idx)

            # Điền dữ liệu vào các Entry tương ứng
            entry_idx.delete(0, tk.END)
            entry_idx.insert(0, row_latest.idx)

            entry_pn.delete(0, tk.END)
            entry_pn.insert(0, row_latest.PN)

            entry_hw.delete(0, tk.END)
            entry_hw.insert(0, row_latest.HW)

            entry_sw.delete(0, tk.END)
            entry_sw.insert(0, row_latest.SW)

            entry_mfgsw.delete(0, tk.END)
            entry_mfgsw.insert(0, row_latest.MFGSW)

            entry_pr.delete(0, tk.END)
            entry_pr.insert(0, row_latest.PRODUCTION_IMAGE)

            entry_sp.delete(0, tk.END)
            entry_sp.insert(0, row_latest.SHIPPING_IMAGE)

            entry_rm.delete(0, tk.END)
            entry_rm.insert(0, row_latest.REMARK)

            entry_bl.delete(0, tk.END)
            entry_bl.insert(0, row_latest.BOOTLOADER)

            entry_sw_date.delete(0, tk.END)
            entry_sw_date.insert(0, row_latest.SW_BUILD_DATE)

            entry_ldf.delete(0, tk.END)
            entry_ldf.insert(0, row_latest.LAST_DLOAD_FILE)

            entry_model.delete(0, tk.END)
            entry_model.insert(0, row_latest.MODEL)
            
            entry_wo.delete(0, tk.END)
            entry_wo.insert(0, row_latest.WORK_ORDER)
    
    def getdata():
        pn = entry_pn.get().strip()
        hw = entry_hw.get().strip()
        sw = entry_sw.get().strip()
        pr = entry_pr.get().strip()
        sp = entry_sp.get().strip()
        rm = entry_rm.get().strip()
        mfgsw = entry_mfgsw.get().strip()
        bl = entry_bl.get().strip()
        sw_date = entry_sw_date.get().strip()
        ldf = entry_ldf.get().strip()
        model = entry_model.get().strip()
        wo = entry_wo.get().strip()

        if not pn:
            messagebox.showwarning("PN", "Please Input PN")
            return
        if not hw:
            messagebox.showwarning("HW", "Please Input HW")
            return
        if not sw:
            messagebox.showwarning("SW", "Please Input SW")
            return
        if not pr:
            messagebox.showwarning("Production Image", "Please Input Production Image")
            return
        if not sp:
            messagebox.showwarning("Shipping Image", "Please Input Shipping Image")
            return
        if not mfgsw:
            messagebox.showwarning("MFG_SW", "Please Input MFG_SW")
            return
        if not bl:
            messagebox.showwarning("Bootloader Version", "Please Input Bootloader Version")
            return
        if not sw_date:
            messagebox.showwarning("SW Build Date", "Please Input SW Build Date")
            return
        if not ldf:
            messagebox.showwarning("Last Download File Name", "Please Input Last Download File Name")
            return
        if not model:
            messagebox.showwarning("Model", "Please Input Model")
            return
        if not wo:
            messagebox.showwarning("Work Order", "Please Input Work Order")
            return
        
        return (pn, hw, sw, rm, empno, pr, sp, mfgsw, bl, sw_date, ldf, model, wo)
    
    # 👉 Hàm xử lý upload
    def handle_upload():
        faulty = is_faulty.get()
        if faulty:
            table = 'VersionControl_VRY'
        else:
            table = 'VersionControl'
        result = getdata()
        if result:
            pn, hw, sw, rm, empno, pr, sp, mfgsw, bl, sw_date, ldf, model, wo = result
            upload_record(pn, hw, sw, rm, empno, pr, sp, mfgsw, bl, sw_date, ldf, model, wo, table)
            messagebox.showinfo("Upload Success", f"Upload Success PN = {pn}\nHW = {hw}\nSW = {sw}\nMFG_SW = {mfgsw}\nBootloader = {bl}\nProduction_Image = {pr}\nShipping_Image = {sp}\nSW_Build_Date = {sw_date}\nLast_Dload_Filename = {ldf}\nModel = {model}\nWork Order = {wo}")
            
    # 👉 Hàm xử lý delete
    def handle_delete():
        faulty = is_faulty.get()
        if faulty:
            table = 'VersionControl_VRY'
        else:
            table = 'VersionControl'
        idx = entry_idx.get().strip()
        if not idx:
            messagebox.showwarning("ID", "Please Input (idx)")
            return

        confirm = messagebox.askyesno("Delete", f"Are you sure you want to delete idx = {idx}?")
        if confirm:
            delete_record(idx, table)
            messagebox.showinfo("Deleted", f"Deleted idx = {idx}!")
        else:
            messagebox.showinfo("Canceled", "Canceled!")

    # 👉 Hàm xử lý update
    def handle_update():
        faulty = is_faulty.get()
        if faulty:
            table = 'VersionControl_VRY'
        else:
            table = 'VersionControl'
        idx = entry_idx.get().strip()
        if not idx:
            messagebox.showwarning("ID", "Please Input (idx)")
            return
        result = getdata()
        if result:
            pn, hw, sw, rm, empno, pr, sp, mfgsw, bl, wo = result
            update_record(pn, hw, sw, rm, mfgsw, pr, sp, bl, idx, wo, table)
            messagebox.showinfo("Update Success", f"Update Success IDX = {idx} PN = {pn}\nHW = {hw}\nSW = {sw}\nMFG_SW = {mfgsw}\nBootloader = {bl}\nProduction_Image = {pr}\nShipping_Image = {sp}\nSW_Build_Date = {sw_date}\nLast_Dload_Filename = {ldf}\nModel = {model}\nWork Order = {wo}")
    
    def Upload():
        handle_upload()
        search_pn()
    
    def Delete():
        handle_delete()
        search_pn()
    
    def Update():
        handle_update()
        search_pn()
    
    
    tk.Button(app, text="Find", command=search_pn).grid(row=1, column=2, padx=5, pady=5)
    
    # Đổi mật khẩu
    tk.Button(app, text="Change Password", command=lambda: show_change_pw(empno)).grid(row=5, column=2, padx=5, pady=10)
    if purview == '1':
        tk.Button(app, text="Upload", command=Upload).grid(row=2, column=2, padx=5, pady=10)
        tk.Button(app, text="Update", command=Update).grid(row=3, column=2, padx=5, pady=10)
        if Dept == 'Admin':
            tk.Button(app, text="Delete", command=Delete).grid(row=4, column=2, padx=5, pady=10)

    app.mainloop()