
#Question number 1 Square stars

def SquareStar():
    n=5
    for i in range(1,5):
        for j in range (n):
            print("*", end="")
        print()



# Question no 2 right angle triangle star
def RightangleStar():
    for i in range(0,5):
        for k in range (i+1):
            print("*", end="")
        print()



#Question 3 right angle triangle 123
def RightangleStar123():
    for i in range(1,5):
        for k in range(i):
            print(k+1, end="")
        print()



#Question no 4 Triangle 123 in Sequence
def RightAngle123():
    for i in range(0,5):
        for k in range (i):
            for i in range(1,5):
                for k in range (i+1):
                    print(i , end="")
                print()


#Question 5 inverse right angle triangle

def InverseTriangle():
    for i in range(7,0,-1):
        for k in range (i):
            print("*", end="")
        print()

#Question 6 Inverse triangle in 123

def InverseTriangle123():
    for i in range(5,0,-1):
        for k in range (i):
            print(k+1, end="")
        print()

#Question 7 Half Triangle in Star

def HalfTriangle():
    for i in range(0,5+1):
        for k in range (5-i):
            print(" ", end="")
        for j in range (2* i+1):
            print("*", end="")
        print()

#Question 8 Inverse Half Triangle in Star
def InverseHalfTri():
    n=7
    for i in range(n,0,-1):
        for k in range (n-i):
            print(" ", end="")
        for j in range (2* i-1):
            print("*", end="")
        print()

#Question 9 Diamond Tringle

def DiaTriangle():
    for i in range(6):
        for k in range (5-i):
            print(" ", end="")
        for j in range (2* i+1):
            print("*", end="")
        print()

    for i in range(6,0,-1):
        for k in range(5 - i):
            print(" ", end="")
        for j in range (2 * i - 1):
            print("*", end="")
        print()


#Question 10 Half Diamond
def HalfDiamond():
    for i in range(0,5):
        for k in range (i+1):
            print("*", end="")
        print()
    for l in range(5, 0, -1):
        for n in range(l):
            print("*", end="")
        print()

#Question 11 Right Triangle with 0 1

def RiTriangle01():
    n=5
    for i in range(1,n+1):
        if i % 2 == 1:
            x=1
        else:
            x=0
        for k in range (i):
            print(x, end="")
            x= 1-x
        print()

#Question 13 Right Angle Triangle with 123 in sequence
def Seq12Triangle():
    n = 1
    for i in range(1,6):
        for k in range (i):
            print(n, end=" ")
            n= n+1
        print()

#Question 14 Right Angle Triangle with ABCD
def RiTrinagleABC():
    n= "ABCD"
    for i in range(1,5):
        for k in range(i):
            print(n[k], end=" ")
        print()


#Question 15 Inverse Right Triangle Angle ABCD

def InverTriABC():
    n="ABCD"
    for i in range(len(n),0,-1):
        for k in range (i):
            print(n[k], end=" ")
        print()

#Question 16 Sequence ABC Right Angle Triangle
def SeqABCTri():

    n= "ABCD"
    for i in range(1,5):
        for k in range(i):
            print(n[i-1], end=" ")
        print()




