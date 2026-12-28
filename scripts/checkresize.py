from scripts.config import hconfig



def getbordersize(termsize):
    minterm = hconfig('r','min')
    if termsize[0] < minterm[0] or termsize[1] < minterm[1]:
        # raise RuntimeError("Sorry the terminal width and/or height are too less. Try increasing the window size or decreasing the font size and try again.")
        return False
    else:
        aspect = hconfig('r','aspect')
        brodersize = [aspect[0] + minterm[0], aspect[1] + minterm[1]]
        while brodersize[0] < termsize[0] and brodersize[1] < termsize[1]:
             brodersize = [brodersize[0] + aspect[0], brodersize[1] + aspect[1]]
        brodersize = [brodersize[0] - aspect[0] + 1, brodersize[1] - aspect[1] + 1]
        return brodersize
            
              







# def getbordersize(size):
#     if size[0] < hconfig('r','min')[0] or size[1] < hconfig('r','min')[1]:
#         raise RuntimeError("Sorry the terminal width and/or height are too less. Try increasing the window size or decreasing the font size and try again.")
#     else:
#         temp = hconfig('r','aspect')
#         while True:
#             if temp[0] < size[0] and temp[1] < size[1]:
#                 temp = [temp[0] + hconfig('r','aspect')[0], temp[1]+hconfig('r','aspect')[1]]
#                 # print(temp)
#                 continue
#             else:
#                 temp = [temp[0]-hconfig('r','aspect')[0],temp[1]-hconfig('r','aspect')[1]]
#                 break
#         return(temp[0] + 1,temp[1] + 1)
#         print(temp[0],temp[1])
#         temp = [temp[0]+1,temp[1]+1]
#         print(temp[0],temp[1])

