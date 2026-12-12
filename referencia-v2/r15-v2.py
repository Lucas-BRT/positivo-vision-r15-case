"""Generate Forma sources in millimeters. Check the measured centers before manufacturing."""
from math import sqrt
from pathlib import Path
root=Path(__file__).parent
def box(x,y,z,w,d,h,r=0):
 return f'box({w},{d},{h})'+(f' | bevel(vertical,{r},5)' if r else '')+f' | move({x},{y},{z})'
def cyl(x,y,z,r,h,axis='z'):
 return f'cyl({r},{h},axis={axis}) | move({x},{y},{z})'
def slot(x,y,z,w,h,r):
 return f'box({h},{w},12) | bevel(vertical,{r},4) | rot(0,90,0) | move({x},{y},{z})'
def op(kind,expr):
 return f'\n  | {kind}({expr})'
def cut(expr):return op('cut',expr)
def add(expr):return op('add',expr)
header='units("mm")\n# Vision R15 • estimated dimensions pending physical validation\n'
base='''_ext = box(352,228,22) | bevel(vertical,9,8) | bevel(bottom_rim,1.5,3) | move(0,0,11)
_int = box(347,223,25) | bevel(vertical,6.5,8) | move(0,0,15)
base = _ext | cut(_int)'''
lid='tampa = box(351.2,227.2,3) | bevel(vertical,9,8) | bevel(top_rim,1.2,3) | move(0,0,1.5)'
for x in [-164,164]:
 for y in [-103,103]:
  base+=add(cyl(x,y,12,5.2,20))+cut(cyl(x,y,16,1.25,15))
  lid+=cut(cyl(x,y,1,1.7,8))+cut(cyl(x,y,3,3.25,2.4))
# Kensington lock, chamfered HDMI, USB 3.2, and USB-C. Positive Z points toward the lid.
base+=cut(slot(-175,94,11,8.4,4.6,1.1))
base+=cut('extrude2d([(-3.8,-6.4),(-1.6,-8.6),(3.8,-8.6),(3.8,8.6),(-1.6,8.6),(-3.8,6.4)],-6,6) | rot(0,90,0) | move(-175,72,11.5)')
for y in [50,28]:base+=cut(slot(-175,y,11.5,15.8,7.8,.85))
base+=cut(slot(-175,10.5,11.5,11,5.2,2.34))
# audio, SD, USB 2, grid and DC input
base+=cut(cyl(175,-78,11.5,3.8,12,'x'))
base+=cut(slot(175,-56,11.5,27,4.3,.7))
base+=cut(slot(175,-32,11.5,15.8,7.8,.85))
for i in range(18):base+=cut(slot(175,27+(i-8.5)*4.35,12,3.05,11,1.1))
base+=cut(cyl(175,92,11.5,4.7,12,'x'))
# Guides for adhesive antennas on the rear wall
for x in [-100,100]:
 for dx in [-32,32]:
  base+=add(box(x+dx,109,6,2,6,8,.65))
base+='\n  | color(0.18,0.24,0.31)\n'
# Circular grille with a crossbar to shorten the spans
for i in range(-8,9):
 half=round(sqrt(36**2-(i*4.1)**2),2)
 for s in [-1,1]:
  lid+=cut(box(round(106+i*4.1,2),35+s*(half+1.2)/2,1,2.75,half-1.2,8,1.2375))
# Air intake above the memory modules
for i in range(12):lid+=cut(box(-79+i*4.1,49,1,2.65,28,8,1.1925))
# Speaker openings aligned with the rear bar
for x in (-83,83):
 for i in range(3):lid+=cut(box(x,96+i*3.4,1,54,1.7,8,.72))
# Optional panel button hole, nominal diameter 12 mm
lid+=cut(cyl(-137,98,1,6.15,10))
lid+='\n  | color(0.46,0.56,0.61)\n'
for suffix,parts in [('base',base),('tampa',lid),('',base+lid+'  | move(0,0,22)\n')]:
 (root/('r15-v2'+('-'+suffix if suffix else '')+'.forma')).write_text(header+parts)
# Occupancy study outside the STL
inside=base
def ref(name,shape,rgb):
 global inside
 inside+=f'{name} = {shape} | color({rgb})\n'
pcb='.09,.32,.29'
black='.115,.145,.17'
silver='.58,.64,.68'
ref('bateria',box(-4,-52,8,292,77,8,3),black)
ref('placa','extrude2d([(-171,-2),(44,-2),(44,8),(62,8),(62,64),(86,64),(86,81),(-112,81),(-112,86),(-171,86)],6,7.6)',pcb)
ref('auxiliar',box(159,-51,6.8,23,60,1.6,1),pcb)
for i,(x,y,d,w) in enumerate([(-166,72,14,15),(-166,50,14,14),(-166,28,14,14),(-167,10.5,12,9),(166,-78,14,6),(166,-56,14,25),(166,-32,14,14),(166,92,14,8)]):
 ref('porta_'+str(i),box(x,y,11.5,d,w,6,.6),silver)
for i,x in enumerate([-62,-18]):
 ref('ram_'+str(i),box(x,44,10,28,67,1.6,1),'.16,.43,.29')
 for j in range(4):ref('chip_'+str(i)+'_'+str(j),box(x,21+15*j,11.5,14,11,1,.6),black)
ref('ssd_instalado',box(-88,39,10,22,80,1.6,.8),black)
ref('wifi',box(-112,56,10,22,22,3,1),silver)
ref('processador',box(34,28,11,46,54,6,4),black)
ref('blower',cyl(106,35,9,38,10),black)
ref('rotor',cyl(106,35,15,23,1.8),'.25,.30,.33')
ref('eixo',cyl(106,35,16.5,11,1),black)
ref('radiador',box(158.5,27,11,29,79,12,1),black)
ref('condutor','tube([(34,30,17),(34,67,17),(48,81,17),(141,81,17),(152,70,17),(152,0,17)],r=3)', '.70,.38,.21')
for i,x in enumerate([-99,99]):
 ref('antena_'+str(i),box(x,110,11,56,1,12),'.76,.57,.25')
 ref('som_'+str(i),box(x*.84,99,10,58,12,10,2),black)
(root/'r15-v2-interno.forma').write_text(header+inside)
