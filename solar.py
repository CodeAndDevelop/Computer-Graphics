import pygame
import sys
pygame.init()
WIDTH,HEIGHT=800,800
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("DDA Algorithm")
BLACK=(255,255,255)
WHITE=(0,0,0)







def Ellipse(xc,yc,rx,ry) :
    
    x=0
    y=ry
    p1=pow(ry,2)-pow(rx,2)*ry+1/4*pow(rx,2)
   
    # dx = 2 * ry * ry * x
    # dy = 2 * rx * rx * y

    # print(f"({x}),{y}")
    # print(f"({xc},{yc},{rx},{ry}")

    while (2 * ry * ry * x)<=(2 * rx * rx * y):

        if p1<0:
            # print("p1")
            x=x+1
            y=y
            # dx = 2 * ry * ry * x
   
            p1=p1+2*pow(ry,2)*x+pow(ry,2)

        else:
            x=x+1
            y=y-1
            # dy = 2 * rx * rx * y
            # dx = 2 * ry * ry * x

            p1=p1+2*pow(ry,2)*x-2*pow(rx,2)*y+pow(ry,2)


        # print(f"({p1},{x},{y})")

    
        screen.set_at((round(xc+x),round(yc+y)),WHITE)
        screen.set_at((round(xc-x),round(yc+y)),WHITE)
        screen.set_at((round(xc+x),round(yc-y)),WHITE)
        screen.set_at((round(xc-x),round(yc-y)),WHITE)

        # print(f"({x},{y})")
    p2=pow(ry,2)*pow((x+0.5),2) +rx*rx*pow((y-1),2)-pow(rx,2)*pow(ry,2)


    while y>0:

        if p2>0:
            # print("p2")
            x=x
            y=y-1
            p2=p2-2*pow(rx,2)*y+pow(rx,2)
            # dy = 2 * rx * rx * y
        else:
            x=x+1
            y=y-1
            p2=p2+2*pow(ry,2)*x-2*pow(rx,2)*y+pow(rx,2)
            # dx = 2 * ry * ry * x
            # dy = 2 * rx * rx * y



        
        screen.set_at((round(xc+x),round(yc+y)),WHITE)
        screen.set_at((round(xc-x),round(yc+y)),WHITE)
        screen.set_at((round(xc+x),round(yc-y)),WHITE)
        screen.set_at((round(xc-x),round(yc-y)),WHITE)
        # print(f"({x},{y})")       






# print("Enter your center (xc,yc): ")
# xc=int(input())
# yc=int(input())

# print("Enter your major and minor axix(rx,ry): ")
# rx=int(input())
# ry=int(input())



# Ellipse(100,200,rx,ry)




def main():
    while True:
        for even in pygame.event.get():
            if even.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
        screen.fill(BLACK)
        Ellipse(400,400,20+50,30)
        Ellipse(400,400,40+50,50)
        Ellipse(400,400,60+50,70)
        Ellipse(400,400,80+50,90)
        Ellipse(400,400,100+50,110)
        Ellipse(400,400,120+50,130)
        Ellipse(400,400,130+50,150)
        Ellipse(400,400,150+50,170)


        pygame.display.flip()

if __name__ == "__main__":
    main()



     
