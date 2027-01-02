"""Typeset a plain original text page. No image assets or OCR model required."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys
def render(text,out):
    font=ImageFont.truetype('consola.ttf',18)
    import textwrap
    lines=[x for l in text.splitlines() for x in textwrap.wrap(l,width=96,break_long_words=False,replace_whitespace=False)+[""]]
    img=Image.new('RGB',(1000,24*len(lines)+30),'white')
    y=10
    draw=ImageDraw.Draw(img)
    for line in lines:
        draw.text((13,y),line,font=font,fill='black');y+=24
    img.save(out)
if __name__=="__main__":render(sys.stdin.buffer.read().decode('utf8'),sys.argv[1])
