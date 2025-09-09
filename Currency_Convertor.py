from tkinter import Tk, ttk
from tkinter import *

from PIL import Image, ImageTk

import requests
import json

# colours
cor0 = "#FFFFFF"  # white
cor1 = "#333333"  # black
cor2 = "#EB5D51"  # red

window = Tk()
window.geometry('600x320')
window.title('Convertor')
window.configure(bg=cor0)
window.resizable(height = False, width = False)

# frames
top = Frame(window,width=300,height=60,bg=cor2)
top.grid(row=0, column=0)

main = Frame(window,width=300,height=260,bg=cor0)
main.grid(row=1, column=0)

def convert():
 url = "https://currency-converter18.p.rapidapi.com/api/v1/convert"

 currency_1 = combo1.get()
 currency_2 = combo2.get()
 amount = value.get()

 querystring = {"from":currency_1,"to":currency_2,"amount":amount}

 if currency_2 == "USD":
  symbol = "$"
 elif currency_2 == "CAD":
  symbol = "CA $"
 elif currency_2 == "EUR":
  symbol = "€"
 elif currency_2 == "INR":
  symbol = "₹"
 elif currency_2 == "BRL":
  symbol = "R$"
 elif currency_2 == "THB":
  symbol = "฿"
 elif currency_2 == "SAR":
  symbol = " ر.س"
 elif currency_2 == "ZAR":
  symbol = "R"
 elif currency_2 == "MMK":
  symbol = "K"
 elif currency_2 == "AUD":
  symbol = "AU $"
 elif currency_2 == "CNY":
  symbol = "¥"
 elif currency_2 == "QAR":
  symbol = "ريال قطري"
 elif currency_2 == "JPY":
  symbol = "¥"

 headers = {
	"X-RapidAPI-Key": "54938fc52bmshdb6a95f97d87cd0p1d7a60jsn23a14931ea54",
	"X-RapidAPI-Host": "currency-converter18.p.rapidapi.com"
 }

 response = requests.get(url, headers=headers, params=querystring)

 data = json.loads(response.text)
 converted_amount = data["result"]["convertedAmount"]
 formatted = symbol + " {:,.2f}".format(converted_amount)

 result['text'] = formatted

 print(converted_amount,formatted)

# top frame

icon = Image.open('icon.png')
icon = icon.resize((40,40))
icon = ImageTk.PhotoImage(icon)
app_name = Label(top, image = icon, compound = LEFT,text = "Currency Convertor", height = 5, padx=13, pady = 30, anchor=CENTER, font = ('Arial 16 bold'), bg = cor2, fg = cor0)
app_name.place(x=0,y=0)

# main frame
result = Label(main,compound = LEFT,text = " ",width =16, height = 2, padx=2, pady = 7,relief = "solid" ,anchor=CENTER, font = ('Ivy 15 bold'), bg = cor0, fg = cor1)
result.place(x=50,y=10)

currency = ['CAD','USD','EUR','INR','BRL','THB','SAR','ZAR','MMK','AUD','CNY','QAR','JPY']

from_label = Label(main,compound = LEFT,text = "From",width =8, height = 1, padx=0, pady = 0,relief = "flat" ,anchor=NW, font = ('Ivy 10 bold'), bg = cor0, fg = cor1)
from_label.place(x=48,y=90)

combo1 = ttk.Combobox(main, width= 8, justify = CENTER, font=('Ivy 12 bold'))
combo1['values'] = (currency)
combo1.place(x = 50,y = 115)

to_label = Label(main,compound = LEFT,text = "To",width =8, height = 1, padx=0, pady = 0,relief = "flat" ,anchor=NW, font = ('Ivy 10 bold'), bg = cor0, fg = cor1)
to_label.place(x=158,y=90)

combo2 = ttk.Combobox(main, width= 8, justify = CENTER, font=('Ivy 12 bold'))
combo2['values'] = (currency)
combo2.place(x = 160,y = 115)

value = Entry(main, width= 22, justify = CENTER, font=('Ivy 12 bold'),relief=SOLID)
value.place(x=50,y=155)

button = Button(main, text = "Convertor",width = 19,padx = 5,height = 1,bg = cor2, fg = cor0, font = ('Ivy 12 bold'),command = convert)
button.place(x=50,y= 210)

window.mainloop()