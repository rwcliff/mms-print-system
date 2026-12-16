import tkinter as tk
from tkinter import ttk
from tkinterdnd2 import TkinterDnD, DND_FILES
import gcode_lib as gl
import json
import requests

BASE_URL = "http://127.0.0.1:8080"
TOKEN = "pcl_ekZJ24R5crV4q9IdVIexyL_4gBcrZIZIK88jSdQsVNDJF3PcwrCH6IDCoB5yqJm3c24cwqNO"

def get_avalible_printers(reqs: dict[str, str]) :
    devices = requests.get(
        BASE_URL+"/api/v1/devices",
        headers={
          "Authorization": "Bearer " + TOKEN
        }
    ).json()
    for printer in devices["items"] :
        if printer["model"] == reqs["model"]:
            if printer["state"]["/state"] == "IDLE" :
                print("yeah")
    
    

def main():
    # init and config
    ui = TkinterDnD.Tk()
    ui.title("MMS AutoPrint")
    _ = ui.configure(background="#fcfcfc")
    # ui layout
    notebook = ttk.Notebook()
    notebook.pack()
    dropframe = ttk.Frame(notebook)
    viewframe = ttk.Frame(notebook)
    dropzone = tk.Label(dropframe, text="Drop BGCODE file here!")
    dropzone.pack()
    def on_enter(event):
        dropzone.config(bg="#d7ecff")           # highlight while files hover over the zone
        return event.action

    def on_leave(event):
        dropzone.config(bg="#f4f7fb")
        return event.action

    def on_drop(event):
        dropzone.config(bg="#f4f7fb")
        for path in ui.tk.splitlist(event.data):
            # path is the path to the dropped file
            gcode = gl.load(path)
            # M682.1: nozzle (P0.4 A0 F1)
            # M682.3: machine type (MK3.9S)
            # M682.6: tech addons (Input Shaper)
            reqs = {}
            for line in gcode.lines[0:63]:
                #print(line.raw)
                if "M862.1" in line.raw:
                    reqs["nozzle"] = line.raw.split(" ")[1]
                if "M862.3" in line.raw:
                    reqs["model"] = line.raw.split("\"")[1]
            print(reqs)
            devices = get_avalible_printers(reqs)
        return event.action

    dropzone.drop_target_register(DND_FILES)
    dropzone.dnd_bind("<<DropEnter>>", on_enter)
    dropzone.dnd_bind("<<DropLeave>>", on_leave)
    dropzone.dnd_bind("<<Drop>>", on_drop)
    dropframe.pack()
    viewframe.pack()
    notebook.add(dropframe, text="File Selection")
    notebook.add(viewframe, text="View File")    
    ui.mainloop()    

main()
