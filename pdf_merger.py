import tkinter as tk
from tkinter import filedialog, messagebox
from PyPDF2 import PdfWriter
import os

def merge_pdfs():
    # 1. Select Multiple Files
    file_paths = filedialog.askopenfilenames(
        title="Select PDF files to merge",
        filetypes=[("PDF files", "*.pdf")]
    )
    
    if not file_paths:
        return  # User cancelled

    # 2. Select Destination
    m = merged_file_name.get()
    output_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        
        initialfile=m+".pdf",
        title="Save Merged PDF As"
    )

    if not output_path:
        return

    try:
        merger = PdfWriter()
        for pdf in file_paths:
            merger.append(pdf)
        
        with open(output_path, "wb") as f:
            merger.write(f)
        
        merger.close()
        messagebox.showinfo("Success", f"Merged PDF saved to:\n{output_path}")
    
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {e}")

# --- GUI Setup ---
root = tk.Tk()
root.title("PDF Merger Tool")
root.geometry("300x150")

label1 = tk.Label(root, text="Merge Multiple PDFs into One", pady=20)
label1.pack()

merge_button = tk.Button(
    root, 
    text="Select & Merge PDFs", 
    command=merge_pdfs,
    bg="#0bd400", 
    fg="white", 
    padx=10, 
    pady=5
)
merge_button.pack()

merged_file_name = tk.Entry(root, text='Enter a file name')
merged_file_name.pack()

root.mainloop()