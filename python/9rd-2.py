from tkinter import *
from tkinter import messagebox
window = Tk()
window.title("윈도창 연습")
window.geometry("400x200")
window.resizable(width=False, height=False)

##label1 = Label(window, text="COOKBOOK~~PYTHON을")
##label2 = Label(window, text="열심히", font=('궁서체', 30), fg='blue')
##label3 = Label(window, text="공부 중입니다.", bg='yellow', width=20, height=5, anchor = SE)

##label1.pack()
##label2.pack()
##label3.pack()

##photo = PhotoImage(file="C:\Users\Admin\Documents\20261431_js_python\python\이미지\짱구.gif")
##label1 = Label(window, image=photo)
##label1.pack()

##from tkinter import *
##from tkinter import messagebox

##def myFunc():
    ##messagebox.showinfo("짱구 버튼", "짱구 귀엽죠?.")

##window = Tk()

##photo = PhotoImage(file="C:\Users\Admin\Documents\20261431_js_python\python\이미지\짱구.gif")
##bottom1 = Button(window, image=photo, command=myFunc)

##bottom1.pack()



def myfunc():
    selected = []
    if chk1.get() == 1:
        selected.append("파이썬")
    if chk2.get() == 1:
        selected.append("C++")
    if chk3.get() == 1:
        selected.append("JavaScript")
    
    if len(selected) > 0:
        messagebox.showinfo("선택 결과", f"{', '.join(selected)}가 선택되었습니다.")
    else:
        messagebox.showinfo("선택 결과", "선택된 항목이 없습니다.")

chk1 = IntVar()
chk2 = IntVar()
chk3 = IntVar()

cb1 = Checkbutton(window, text="파이썬", variable=chk1, command=myfunc)
cb2 = Checkbutton(window, text="C++", variable=chk2, command=myfunc)
cb3 = Checkbutton(window, text="JavaScript", variable=chk3, command=myfunc)

cb1.pack()
cb2.pack()
cb3.pack()  

window.mainloop()