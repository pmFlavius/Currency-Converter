import requests
import tkinter as tk

def ConvertorValutar(mb,mt,suma):
    print('Convertor Valutar')
    moneda_baza=mb.upper()
    moneda_tinta=mt.upper()
    

    url=f"https://api.exchangerate-api.com/v4/latest/{moneda_baza}"

    raspuns=requests.get(url)

    if raspuns.status_code == 200:
        date=raspuns.json()

        rate= date['rates']

        if moneda_tinta in rate:
            curs=rate[moneda_tinta]
            suma_noua=suma*curs

            return f"Curs valutar: 1{moneda_baza}={curs}{moneda_tinta}\nSuma: {suma} din {moneda_baza} = {suma_noua}{moneda_tinta}"
        else:
            return 'Eroare: Moneda nu a fost gasita'
    else:
        return f"Eroare {raspuns.status_code}"


def main():
    root = tk.Tk()
    root.title("Convertor Valutar")
    root.geometry("800x650")

    root.grid_columnconfigure(0, weight=1)

    label = tk.Label(root, text="Convertor Valutar", font=("Arial", 26, "bold"))
    label.grid(row=0, column=0, pady=(50, 40))

    label_moneda_baza = tk.Label(root, text="Introdu moneda de baza:", font=("Arial", 12))
    label_moneda_baza.grid(row=1, column=0, pady=(10, 5))

    casuta_input1 = tk.Entry(root, width=25, font=("Arial", 14))
    casuta_input1.grid(row=2, column=0, pady=(0, 20))

    label_moneda_tinta = tk.Label(root, text="Introdu moneda tinta:", font=("Arial", 12))
    label_moneda_tinta.grid(row=3, column=0, pady=(10, 5))

    casuta_input2 = tk.Entry(root, width=25, font=("Arial", 14))
    casuta_input2.grid(row=4, column=0, pady=(0, 20))

    label_suma = tk.Label(root, text="Introdu suma:", font=("Arial", 14, "bold"))
    label_suma.grid(row=5, column=0, pady=(30, 5))

    casuta_suma = tk.Entry(root, width=20, font=("Arial", 16), justify="center")
    casuta_suma.grid(row=6, column=0, pady=(0, 40))

    def f_buton_convert():
        mb=casuta_input1.get()
        mt=casuta_input2.get()
        suma_text=casuta_suma.get()

        try:
            suma=float(suma_text)
            text_rezultat=ConvertorValutar(mb,mt,suma)
            culoare="green"
            if "Eroare" in text_rezultat:
                culoare="red"

            label_rezultat.config(text=text_rezultat,fg=culoare)

        except ValueError:
            label_rezultat.config(text="Eroare: Introdu o suma valida",fg="red")


    buton_convert = tk.Button(
        root, 
        text="CONVERT", 
        font=("Arial", 14, "bold"), 
        bg="green", 
        fg="white", 
        width=15,
        cursor="hand2",
        command=f_buton_convert
    )
    buton_convert.grid(row=7, column=0, pady=(0, 50))

    label_rezultat = tk.Label(root, text="", font=("Arial", 16, "bold"), justify="center")
    label_rezultat.grid(row=8, column=0, pady=(0, 20))

    root.mainloop()

if __name__=='__main__':
    main()