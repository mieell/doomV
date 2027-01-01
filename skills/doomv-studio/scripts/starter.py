"""Ten-second contact study. Orthographic camera, procedural ellipsoids, fixed elbow pole."""
import argparse
from pathlib import Path
from motion import audit, exposure
from math import sin, cos, pi, sqrt, atan2, hypot
import numpy as np
import moderngl as gl
import imageio_ffmpeg as ff

def ik(a, b, length=.48):
    x,y = b[0]-a[0], b[1]-a[1]
    d = hypot(x,y)
    if not 0 < d <= 2*length:
        raise ValueError("Unreachable wrist")
    h = sqrt(length**2-d*d/4)/d
    return a[0]+x/2+y*h, a[1]+y/2-x*h

def ease(t):
    u = max(0,min(t,1))
    return u*u*(3-2*u)

def pose(frame, block=False):
    k, camera, _ = exposure(frame, block=block)
    lift = ease((k-90)/48)-ease((k-180)/44)
    reach = ease((k-30)/46)-ease((k-248)/44)
    grip = ease((k-76)/14)-ease((k-224)/24)
    # Brace before the lift, transferring load up the chain.
    def shift(delay):
        return .045*(ease((k-80-delay)/10)-ease((k-102-delay)/30))
    hips, chest, shoulder_x = (shift(d) for d in (0, 2, 4))
    wrist = (.32-.14*lift-.63*(1-reach), -.48+.74*lift+.18*(1-reach))
    shoulder = (-.39+shoulder_x, .016)
    elbow = ik(shoulder, wrist)
    ball = (wrist[0]+.16, wrist[1]) if 90 <= k < 224 else (.48, -.48)
    return k/30, hips, chest, shoulder, elbow, wrist, ball, grip


def main(output, block=False):
    poses = [pose(f, block) for f in range(300)]
    def markers(name, f):
        wrist, ball = poses[f][5:7]
        return (*wrist, .65), (ball[0]-.16, ball[1], .55+.10)
    # Orthographic scale is 270 pixels per world unit. Include landing.
    audit(Path(output).with_suffix(".contacts.csv"), [("grip", 90, 225)], markers, 2/270)

    ctx = gl.create_standalone_context(require=330)
    fb = ctx.simple_framebuffer((540,960))
    fb.use()
    ctx.enable(gl.DEPTH_TEST)
    prog = ctx.program(vertex_shader="""#version 330
    in vec3 pos;
    uniform vec3 center, size;
    uniform float angle;
    out vec3 normal;
    void main(){
        float c=cos(angle),s=sin(angle);
        mat3 rot=mat3(c,s,0,-s,c,0,0,0,1);
        vec3 p=center+rot*(pos*size);
        normal=rot*(pos/size);
        gl_Position=vec4(p.x,p.y*0.5625,-p.z*0.4,1);
    }""",fragment_shader="""#version 330
    in vec3 normal;
    uniform vec3 tint;
    out vec4 color;
    void main(){
        vec3 n=normalize(normal);
        float l=dot(n,normalize(vec3(-.6,.8,.5)));
        vec3 shade=tint*(.43+.37*step(.12,l)+.2*step(.7,l));
        color=vec4(n.z<.24?vec3(.042,.043,.1):shade,1);
    }""")
    points=[]
    for i in range(48):
        for j in range(24):
            for u,v in [(0,0),(1,0),(1,1),(0,0),(1,1),(0,1)]:
                a,b=(i+u)*pi/24,(j+v)*pi/24
                points.append((cos(a)*sin(b),sin(a)*sin(b),cos(b)))
    mesh=ctx.vertex_array(prog,[(ctx.buffer(np.array(points,'f4').tobytes()),'3f','pos')])
    def shape(x,y,z,w,h,d,color,angle=0):
        prog['center'].value=(x,y,z)
        prog['size'].value=(w,h,d)
        prog['angle'].value=angle
        prog['tint'].value=color
        mesh.render()
    navy=(.16,.23,.44)
    gold=(1,.68,.2)
    jade=(.15,.84,.76)
    ink=(.055,.06,.14)
    white=(1,.96,.81)
    movie=ff.write_frames(output,fb.size,fps=30,macro_block_size=1,quality=9)
    movie.send(None)
    try:
        for frame in range(300):
            t,hips,chest,shoulder,elbow,wrist,(x,y),grip=poses[frame]
            fb.clear(.10,.09,.21)
            shape(-.25,.45,-1,1.12,1.12,.1,(.35,.25,.55))
            shape(-.34+hips,-.46,0,.43,.78,.21,navy,(hips-chest)*2)
            shape(-.35,.51,.1,.49,.51,.29,gold)
            shape(-.32,.47,.34,.42,.34,.14,ink)
            gaze=ease((t-.45)/.36)-ease(t-8.6)
            for eye in [-.48,-.15]:
                shape(eye+.066*gaze,.53-.083*gaze,.495,.057,.105,.03,white)
            shape(0,-1.52,.28,2,.84,.08,navy)
            shape(x,y,.55,.20,.20,.20,jade)
            shape(x-.05,y+.07,.741,.042,.026,.015,white)
            for a,b in [(shoulder,elbow),(elbow,wrist)]:
                shape((a[0]+b[0])/2,(a[1]+b[1])/2,.41,.32,.104,.09,navy,atan2(b[1]-a[1],b[0]-a[0]))
            wx,wy=wrist
            shape(wx,wy,.65,.118,.14,.085,gold)
            for i in range(4):
                shape(wx+.09,wy+.062-i*.045,.76,.089-.009*abs(i-1),.027,.03,gold,(1-grip)*(.3-i*.14))
            shape(wx+.025,wy+.135,.76,.095,.045,.03,gold,.98-.77*grip)
            movie.send(np.frombuffer(fb.read(),np.uint8).reshape(960,540,3)[::-1].tobytes())
    finally:
        movie.close()

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("output")
    parser.add_argument("--block", action="store_true")
    args = parser.parse_args()
    main(args.output, args.block)
