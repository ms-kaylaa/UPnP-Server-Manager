import tkinter as tk

numbersonly = None

def register(window:tk.Tk):
    global numbersonly

    def _numbersonly(char:str):
        return char.isdigit() or char == ""
    numbersonly = window.register(_numbersonly)