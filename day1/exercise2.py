def readFile() :
    with open("day1/input.txt") as f:
        puzzleInput = [int(line) for line in f if line.strip()]  
    return puzzleInput 

def sorting(element):
    return len(element)


def getbiggestThree(listofArrays):
    listofArrays.sort(reverse=False, key = sorting )
    print(listofArrays)
    return listofArrays[0][0]*listofArrays[1][0] * listofArrays[2][0]

puzzleInput = readFile()
puzzleInput.sort()
listofArrays = []
totalLen = 0
for index,value in enumerate(puzzleInput):
 
    if  index+1 == len(puzzleInput) or puzzleInput[index]  != puzzleInput[index+1]:
        
        slice= puzzleInput[totalLen:index+1]
        listofArrays.append(slice)
        print(listofArrays)
        totalLen += len(slice) 
print(getbiggestThree(listofArrays))

         
