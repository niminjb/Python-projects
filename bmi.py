from tkinter import *
root=Tk()
label=Label(root,text ='BMI',fg='red')
label.pack()
root.geometry('2560x1600')

global h
global w
height=DoubleVar()
weight=DoubleVar()
h=Entry(root,textvariable=height)
h.insert(0,'enter height')

h.pack()
w=Entry(root,textvariable=weight)
w.insert(0,'enter weight')
w.pack()
def change():
	
	bmi=weight.get()/((height.get()*height.get())*0.0001)
	output.config(text='bmi is'+str(bmi))

	
	
	
	
	
	
b=Button(root,text='click here to find BMI',command=change)
b.pack()
output=Label(root)
output.pack()
	
root.mainloop()
