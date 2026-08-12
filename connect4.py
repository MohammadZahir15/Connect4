from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
from math import floor,ceil
def read_score():
    with open('scoreboard','r')as f:
        name_red_t=f.readline().strip()
        score_rw=int(f.readline().strip())
        score_rd=int(f.readline().strip())
        score_rl=int(f.readline().strip())
        name_yellow_t=f.readline().strip()
        score_yw=int(f.readline().strip())
        score_yd=int(f.readline().strip())
        score_yl=int(f.readline().strip())
    root3=Toplevel(root)
    root3.geometry('400x220+550+260')
    root3.title('Scoreboard')
    label_ask_name1=Label(master=root3 , text=f'W/D/L' ,font=('',18),bg='#888888')
    label_ask_name1.place(width=250,height=50,x=125,y=25)
    label_ask_name1=Label(master=root3 , text=f'{name_red_t}:   {score_rw}/{score_rd}/{score_rl}' ,font=('',20),bg='#888888')
    label_ask_name1.place(width=350,height=50,x=25,y=85)
    label_ask_name1=Label(master=root3 , text=f'{name_yellow_t}:   {score_yw}/{score_yd}/{score_yl}' ,font=('',20),bg='#888888')
    label_ask_name1.place(width=350,height=50,x=25,y=145)
def save():
    with open('save','w') as f :
        f.write(f'{turn}\n{name_red}\n{name_yellow}\n{ai}\n')
        for i in range(6):
            for j in range(7):
                f.write(f'{list_board[i][j]}\n')
def read_save():
    global name_red,name_yellow,name,list_board,turn,ai
    name_red=''
    name_yellow=''
    with open('save','r') as f :
        turn=f.readline().strip()
        name_red=f.readline().strip()
        name_yellow=f.readline().strip()
        if f.readline().strip()=='True':
            ai=True
        else:
            ai=False
        for i in range(6):
            for j in range(7):
                list_board[i][j]=int((f.readline().strip()))
    if turn=='red':
        name=name_red
    else:
        name=name_yellow
    start()
    print_board()
def ask_ai():
    global ai
    ai=messagebox.askyesno('AI','Do you want to play with AI?')
    ask_name()
def ask_name() :
    global root2,entry_name1,entry_name2
    root2=Toplevel(root)
    root2.geometry('400x220+550+260')
    root2.title('Enter your name')
    label_ask_name1=Label(master=root2 , text='Please enter red name' ,font=('',11),bg='#636860',fg='red')
    label_ask_name1.place(width=175,height=50,x=25,y=30)
    entry_name1= Entry(master=root2,font=('',11))
    entry_name1.place(width=170,height=50,x=205,y=30)
    if ai==False:
        label_ask_name2=Label(master=root2 , text='Please enter yellow name' ,font=('',11),bg='#636860',fg='yellow')
        label_ask_name2.place(width=175,height=50,x=25,y=90)
        entry_name2= Entry(master=root2,font=('',11))
        entry_name2.place(width=170,height=50,x=205,y=90)
    button_name = Button(root2,text='Ok', font=('',18),bg='#636860',command=new)
    button_name.place(width=100,height=40,x=150,y=150)
def new():
    global list_board,turn,name_red,name_yellow,name
    name_red=entry_name1.get()
    if ai==True:
        name_yellow='AI'
    else:
        name_yellow=entry_name2.get()
    if name_red=='' or name_yellow=='':
        messagebox.showerror('Invalid name','Please enter your name(s) (empty box isn\'t valid)')
        ask_name()
        return
    root2.destroy()
    turn='red'
    name=name_red
    for i in range(6):
        list_board[i]=[0,0,0,0,0,0,0]
    start()
def start():# print backgroand and buttons
    global board,buttons,end_game
    end_game=False
    if board !=None :
        board.destroy()
    board=Toplevel(root)
    board.geometry('800x800+350+0')
    board.title('connect4 game')
    print_board()
    label_board = Label(master=board , image=img_board)
    label_board.place(width=700,height=600,x=50)
    buttons[0] = Button(board,text='1', font=('',16),bg='green',command=(lambda column=0:place_coin(column)))
    buttons[0].place(width=94 ,height=94,x=50 ,y=678)
    buttons[1] = Button(board,text='2', font=('',16),bg='green',command=(lambda column=1:place_coin(column)))
    buttons[1].place(width=94 ,height=94,x=150 ,y=678)
    buttons[2] = Button(board,text='3', font=('',16),bg='green',command=(lambda column=2:place_coin(column)))
    buttons[2].place(width=94 ,height=94,x=250 ,y=678)
    buttons[3] = Button(board,text='4', font=('',16),bg='green',command=(lambda column=3:place_coin(column)))
    buttons[3].place(width=94 ,height=94,x=350 ,y=678)
    buttons[4] = Button(board,text='5', font=('',16),bg='green',command=(lambda column=4:place_coin(column)))
    buttons[4].place(width=94 ,height=94,x=450 ,y=678)
    buttons[5] = Button(board,text='6', font=('',16),bg='green',command=(lambda column=5:place_coin(column)))
    buttons[5].place(width=94 ,height=94,x=550 ,y=678)
    buttons[6] = Button(board,text='7', font=('',16),bg='green',command=(lambda column=6:place_coin(column)))
    buttons[6].place(width=94 ,height=94,x=650 ,y=678)
    buttons[7] = Button(board,text='save', font=('',16),bg='#888888',command=save)
    buttons[7].place(width=200 ,height=60,x=550 ,y=609)
def place_coin(column):
    global turn ,list_board,name
    for i in range(5,-1,-1):
        if list_board[i][column]== color.get('none'):
            list_board[i][column]= color.get(turn)
            logic(i,column,False,False)
            if turn=='red':
                turn='yellow'
                name=name_yellow
            else :
                turn='red'
                name=name_red
            break
    print_board()
    if ai ==True and turn=='yellow':
        ai_logic()
def print_board():
    label_turn = Label(master=board , text=f'turn: {name} ({turn})' ,font=('',18),bg='#888888',fg=turn)
    label_turn.place(width=200,height=60,x=50 ,y=609)
    for i in range(6):
        for j in range(7):
            if list_board[i][j] != color.get('none') :
                if list_board[i][j] == color.get('red') :
                    label_coin=Label(master=board , image =img_red_coin)
                else :
                    label_coin=Label(master=board , image =img_yellow_coin)
                label_coin.place(width=98, height=98, x=j*98+54+j, y=i*98+4+i)
def logic(x,y,draw_check,ai_check,*t):# win check and early draw check and ai
    global point_ai
    if draw_check==True:
        num_none=t[0]
    connect=[1,1,1,1]
    for i in range(1,4):
        if x+i<6 and y+i<7:
            if list_board[x+i][y+i]==color.get(turn):
                connect[0]+=1
            elif draw_check==True:
                if list_board[x+i][y+i]==color.get('none') and num_none>=1:
                    connect[0]+=1
                    num_none-=1
                else:
                    break
            else :
                break
    for i in range(1,4):
        if x-i>-1 and y-i>-1:
            if list_board[x-i][y-i]==color.get(turn):
                connect[0]+=1
            elif draw_check==True:
                if list_board[x-i][y-i]==color.get('none') and num_none>=1:
                    connect[0]+=1
                    num_none-=1
                else:
                    break
            else :
                break
    for i in range(1,4):
        if x+i<6 :
            if list_board[x+i][y]==color.get(turn):
                connect[1]+=1
            elif draw_check==True:
                if list_board[x+i][y]==color.get('none') and num_none>=1:
                    connect[1]+=1
                    num_none-=1
                else:
                    break
            else :
                break
    for i in range(1,4):
        if x-i>-1:
            if list_board[x-i][y]==color.get(turn):
                connect[1]+=1
            elif draw_check==True:
                if list_board[x-i][y]==color.get('none') and num_none>=1:
                    connect[1]+=1
                    num_none-=1
                else:
                    break
            else :
                break
    for i in range(1,4):
        if  y+i<7:
            if list_board[x][y+i]==color.get(turn):
                connect[2]+=1
            elif draw_check==True:
                if list_board[x][y+i]==color.get('none') and num_none>=1:
                    connect[2]+=1
                    num_none-=1
                else:
                    break
            else :
                break
    for i in range(1,4):
        if  y-i>-1:
            if list_board[x][y-i]==color.get(turn):
                connect[2]+=1
            elif draw_check==True:
                if list_board[x][y-i]==color.get('none') and num_none>=1:
                    connect[2]+=1
                    num_none-=1
                else:
                    break
            else :
                break
    for i in range(1,4):
        if x+i<6 and y-i>-1:
            if list_board[x+i][y-i]==color.get(turn):
                connect[3]+=1
            elif draw_check==True:
                if list_board[x+i][y-i]==color.get('none') and num_none>=1:
                    connect[3]+=1
                    num_none-=1
                else:
                    break
            else :
                break
    for i in range(1,4):
        if x-i>-1 and y+i<7:
            if list_board[x-i][y+i]==color.get(turn):
                connect[3]+=1
            elif draw_check==True:
                if list_board[x-i][y+i]==color.get('none') and num_none>=1:
                    connect[3]+=1
                    num_none-=1
                else:
                    break
            else :
                break
    for i in range(4):
        if draw_check ==False:
            if ai_check==False:
                if connect[i]==4 :    
                    won_game()
                    break
                elif i==3 :
                    draw_game()
            elif turn=='yellow':
                point_ai[y]+=connect[i]**6
            else:
                point_ai[y]+=connect[i]**5
        elif connect[i]==4 :
            return False
        if i==3 :
            return True
def won_game():
    global point_ai,turn,end_game,name_red,name_yellow
    won=Toplevel(board)
    won.geometry('700x200+400+600')
    won.title(f'{turn} won the game')
    label_won = Label(master=won , text=f'{name} ({turn}) won the game!' ,font=('',30),bg='#ffffff',fg=turn)
    label_won.place(width=700,height=200,x=0 ,y=0)
    for button in buttons:
        button.config(state=DISABLED)
    if ai ==True:
        end_game=True
    with open('scoreboard','r')as f:
        name_red_t=f.readline().strip()
        score_rw=int(f.readline().strip())
        score_rd=int(f.readline().strip())
        score_rl=int(f.readline().strip())
        name_yellow_t=f.readline().strip()
        score_yw=int(f.readline().strip())
        score_yd=int(f.readline().strip())
        score_yl=int(f.readline().strip())
    if name_red_t!=name_red or name_yellow_t!=name_yellow:
        if name_red_t!=name_yellow or name_yellow_t!=name_red:
            name_red_t=name_red
            name_yellow_t=name_yellow
            score_rw=0
            score_rd=0
            score_rl=0
            score_yw=0
            score_yd=0
            score_yl=0
    if turn=='red':
        if name_red_t==name_yellow or name_yellow_t==name_red:
            print(1)
            score_yw+=1
            score_rl+=1  
        else:
            score_rw+=1
            score_yl+=1
    else:
        if name_red_t==name_yellow or name_yellow_t==name_red:
            score_rw+=1
            score_yl+=1
        else:
            score_yw+=1
            score_rl+=1    
    with open('scoreboard','w') as f:
        f.write(f'{name_red_t}\n{score_rw}\n{score_rd}\n{score_rl}\n{name_yellow_t}\n{score_yw}\n{score_yd}\n{score_yl}\n')
    if turn=='red':
        turn='yellow'
    else :
        turn='red'
def draw_game():
    global turn,point_ai,end_game,name_red,name_yellow
    draw=True
    num_none=0
    for i in range(6):
        for j in range(7):
            if list_board[i][j]==color.get('none'):
                num_none+=1
    if draw==True:
        for i in range(6):
            for j in range(7):
                if list_board[i][j]==color.get('none'):
                    draw=logic(i,j,True,False,floor(num_none/2))
                    if draw==False :
                        break
            if draw==False :
                break
    if draw==True:
        if turn=='red':
            turn='yellow'
        else :
            turn='red'
        for i in range(6):
            for j in range(7):
                if list_board[i][j]==color.get('none'):
                    draw=logic(i,j,True,False,ceil(num_none/2))
                    if draw==False :
                        break
            if draw==False :
                break
        if turn=='red':
            turn='yellow'
        else :
            turn='red'
    if num_none==0:
        draw=True
    if draw == False:
        return
    draw=Toplevel(board)
    draw.geometry('700x200+400+600')
    draw.title(f'Draw')
    label_draw = Label(master=draw , text=f'No one won, draw!' ,font=('',30),bg='#ffffff')
    label_draw.place(width=700,height=200,x=0 ,y=0)
    for button in buttons:
        button.config(state=DISABLED)
    if ai ==True:
        end_game=True
    with open('scoreboard','r')as f:
        name_red_t=f.readline().strip()
        score_rw=int(f.readline().strip())
        score_rd=int(f.readline().strip())
        score_rl=int(f.readline().strip())
        name_yellow_t=f.readline().strip()
        score_yw=int(f.readline().strip())
        score_yd=int(f.readline().strip())
        score_yl=int(f.readline().strip())
    if name_red_t!=name_red or name_yellow_t!=name_yellow:
        if name_red_t!=name_yellow or name_yellow_t!=name_red:
            name_red_t=name_red
            name_yellow_t=name_yellow
            score_rw=0
            score_rd=0
            score_rl=0
            score_yw=0
            score_yd=0
            score_yl=0
    score_rd+=1
    score_yd+=1
    with open('scoreboard','w') as f:
        f.write(f'{name_red_t}\n{score_rw}\n{score_rd}\n{score_rl}\n{name_yellow_t}\n{score_yw}\n{score_yd}\n{score_yl}\n')
def ai_logic():
    global point_ai,turn
    point_ai=[5,10,20,40,20,10,5]
    for j in range(7):
        for i in range(5,-1,-1):
            if list_board[i][j]== color.get('none'):
                logic(i,j,False,True)
                if turn=='red':
                    turn='yellow'
                else :
                    turn='red'
                logic(i,j,False,True)
                if turn=='red':
                    turn='yellow'
                else :
                   turn='red'
                break
            if i==0:
                point_ai[j]=0
    column=0
    most_point=point_ai[0]
    for i in range(7):
        if point_ai[i]>most_point:
            most_point=point_ai[i]
            column=i
    if end_game != True :
        place_coin(column)
list_board=[[],[],[],[],[],[]]
for i in range(6):
    list_board[i]=[0,0,0,0,0,0,0]
color ={'red':1 ,'yellow':2, 'none':0}
turn='red'
buttons=[1,2,3,4,5,6,7,8]
end_game=False
board=None
root=Tk()
root.geometry('400x220+550+260')
root.title('connect4 menu')
# upload images
img_board =Image.open('images/board1.png')
img_red_coin = Image.open('images/red_coin.png')
img_yellow_coin = Image.open('images/yellow_coin.png')
img_board =img_board.resize((700,600))
img_red_coin =img_red_coin.resize((100,100)).convert("RGBA")
img_yellow_coin =img_yellow_coin.resize((100,100)).convert("RGBA")
img_board = ImageTk.PhotoImage(img_board)
img_red_coin = ImageTk.PhotoImage(img_red_coin)
img_yellow_coin =ImageTk.PhotoImage(img_yellow_coin)# end
# buttons for menu(root)
button_new_game = Button(root,text='NEW GAME', font=('',16),bg='#636860',command=ask_ai)
button_new_game.place(width=200 ,height=70,x=100 ,y=3)
button_continue = Button(root,text='CONTINUE', font=('',16),bg='#636860',command=read_save)
button_continue.place(width=200 ,height=70,x=100 ,y=75)
button_scoreboard = Button(root,text='SCOREBOARD', font=('',16),bg='#636860',command=read_score)
button_scoreboard.place(width=200 ,height=70,x=100 ,y=147)
mainloop()