"""Generate the actual CDF trajectories and the animated and interactive figures."""
from pathlib import Path
import argparse
import math
import json
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).parent
depth = 12
indices = list(range(-4, 5))
last = {i: float(i >= 0) for i in range(-18, 19)}
rows = []
for n in range(depth + 1):
    rows.append([last[i] for i in indices])
    odd = {i: 1-(1-(last.get(i-1, 0)+last[i])/2)**2 for i in last}
    last = {i: ((odd[i]+odd.get(i+1, 1))/2)**2 for i in last}

def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--font',required=True)
    font_file = args.parse_args().font
    def font(size):
        return ImageFont.truetype(font_file,size)
    frames = []
    for frame in range(52):
        n = frame // 4
        theta = .35+.2*math.sin(2*math.pi*frame/52)
        def project(j,k,z):
            return (65+43*j+14*k*math.cos(theta),330-171*z-10*k*math.sin(theta))
        im=Image.new('RGB',(900,420),'#faf9f4')
        d=ImageDraw.Draw(im)
        d.text((28,16),'Which distribution does the game approach?',font=font(32),fill='#193940')
        d.text((30,60),'Each strand is one round count. Height is cumulative probability.',font=font(18),fill='#425d64')
        for k in range(13):
            d.line([project(0,k,0),project(8,k,0)],fill='#d4ded8')
        for j in range(9):
            d.line([project(j,0,0),project(j,12,0)],fill='#d4ded8')
        d.line([project(0,0,1),project(0,0,0),project(8,0,0)],fill='#47666b',width=2)
        for z,lab in ((0,'0'),(1,'1')):
            x,y=project(0,0,z);d.text((x-20,y-9),lab,font=font(15),fill='#425d64')
        for j in range(0,9,2):
            x,y=project(j,0,0);d.text((x-8,y+5),str(2*indices[j]),font=font(14),fill='#425d64')
        for k in reversed(range(n+1)):
            pts=[project(j,k,value) for j,value in enumerate(rows[k])]
            d.line(pts,fill='#ca582c' if k==n else '#398578',width=4 if k==n else 2)
        x,y=project(4,n,rows[n][4]);d.ellipse((x-4,y-4,x+4,y+4),fill='#ba481e')
        d.text((162,364),'threshold 2i',font=font(17),fill='#254b53')
        d.text((596,136),'Round '+str(n),font=font(29),fill='#193940')
        d.text((598,188),'Probability of value ≤ 0',font=font(18),fill='#425d64')
        d.text((597,216),f'{rows[n][4]:.5f}',font=font(32),fill='#aa4726')
        d.text((596,295),'Teal   earlier rounds',font=font(16),fill='#237367')
        d.text((596,324),'Rust   selected round',font=font(16),fill='#a64a28')
        frames.append(im)
    frames[0].save(root/'guide.gif',save_all=True,append_images=frames[1:],duration=135,loop=0)
    html=(root/'viewer-template.html').read_text()
    (root/'explore.html').write_text(html.replace('/*ROWS*/[]',json.dumps(rows,separators=(',',':'))))
if __name__=='__main__':
    main()
