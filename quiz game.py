import pgzrun
import random
questions=[]
WIDTH=800
HEIGHT=650
qbox=Rect(20,100,600,150)
timerbox=Rect(650,100,150,150)
qubox1=Rect(20,260,300,150)
qubox2=Rect(340,260,300,150)
qubox3=Rect(20,420,300,150)
qubox4=Rect(340,420,300,150)
def draw():
    screen.fill("cyan")
    screen.draw.filled_rect(qbox,"green")
    screen.draw.filled_rect(timerbox,"blue")
    screen.draw.filled_rect(qubox1,"black")
    screen.draw.filled_rect(qubox2,"black")
    screen.draw.filled_rect(qubox3,"black")
    screen.draw.filled_rect(qubox4,"black")
def loadquestions():
    file=open("quiz.txt","r")
    for i in file:
        line=i.strip().split(",")
        q=line[0]
        o=line[1:5]
        a=line[-1]
        questions.append((q,o,a))
loadquestions()
print(questions)
pgzrun.go()