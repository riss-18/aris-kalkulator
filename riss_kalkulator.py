import tkinter

button_values = [
    ["AC","+/-","C","+"],
    ["7", "8", "9", "-"],
    ["4", "5", "6", ":"],
    ["1", "2", "3", "x"],
    [".", "0", " ", "="]
]

right_symbol = ["+","-",":","x","="]
top_symbol = ["AC","+/-","C"]

row_count = len(button_values) #jumlah baris: 5
column_count = len(button_values[0]) #jumlah kolom: 4

color_light_grey = "#D4D4D2"
color_cyan = "#00FFFF"
color_blue = "#0043D3"
color_dark_liver = "#505050"
color_white = "white"

#setup jendela
window = tkinter.Tk() #buat jendela
window.title("019 calculator")
window.resizable(False, False)

frame = tkinter.Frame(window)
label = tkinter.Label(frame, text="0", font=("arial", 45), background=color_blue,
                       foreground=color_white, anchor="e", width=column_count)

label.grid(row=0, column=0, columnspan=column_count, sticky="we")

# label untuk menampilkan operasi
label_operasi = tkinter.Label(frame, text="", font=("arial", 20), background=color_blue,
                               foreground=color_white, anchor="e", width=column_count)
label_operasi.grid(row=1, column=0, columnspan=column_count, sticky="we")

for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        # lewati placeholder kosong (tanda spasi)
        if value == " ":
            continue

        base_width = column_count-1
        btn_width = base_width
        if value == "=":
            btn_width = base_width * 2 + 1

        button = tkinter.Button(frame, text=value, font=("Arial", 30),
                                width=btn_width, height=1,
                                command=lambda value=value: button_clicked(value))
        if value in top_symbol:
            button.config(foreground=color_dark_liver, background=color_light_grey)
        elif value in right_symbol:
            button.config(foreground=color_white, background=color_cyan)
        else:
            button.config(foreground=color_white, background=color_blue)

        # Jika '=' berada di kolom paling kanan, tempatkan di kolom sebelumnya
        # dan span dua kolom sehingga mengisi kotak kosong di sampingnya.
        if value == "=" and column > 0:
            button.grid(row=row+2, column=column-1, columnspan=2, sticky="we")
        else:
            button.grid(row=row+2, column=column, sticky="we")

frame.pack()
#operasi: A+B, A-B, A*B, A/B
A = 0
operator = None
B = None

def clear_all():
    global A, B, operator
    A = "0"
    operator = None
    B = None

def remove_zero_decimal(num):
    # Batasi hasil ke 3 angka di belakang koma
    num = round(num, 3)
    if num % 1 == 0:
        num = int(num)
    return str(num)

def button_clicked(value):
    global right_symbol, top_symbol, label, label_operasi, A, B, operator
    
    if value in right_symbol:
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)

                if operator == "+":
                    label["text"] = remove_zero_decimal(numA + numB)
                elif operator == "-":
                    label["text"] = remove_zero_decimal(numA - numB)
                elif operator == "x":
                    label["text"] = remove_zero_decimal(numA * numB)
                elif operator == ":":
                    label["text"] = remove_zero_decimal(numA / numB)

                label_operasi["text"] = ""
                clear_all()

        elif value in "+-x:":
            if operator is not None:
                A = label["text"]
                label["text"] = "0"
                B = "0"
            else:
                A = label["text"]
                label["text"] = "0"

            operator = value
            label_operasi["text"] = f"{A} {operator}"

    elif value in top_symbol:
        if value == "AC":
            clear_all()
            label["text"] = "0"
            label_operasi["text"] = ""
            
        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)
        
        elif value == "C":
            # Hapus satu karakter dari belakang (tombol tampil sebagai 'C')
            text = label["text"]
            if len(text) > 1:
                label["text"] = text[:-1]
            else:
                label["text"] = "0"
    else: #angka atau tanda lainnya
        if value ==  ".":
            if value not in label["text"]:
                label["text"] += value
        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value #ganti 0
            else :
                label["text"] += value #tambah angka
            


#pusatkan jendela
window.update() #perbarui jendela dengan ukuran baru
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height))

window.mainloop()