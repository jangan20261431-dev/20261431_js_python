from tkinter import *
from tkinter import messagebox

#def clickBtn(event):
#    messagebox.showinfo("마우스", "마우스 왼쪽 버튼을 더블 클릭했습니다.")

#window = Tk()

#window.bind("<Double-Button-1>", clickBtn)

#window.mainloop()

def clickBtn(event):
    txt = ""
    if event.num == 1:
        txt = "마우스 왼쪽 버튼이 ("
    elif event.num == 3:
        txt = "마우스 오른쪽 버튼이 ("

    txt += str(event.y) + ", " + str(event.x) + ")에서 클릭됨."
    label1.configure(text=txt)

window = Tk()
window.geometry("400x400")

label1 = Label(window, text="이곳이 바뀜")

window.bind("<Button>", clickBtn)

label1.pack(expand=1, anchor=CENTER)


def KeyEvent(event):
    messagebox.showinfo("키보드 이벤트", "눌린 키 : " + event.char)

window.bind("<Key>", KeyEvent)

window.mainloop()