import tkinter as tk
from compressmodule import compress,decompress
def compression(i,o):
    compress(i,o)
def decompression(i,o):
    decompress(i,o)

window=tk.Tk()
window.title("Compression Engine")
window.geometry("600x400")

input_entry=tk.Entry(window)
output_entry=tk.Entry(window)

input_label=tk.Label(window,text="File to be compressed")
output_label=tk.Label(window,text="File to be decompressed")

#for DeCompression
inputD_entry=tk.Entry(window)
outputD_entry=tk.Entry(window)
inputD_label=tk.Label(window,text="File to be decompressed")
outputD_label=tk.Label(window,text="Decompressed File")
deCompress_button=tk.Button(window,text="Decompress",command=lambda:decompression(inputD_entry.get(),outputD_entry.get()))
deCompress_button.grid(row=6,column=1)
inputD_entry.grid(row=4,column=1)
outputD_entry.grid(row=5,column=1)
inputD_label.grid(row=4,column=0)
outputD_label.grid(row=5,column=0)


compress_button=tk.Button(window,text="Compress",command=lambda:compression(input_entry.get(),output_entry.get()))

input_label.grid(row=0,column=0)
input_entry.grid(row=0,column=1)
output_label.grid(row=1,column=0)
output_entry.grid(row=1,column=1)
compress_button.grid(row=2,column=1)








window.mainloop()