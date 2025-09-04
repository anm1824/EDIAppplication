import tkinter as tk
from tkinter import filedialog as fd, scrolledtext as st, messagebox as mb, simpledialog
import time as t
from tkinter import ttk

content = ""
text_area = ""
file_details = ""

def uploadFile():
    filepath =  fd.askopenfilename(title="Open EDI File", filetypes=[("All Files", "*")])

    if filepath:
        #print(f"File Uploaded: {filepath}")
        processFile(filepath)

def processFile(filepath):
    global content
    with open(filepath, 'r') as file:
        content = file.read()

    text_area.delete(1.0, tk.END)
    text_area.insert(tk.END, content)
    return content

def getDelimiters():
    global content
    mb.showinfo("Delimiters ", "\n Element Delimiter is  [" + content[3:4] + "]" + "\n Segment Delimiter is  [" + content[105:106] + "]"  + "\n Sub-element Delimiter is  [" + content[104:105] + "]")

def clearTextArea():
    global text_area
    text_area.delete(1.0, tk.END)

def getFileDetails():
    
    # ISA Details
    
    segments = content.split(content[105:106])
    isa_elements = segments[0].split(content[3:4])
    gs_elements = segments[1].split(content[3:4])
    st_elements = segments[2].split(content[3:4])


    child1 = tk.Tk()
    child1.title("EDI File Details")
    child1.geometry("500x700")
    
    editree = ttk.Treeview(child1, columns=("ISA","GS","ST"), show = "headings")
    editree.heading("ISA", text="ISA Segment")
    editree.heading("GS", text="GS Segment")
    editree.heading("ST", text="ST Segment")

    editree.pack(expand=True)

    editree.insert("", "end", values=(f"Sender ID : {isa_elements[6]}", f"Sender ID : {gs_elements[2]}", f"Document Type : {st_elements[1]}"))
    editree.insert("", "end", values=(f"Receiver ID : {isa_elements[8]}", f"Receiver ID : {gs_elements[3]}", f"Control Number : {st_elements[2]}"))
    editree.insert("", "end", values=(f"Control Number : {isa_elements[13]}", f"Control Number : {gs_elements[6]}", ""))
    editree.insert("", "end", values=(f"Version : {isa_elements[12]}", f"Version : {gs_elements[8]}"))
    editree.insert("", "end", values=(f"TestProd Flag : {isa_elements[15]}", "",""))
    editree.insert("", "end", values=(f"File Creation Date : {isa_elements[9]}", "",""))
    editree.insert("", "end", values=(f"File Creation Time : {isa_elements[10]}", "",""))

    #text_area_child1 = st.ScrolledText(child1, width=100, height=100, wrap=tk.WORD)
    #text_area_child1.pack()
    #text_area_child1.insert(tk.END, file_details)

    #text_area.delete(1.0,tk.END)
    #text_area.insert(tk.END, file_details,"high")
    #text_area.tag_config("high", background="yellow")

def findText(event=None):
    search_term = simpledialog.askstring("Find", "Enter text to find:")
    if search_term:
        # Remove previous highlights
        text_area.tag_remove("highlight", "1.0", tk.END)

        start_pos = "1.0"
        while True:
            start_pos = text_area.search(search_term, start_pos, stopindex=tk.END)
            if not start_pos:
                break
            end_pos = f"{start_pos}+{len(search_term)}c"
            text_area.tag_add("highlight", start_pos, end_pos)
            text_area.tag_config("highlight", background="yellow", foreground="black")
            start_pos = end_pos
    else:
        mb.showinfo("Result not Found", "Enter valid text to search")

def updateClock():
    curr_time = t.strftime("%H:%M:%S")
    clock_label.config(text=curr_time, bg="white", fg="black", font=("Arial Black", 10))
    root.after(1000,updateClock)

def ediApp():

# Application Window Creation
    global root
    root = tk.Tk()
    root.title("EDI File Processor")
    root.geometry("800x600")

# Clock Label Creation
    global clock_label
    clock_label = tk.Label(root, text="")
    clock_label.pack()
    clock_label.place(relx=0.01, rely=0.05)

# Text Area Creation
    global text_area
    text_area = st.ScrolledText(root, width=70, height=30, wrap=tk.WORD)
    text_area.pack()
    #text_area.place(relx=0.01, rely=0.1, anchor='w')

# Upload Button Creation
    upload_btn = tk.Button(root, text="Upload File", command=uploadFile)
    upload_btn.pack()

# Fetch Delimiters Button Creation
    getDelimiter_btn = tk.Button(root, text="Fetch Delimiters", command=getDelimiters)
    getDelimiter_btn.pack()

# Fetch File Details Button Creation
    getFileDetails_btn = tk.Button(root, text="Fetch File Summary", command=getFileDetails)
    getFileDetails_btn.pack()

# Find text feature Creation
    root.bind("<Control-f>", findText)

# Calling Clock function
    updateClock()

# Calling Main Loop (This keeps the app alive and interactive. Without this the app would appear and immediately close)
    root.mainloop()

# Calling Main Application when the python file is executed
if __name__ == "__main__":
    ediApp()



# TO MAKE THIS PYTHON SCRIPT AN EXECUTABLE FILE, DO THE FOLLOWING IN CMD TERMINAL :

#    1. Run "pip install pyinstaller" to install pyinstaller package
#    2. Navigate to the folder where this python file is stored using "cd <path of the folder>" (You can skip this if you have opened terminal in the same folder)
#    3. Run "pyinstaller --onefile --windowed ediapp2.py"
#    4. The exe file wiill get created in the same folder under the sub-folder named "dist"