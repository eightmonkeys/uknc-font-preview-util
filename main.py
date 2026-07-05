import os
from PIL import Image  


def tobin(byte):
    b=''
    for a in range(0,8):
        b1=byte//2
        b2=byte%2
        b=str(b2)+b
        byte=b1

    return b



fileDir = r"."
fileExt = r".fnt"
fileExt2 = r".FNT"
filenames=[_ for _ in os.listdir(fileDir) if _.endswith(fileExt)]+[_ for _ in os.listdir(fileDir) if _.endswith(fileExt2)]


for fname in filenames:
    fntread = open(fname, 'rb')
    fontbin = fntread.read()
    fntread.close()

    lenbin=int(len(fontbin)*8)
    membit=['']*(lenbin)
    for binnum in range(0,lenbin):
        bign=int(binnum/8)
        bitost=int(8*((binnum/8)-bign))
        tmpbit=tobin(fontbin[bign])
        tmpbit=tmpbit[::-1]
        membit[binnum]=tmpbit[bitost]

    print("бітовий масив зробили для ",fname)

    height=110
    width=(len(membit)//height)
    if width%8 !=0:
        width=8*(width//8+2)
    colsize=8 

    img = Image.new( mode = "RGB", size = (width+10, height+10), color = (0, 0, 0) )

    rng = len(membit)

    for count2 in range(0,rng):
        rawrow = count2//colsize # взнаємо номер сирої строки
        pixbit = count2%colsize # взнаємо позицію в малій строці
        pixcol = rawrow//height # взнаємо, яка колонка на зображенні
        pixrow = rawrow%height #
        #print(pixrow)
        #print(rawrow,pixbit,pixcol,pixrow) 
        x = int((pixcol*colsize)+pixbit) #
        y = int(pixrow) #
        if membit[count2] == "0":
            colorbit=50;
        else:
            colorbit=255
        #print(x,width,y,height)
        img.putpixel((x, y), (colorbit,colorbit,colorbit))
    


    name=fname+".png"
    img.save(name,format="PNG")
    print("малюнок експортнули для ",fname)

    print(len(membit))