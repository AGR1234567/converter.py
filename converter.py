from tkinter import*

window = Tk()

def from_kg():
    gram = float(ew_value.get()) * 1000
    lb = float(ew_value.get()) * 2.20462
    oz = float(ew_value.get()) * 35.274
    ge.delete('1.0', END)
    ge.insert(END, gram)
    pe.delete('1.0', END)
    pe.insert(END, lb)
    oe.delete('1.0', END)
    oe.insert(END, oz)

ew = Label(window, text = 'Enter weight in Kgs')#
ew_value = StringVar()
ewe = Entry(window, textvariable = ew_value)
c = Button(window, text = 'Convert', command = from_kg)
g = Label(window, text = 'Grams')
p = Label(window, text =  'Pounds')
o = Label(window, text = 'Ounces')
ge = Text(window, height = 1, width = 20)
pe = Text(window, height = 1, width = 20)
oe = Text(window, height = 1, width = 20)
ew.grid(row = 0, column = 0)
ewe.grid(row = 0, column = 1)
c.grid(row = 0, column = 2)
g.grid(row = 1, column = 0)
p.grid(row = 1, column = 1)
o.grid(row = 1, column = 2)
ge.grid(row = 2, column = 0)
pe.grid(row = 2, column = 1)
oe.grid(row = 2, column = 2)

window.mainloop()