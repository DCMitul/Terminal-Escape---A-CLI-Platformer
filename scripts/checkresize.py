from scripts.config import hconfig




def getbordersize(size):
    if size[0] < hconfig('r','min')[0] or size[1] < hconfig('r','min')[1]:
        raise RuntimeError("Sorry the terminal width and/or height are too less. Try increasing the window size or decreasing the font size and try again.")
    else:
        temp = hconfig('r','aspect')
        while True:
            if temp[0] < size[0] and temp[1] < size[1]:
                temp = [temp[0] + hconfig('r','aspect')[0], temp[1]+hconfig('r','aspect')[1]]
                # print(temp)
                continue
            else:
                temp = [temp[0]-hconfig('r','aspect')[0],temp[1]-hconfig('r','aspect')[1]]
                break
        return(temp[0] + 1,temp[1] + 1)
        # print(temp[0],temp[1])
        # temp = [temp[0]+1,temp[1]+1]
        # print(temp[0],temp[1])


def checkresize(termsize):
    if tuple(hconfig('r','lasttermsize')) == termsize:
        return True
    else:
        # print("return") 
        return getbordersize(termsize)