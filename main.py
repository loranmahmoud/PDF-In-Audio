import threading
import tkinter as tk
from pathlib import Path
from tkinter import messagebox
from tkinter.filedialog import askopenfilename
from tkinter.scrolledtext import ScrolledText
import PyPDF2
import pyttsx3

running = False
text = ""
file = ""



def play_audio(text):
    global running

    player = pyttsx3.init()
    player.say(text)
    player.startLoop(False)

    while player.isBusy():
        player.iterate()

        if not running:
            player.stop()
            break

    player.endLoop()
    running = False

def start_audio():
    global running

    if running or not text.strip():
        return

    running = True

    thread1 = threading.Thread(target=play_audio, args=(text,), daemon=True)
    thread1.start()
    

def stop_audio():
    global running
    running = False



def select_pdf():
    global running
    global text
    global file
    running = False
    
    book = askopenfilename(
    title="PDF auswählen",
    filetypes=[("PDF-Dateien", "*.pdf")])
    
    file = Path(book).name
    filename.config(text=f"Dateiname:  {file}")
        
    if not book:
        messagebox.showerror("Fehler", "Kein PDF ausgewählt")
        return
        
    pdfreader = PyPDF2.PdfReader(book)
    pages = len(pdfreader.pages)
    
    page_label.config(text=f"Seitenanzahl: {pages}")
        
    antwort = messagebox.askyesno("Wiedergabe", "Möchtest du die PDF abspielen?")
        
    if antwort:
        text = ""

        for num in range(pages):
            page = pdfreader.pages[num]
            text = page.extract_text() or ""
            text += text + "\n"

        result_box.config(state="normal")
        result_box.delete("1.0", tk.END)
        show_text(text)
        result_box.config(state="disabled")

        running = True

        thread1 = threading.Thread(target=play_audio, args=(text,), daemon=True)
        thread1.start()
             

window = tk.Tk()
window.geometry("720x650")
window.title("PDF in Audio")


logo_path = Path(__file__).with_name("logo.png")
logo = tk.PhotoImage(file=str(logo_path))
window.iconphoto(True, logo)
header = tk.Frame(window)
header.pack(pady=20)
small_logo = logo.subsample(8, 8)

tk.Label(header, image=small_logo).pack(side="left", padx=10)

tk.Label(
    header,
    text="PDF in Audio",
    font=("Arial", 20, "bold")
).pack(side="left")


def show_text(text):
    result_box.insert(tk.END, text)


tk.Button(window, text="PDF auswählen", command=select_pdf).pack(pady=5)



button_frame = tk.Frame(window)
button_frame.pack(pady=5)
tk.Button(button_frame, text="Starten", command=start_audio).pack(side="left", padx=5)
tk.Button(button_frame, text="Stoppen", command=stop_audio).pack(side="left", padx=5)

filename = tk.Label(window, text="Dateiname: ", font=("Aerial", 10))
filename.pack(pady=5)

page_label = tk.Label(window, text="Seitenanzahl: 0", font =("Aerial", 10))
page_label.pack(padx=5)

result_box = ScrolledText(window, height=15, width=60)
result_box.pack(padx=10, pady=10)



window.mainloop()