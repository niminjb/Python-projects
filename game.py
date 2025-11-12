from random import randint

from tkinter import *

def dice ():
	systemnum=randint(1,6)
	return systemnum
n=0
def check():
	checknum=str(dice())
	num=h.get()
	global n
	
	if checknum == num :
		out='green'
		result='You Won '
		
		n=0

	else:
	
		n+=1
		
		if n<3:
			out = 'yellow'
			
			result='Try Again'
			
		elif n==3:
			result='You lost '
			out='red'
		
	output=Label(root,text=result,fg=out,bg='black').grid(column=11,row=12 )
		
root=Tk()

lab=Label(root,text='                                                            ',bg='black').grid(row=0,column=0)

label=Label(root,text='GAME :  GUESS THE NO.',fg='blue',bg='black').grid(row=10,column=11,pady=50)

root.geometry('1920x1080')

root.title('Dice Game')

root.config(bg='black')

test=Label(root,text='enter a number from 1 to 6',bg='black',fg='blue',)
test.grid(column=10,row=11,ipadx=50)

h=StringVar()

Enty=Entry(root,bg='black',textvariable=h,fg='blue',borderwidth=15)

Enty.grid(column=11,row=11,ipadx=50)
ok=Button(root,text='Click here to continue',command=check,bg='black',fg='blue',borderwidth=12)

ok.grid(column=12,row=11)

output=Label(root,text='').grid(column=12,row=12 )


	

root.mainloop()

