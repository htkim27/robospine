This is the complete record of an earlier episode of the same task, done with the same tools. That episode ended in success. Its kitchen can be a different one from yours: the layout, the appliances and all positions can differ.

<record number="1">
# OpenStandMixerHead (seed 4): SUCCESS

Instruction: Open the stand mixer head.
Ended: episode_over after 203 of 450 steps, 7 replies.

## Reply 1

Thinking:
The mixer's head runs along the y axis, with its hinge at the right end and the free end lifting upward on opening. I want to measure a few things first, starting with the wrist image, taken from the camera at the hand, using the pair.

python:
```python
print(robot.state())
for w in ['stand mixer','stand mixer head','mixer bowl']:
    try: print(robot.measure(w))
    except Exception as e: print(w,e)
for x,y in [(20,250),(100,190),(100,330),(250,210),(240,335),(480,220),(490,370),(40,190),(5,320)]:
    try: print((x,y),robot.to_world('wrist',(x,y)))
    except Exception as e: print((x,y),e)
robot.look('left',crop=(220,200,400,390),zoom=3)
robot.look('right',crop=(70,200,250,390),zoom=3)
```

Result:
```
step 0 of 450 (450 left)
arm: grasp point (0.245, 0.017, 1.291) pitch 74 yaw 15 roll 9  gripper open 0.51  (home)
base: (0.000, 0.000) heading 0
Thing#1 'stand mixer'  center (0.245, 0.050, 1.019)  top 1.111  size 0.264×0.046×0.184  grip_yaw 84°  on z 0.927  1 view (left)
  note: other 'stand mixer' seen: at (0.26, 0.15, 1.00) score 0.58
  note: its depth readings span only 46% of its outline across (left): its size and centre come from that part (stereo has none on plain or shiny parts); place its edges with pair=
  note: seen by left only: its far side is hidden, so the centre may lie up to half its depth toward that camera
Thing#2 'stand mixer head'  ⚠ the best match for the words (left (276, 301), score 0.32) has no depth and is not what is measured here (score 0.31): check with robot.look('left', masks=[...]); place it with robot.to_world('left', (276, 301), ...)  center (0.241, 0.033, 1.019)  top 1.112  size 0.232×0.042×0.185  grip_yaw 87°  on z 0.927  1 view (left)
  note: 'stand mixer head' is also outlined where there is no depth, not measured (another one, or a part of this one that camera sees and the depth does not): left (276, 301) score 0.32; place one with robot.to_world(cam, (x, y), ...): use pair= (the same point in another picture) or, on a level surface of known height, z=
  note: its depth readings span only 46% of its outline across (left): its size and centre come from that part (stereo has none on plain or shiny parts); place its edges with pair=
  note: seen by left only: its far side is hidden, so the centre may lie up to half its depth toward that camera
Thing#3 'mixer bowl'  center (0.259, 0.135, 1.007)  top 1.031  size 0.108×0.017×0.047  grip_yaw -88°  on z 0.984  1 view (left)
  note: its depth readings span only 27% of its outline across (left): its size and centre come from that part (stereo has none on plain or shiny parts); place its edges with pair=
  note: seen by left only: its far side is hidden, so the centre may lie up to half its depth toward that camera
(20, 250) Spot wrist (20, 250): NONE — no stereo depth there (off the picture, plain, shiny, see-through, small, seen by one camera only, or the robot): use pair= (the same point in another picture) or, on a level surface of known height, z=
(100, 190) Spot wrist (100, 190): NONE — no stereo depth there (off the picture, plain, shiny, see-through, small, seen by one camera only, or the robot): use pair= (the same point in another picture) or, on a level surface of known height, z=
(100, 330) Spot wrist (100, 330): NONE — no stereo depth there (off the picture, plain, shiny, see-through, small, seen by one camera only, or the robot): use pair= (the same point in another picture) or, on a level surface of known height, z=
(250, 210) Spot wrist (250, 210): NONE — no stereo depth there (off the picture, plain, shiny, see-through, small, seen by one camera only, or the robot): use pair= (the same point in another picture) or, on a level surface of known height, z=
(240, 335) Spot wrist (240, 335): NONE — no stereo depth there (off the picture, plain, shiny, see-through, small, seen by one camera only, or the robot): use pair= (the same point in another picture) or, on a level surface of known height, z=
(480, 220) Spot wrist (480, 220): NONE — no stereo depth there (off the picture, plain, shiny, see-through, small, seen by one camera only, or the robot): use pair= (the same point in another picture) or, on a level surface of known height, z=
(490, 370) Spot wrist (490, 370): NONE — no stereo depth there (off the picture, plain, shiny, see-through, small, seen by one camera only, or the robot): use pair= (the same point in another picture) or, on a level surface of known height, z=
(40, 190) Spot wrist (40, 190): NONE — no stereo depth there (off the picture, plain, shiny, see-through, small, seen by one camera only, or the robot): use pair= (the same point in another picture) or, on a level surface of known height, z=
(5, 320) Spot wrist (5, 320): NONE — no stereo depth there (off the picture, plain, shiny, see-through, small, seen by one camera only, or the robot): use pair= (the same point in another picture) or, on a level surface of known height, z=
[picture attached: right (crop)]
— step 0 of 450 · reply 1 of 60
```

Pictures seen: look: left (crop); look: right (crop)

## Reply 2

Thinking:
I'm working out the free tip and the underside near the front lower edge on both sides, where the head's lower edge meets the body. For the left side I'm converting coordinates with a scale of 3 and an offset of 220, 200, and the right side uses 70, 200, and I'm noting the inner corners of that junction.

I'm converting the wrist and front-corner points for the panel corner on both sides, plus a few of the crops, to pin down where the panel edges land.

python:
```python
def P(a,p,b,q,n):
    try: print(n,robot.to_world(a,p,pair=(b,q)))
    except Exception as e: print(n,e)
P('left',(315.7,285),'right',(156,285),'junction front')
P('left',(322.7,255),'right',(160.7,252.7),'panel fl')
P('wrist',(240,335),'right',(160.7,252.7),'panel fl w')
P('wrist',(253,210),'left',(315,240),'panel bl')
P('wrist',(483,355),'right',(70+430/3,200+168/3),'panel fr')
P('left',(342.6,319),'right',(182.5,321),'button')
P('left',(341,342),'right',(184.5,343.5),'knob')
c=[(p,[tuple(np.round(robot.to_world('wrist',p,z=z).xyz,3)) if hasattr(robot.to_world('wrist',p,z=z),'xyz') else robot.to_world('wrist',p,z=z) for z in (1.11,)]) for p in [(3,320),(3,205),(40,180),(500,360),(490,220)]]
for a in c: print(a)
robot.look('wrist',marks=[('world',(0.245,0.2,1.05),'a')])
```

Result:
```
junction front Spot (0.258, 0.046, 1.156) from left (316, 285) on two views (left + right)  rays 10.2 mm apart, 40° between them  (~3.7 mm per pixel)  ⚠ the rays pass 10 mm apart: the two pixels probably do not show the same point
panel fl Spot (0.274, 0.032, 1.229) from left (323, 255) on two views (left + right)  rays 1.1 mm apart, 41° between them  (~3.5 mm per pixel)
panel fl w Spot (0.273, 0.031, 1.230) from wrist (240, 335) on two views (wrist + right)  rays 1.4 mm apart, 55° between them  (~2.8 mm per pixel)
panel bl Spot (0.339, 0.030, 1.231) from wrist (253, 210) on two views (wrist + left)  rays 2.0 mm apart, 42° between them  (~3.5 mm per pixel)
panel fr Spot (0.277, -0.087, 1.230) from wrist (483, 355) on two views (wrist + right)  rays 4.2 mm apart, 69° between them  (~2.3 mm per pixel)
button Spot (0.232, -0.017, 1.074) from left (343, 319) on two views (left + right)  rays 0.4 mm apart, 39° between them  (~3.8 mm per pixel)
knob Spot (0.224, -0.018, 1.010) from left (341, 342) on two views (left + right)  rays 1.2 mm apart, 37° between them  (~4.1 mm per pixel)
((3, 320), [(0.267, 0.251, 1.11)])
((3, 205), [(0.375, 0.287, 1.11)])
((40, 180), [(0.404, 0.258, 1.11)])
((500, 360), [(0.28, -0.169, 1.11)])
((490, 220), [(0.401, -0.17, 1.11)])
[picture attached: wrist (marks)]
— step 0 of 450 · reply 2 of 60
```

Pictures seen: look: wrist (marks)

## Reply 3

Thinking:
I'm working out the top of the shape at z 1.23, estimating the head's x and y extents there. The underside of the head sits near 1.16, and the bowl's rim looks like it might top out around 1.13. I'm now checking whether the bowl reaches past the head's tip on the outside, since in the left view it seems to extend further than the tip does.

I'm settling on the hinge as an axis along x near the junction, and I'm working out the lift direction: the free end moves from +y toward up, which is a positive rotation about x. The fingers would slide in under the head's front lower edge near the tip, then push upward. I'm also checking whether the head width leaves enough room for the gripper.

I'm checking the reach: the grasp point sits near x 0.28, so the hand would need the base to back up about 0.25 to 0.3 before the dry run. Next I'm measuring the underside and the bowl rim from the left and right crops, tracing the handle ends to pin down their positions.

python:
```python
P('left',(252,277),'right',(105,268),'tip low')
P('left',(270,315),'right',(101.7,300),'handle L')
P('left',(300,313),'right',(130,301.7),'handle R')
P('left',(313,290),'right',(154,281),'rim R?')
for p in [(3,320),(40,180),(100,340),(100,187),(300,370),(300,196),(500,360),(490,220),(505,300)]:
    print(p,np.round(robot.to_world('wrist',p,z=1.225).xyz,3))
for d in (0,-.15,-.25,-.35):
  for x,y,z in [(0.17,0.14,1.12),(0.29,0.14,1.12),(0.29,0.06,1.32)]:
    for r in (0,90):
      m=robot.goto((x-d,y,z),pitch=0,yaw=0,roll=r,dry_run=True); print(d,(x,y,z),r,m.ok,str(m)[:160] if not m.ok else '')
```

Result:
```
tip low Spot (0.289, 0.186, 1.170) from left (252, 277) on two views (left + right)  rays 18.0 mm apart, 38° between them  (~4.1 mm per pixel)  ⚠ the rays pass 18 mm apart: the two pixels probably do not show the same point
handle L Spot (0.211, 0.163, 1.129) from left (270, 315) on two views (left + right)  rays 5.2 mm apart, 40° between them  (~3.8 mm per pixel)  ⚠ the rays pass 5 mm apart: the two pixels probably do not show the same point
handle R Spot (0.213, 0.095, 1.127) from left (300, 313) on two views (left + right)  rays 2.6 mm apart, 40° between them  (~3.7 mm per pixel)
rim R? Spot (0.259, 0.053, 1.154) from left (313, 290) on two views (left + right)  rays 8.8 mm apart, 40° between them  (~3.7 mm per pixel)  ⚠ the rays pass 9 mm apart: the two pixels probably do not show the same point
(3, 320) [0.267 0.157 1.225]
(40, 180) [0.35  0.16  1.225]
(100, 340) [0.263 0.102 1.225]
(100, 187) [0.348 0.123 1.225]
(300, 370) [ 2.600e-01 -1.000e-03  1.225e+00]
(300, 196) [0.353 0.006 1.225]
(500, 360) [ 0.275 -0.096  1.225]
(490, 220) [ 0.348 -0.097  1.225]
(505, 300) [ 0.304 -0.101  1.225]
0 (0.17, 0.14, 1.12) 0 False Move (dry run): NOT reachable: the hand gets within 5.0 cm and 36 deg of it with the base where it is  target (0.170, 0.140, 1.120) pitch 0 yaw 0 roll 0
  note:
0 (0.17, 0.14, 1.12) 90 False Move (dry run): NOT reachable: the hand gets within 8.4 cm and 37 deg of it with the base where it is  target (0.170, 0.140, 1.120) pitch 0 yaw 0 roll 90
  note
0 (0.29, 0.14, 1.12) 0 False Move (dry run): NOT reachable: the hand gets within 6.3 cm and 7 deg of it with the base where it is  target (0.290, 0.140, 1.120) pitch 0 yaw 0 roll 0
  note: 
0 (0.29, 0.14, 1.12) 90 True 
0 (0.29, 0.06, 1.32) 0 True 
0 (0.29, 0.06, 1.32) 90 True 
-0.15 (0.17, 0.14, 1.12) 0 False Move (dry run): NOT reachable: the hand gets within 6.3 cm and 6 deg of it with the base where it is  target (0.320, 0.140, 1.120) pitch 0 yaw 0 roll 0
  note: 
-0.15 (0.17, 0.14, 1.12) 90 True 
-0.15 (0.29, 0.14, 1.12) 0 False Move (dry run): NOT reachable: the hand gets within 2.8 cm and 12 deg of it with the base where it is  target (0.440, 0.140, 1.120) pitch 0 yaw 0 roll 0
  note:
-0.15 (0.29, 0.14, 1.12) 90 False Move (dry run): NOT reachable: the hand gets within 4.0 cm and 25 deg of it with the base where it is  target (0.440, 0.140, 1.120) pitch 0 yaw 0 roll 90
  note
-0.15 (0.29, 0.06, 1.32) 0 True 
-0.15 (0.29, 0.06, 1.32) 90 True 
-0.25 (0.17, 0.14, 1.12) 0 False Move (dry run): NOT reachable: the hand gets within 2.5 cm and 11 deg of it with the base where it is  target (0.420, 0.140, 1.120) pitch 0 yaw 0 roll 0
  note:
-0.25 (0.17, 0.14, 1.12) 90 False Move (dry run): NOT reachable: the hand gets within 3.6 cm and 24 deg of it with the base where it is  target (0.420, 0.140, 1.120) pitch 0 yaw 0 roll 90
  note
-0.25 (0.29, 0.14, 1.12) 0 False Move (dry run): NOT reachable: the hand gets within 4.1 cm and 16 deg of it with the base where it is  target (0.540, 0.140, 1.120) pitch 0 yaw 0 roll 0
  note:
-0.25 (0.29, 0.14, 1.12) 90 False Move (dry run): NOT reachable: the hand gets within 5.2 cm and 27 deg of it with the base where it is  target (0.540, 0.140, 1.120) pitch 0 yaw 0 roll 90
  note
-0.25 (0.29, 0.06, 1.32) 0 True 
-0.25 (0.29, 0.06, 1.32) 90 True 
-0.35 (0.17, 0.14, 1.12) 0 False Move (dry run): NOT reachable: the hand gets within 3.9 cm and 16 deg of it with the base where it is  target (0.520, 0.140, 1.120) pitch 0 yaw 0 roll 0
  note:
-0.35 (0.17, 0.14, 1.12) 90 False Move (dry run): NOT reachable: the hand gets within 5.0 cm and 27 deg of it with the base where it is  target (0.520, 0.140, 1.120) pitch 0 yaw 0 roll 90
  note
-0.35 (0.29, 0.14, 1.12) 0 False Move (dry run): NOT reachable: the hand gets within 4.3 cm and 16 deg of it with the base where it is  target (0.640, 0.140, 1.120) pitch 0 yaw 0 roll 0
  note:
-0.35 (0.29, 0.14, 1.12) 90 False Move (dry run): NOT reachable: the hand gets within 4.4 cm and 20 deg of it with the base where it is  target (0.640, 0.140, 1.120) pitch 0 yaw 0 roll 90
  note
-0.35 (0.29, 0.06, 1.32) 0 True 
-0.35 (0.29, 0.06, 1.32) 90 True 
— step 0 of 450 · reply 3 of 60
```

## Reply 4

Thinking:
I can't reach that level at z=1.12 because the arm is already stretched near its joint limits. A 45-degree pitch looks more workable, with the fingertips hooking under the front edge of the head. Coming in from the left side is another option, but gripping the head by its sides is probably too wide at the top, so I'll set that aside.

I'm checking whether a fingertip-under-the-edge grip near 30 to 45 degrees clears the bowl rim, and the numbers look like it does with room to spare. The head pivot is probably near the back, so I'll dry-run a rotation of about 70 degrees around that point.

python:
```python
for d in (0,-.1,-.2,-.3):
 for left in (0,.14,.25):
  for pit in (20,30,40,50):
   for r in (0,90,-90):
    o=[]
    for x,y,z in [(0.21,0.14,1.20),(0.285,0.14,1.145)]:
      m=robot.goto((x-d,y-left,z),pitch=pit,yaw=0,roll=r,dry_run=True); o.append(m.ok)
    if all(o): print(d,left,pit,r)
```

Result:
```
0 0 30 0
0 0 30 90
0 0 30 -90
0 0 40 0
0 0 40 90
0 0 40 -90
0 0 50 0
0 0 50 90
0 0 50 -90
0 0.14 50 0
0 0.14 50 90
0 0.14 50 -90
0 0.25 30 90
0 0.25 30 -90
0 0.25 40 0
0 0.25 40 90
0 0.25 40 -90
0 0.25 50 0
0 0.25 50 90
0 0.25 50 -90
-0.1 0 20 0
-0.1 0 20 90
-0.1 0 20 -90
-0.1 0 30 0
-0.1 0 30 90
-0.1 0 30 -90
-0.1 0 40 0
-0.1 0 40 90
-0.1 0 40 -90
-0.1 0 50 0
-0.1 0 50 90
-0.1 0 50 -90
-0.1 0.14 20 90
-0.1 0.14 20 -90
-0.1 0.14 30 0
-0.1 0.14 30 90
-0.1 0.14 30 -90
-0.1 0.14 40 0
-0.1 0.14 40 90
-0.1 0.14 40 -90
-0.1 0.14 50 0
-0.1 0.14 50 90
-0.1 0.14 50 -90
-0.1 0.25 20 0
-0.1 0.25 20 90
-0.1 0.25 20 -90
-0.1 0.25 30 0
-0.1 0.25 30 90
-0.1 0.25 30 -90
-0.1 0.25 40 0
-0.1 0.25 40 90
-0.1 0.25 40 -90
-0.1 0.25 50 0
-0.1 0.25 50 90
-0.1 0.25 50 -90
-0.2 0 20 0
-0.2 0 20 90
-0.2 0 20 -90
-0.2 0 30 0
-0.2 0 30 90
-0.2 0 30 -90
-0.2 0 40 0
-0.2 0 40 90
-0.2 0 40 -90
-0.2 0 50 0
-0.2 0 50 90
-0.2 0 50 -90
-0.2 0.14 20 0
-0.2 0.14 20 90
-0.2 0.14 20 -90
-0.2 0.14 30 0
-0.2 0.14 30 90
-0.2 0.14 30 -90
-0.2 0.14 40 0
-0.2 0.14 40 90
-0.2 0.14 40 -90
-0.2 0.14 50 0
-0.2 0.14 50 90
-0.2 0.14 50 -90
-0.2 0.25 20 0
-0.2 0.25 20 90
-0.2 0.25 20 -90
-0.2 0.25 30 0
-0.2 0.25 30 90
-0.2 0.25 30 -90
-0.2 0.25 40 0
-0.2 0.25 40 90
-0.2 0.25 40 -90
-0.2 0.25 50 0
-0.2 0.25 50 90
-0.2 0.25 50 -90
-0.3 0 20 0
-0.3 0 20 90
-0.3 0 20 -90
-0.3 0 30 0
-0.3 0 30 90
-0.3 0 30 -90
-0.3 0 40 0
-0.3 0 40 90
-0.3 0 40 -90
-0.3 0 50 0
-0.3 0 50 90
-0.3 0 50 -90
-0.3 0.14 20 0
-0.3 0.14 20 90
-0.3 0.14 20 -90
-0.3 0.14 30 0
-0.3 0.14 30 90
-0.3 0.14 30 -90
-0.3 0.14 40 0
-0.3 0.14 40 90
-0.3 0.14 40 -90
-0.3 0.14 50 0
-0.3 0.14 50 90
-0.3 0.14 50 -90
-0.3 0.25 20 0
-0.3 0.25 20 90
-0.3 0.25 20 -90
-0.3 0.25 30 0
-0.3 0.25 30 90
-0.3 0.25 30 -90
-0.3 0.25 40 0
-0.3 0.25 40 90
-0.3 0.25 40 -90
-0.3 0.25 50 0
-0.3 0.25 50 90
-0.3 0.25 50 -90
— step 0 of 450 · reply 4 of 60
```

## Reply 5

Thinking:
I'm settling on a base back offset of 0.1 with pitch 35 and roll 90, since the hand is thin along y at that roll. I also need to work out the starting roll so both rotations stay comfortable. Then I'm deciding whether to lift the hand first, because its fingertips are only about 5 cm above the target, and I'm routing it through a waypoint at x = 0.15.

I'm picking a waypoint at x = 0.15, y = 0.14, z = 1.28 to lift the hand before the next move, then heading toward x = 0.21.

python:
```python
print(robot.drive(-0.12,0,0))
print(robot.goto((0.15,0.14,1.27),pitch=35,yaw=0,roll=0,grip='close'))
print(robot.goto((0.205,0.14,1.205),pitch=35))
robot.look('all',tile=True)
robot.look('left',crop=(200,130,400,330),zoom=3,marks=[('world',(0.285,0.14,1.145),'t')])
robot.look('wrist',marks=[('world',(0.285,0.14,1.145),'t')])
```

Result:
```
Drive: base at (-0.125, 0.000) heading 0  16 steps  [434 steps left]
Move: at (0.149, 0.134, 1.264) pitch 37 yaw 1 roll 0  ±9 mm 2°  19 steps  [415 steps left]
Move: at (0.201, 0.139, 1.205) pitch 35 yaw 0 roll 0  ±4 mm 0°  12 steps  [403 steps left]
[picture attached: wrist (marks)]
— step 47 of 450 · reply 5 of 60
```

Pictures seen: look: left, right, wrist (side by side); look: left (marks, crop); look: wrist (marks)

## Reply 6

Thinking:
I'm checking whether the head's bottom edge sits higher at the tip region, since the marker projects onto that low edge. The camera ray through pixel (254,350) seems to clip the edge near x≈0.26, and I'm testing a slightly lower z and x≈0.275 at a 30° pitch, which the finger seems to clear. The planetary block sits below x≈0.28, and there's a possible collision at the attachment edge around y≈0.14 that I'm weighing against keeping x fixed.

I'm settling on x = 0.27, and then I'll compute the pixel's z value with to_world.

Text:
The mixer's head hinges on its right side, so I'm hooking the closed fingers under the front lower edge of its free (left) end. Then I'll swing it upward.

python:
```python
for z in (1.17,1.155,1.14,1.12): print(z,robot.to_world('wrist',(254,350),z=z).xyz)
print(robot.goto((0.225,0.14,1.15),pitch=35))
m=robot.goto((0.272,0.14,1.128),pitch=30,speed=0.12);print(m)
robot.look('all',tile=True)
robot.look('wrist')
for a in (30,60,80):
    print(robot.arc((0.27,-0.05,1.16),a,axis='x',dry_run=True))
```

Result:
```
1.17 (0.2586, 0.1398, 1.17)
1.155 (0.271, 0.14, 1.155)
1.14 (0.2834, 0.1401, 1.14)
1.12 (0.2999, 0.1403, 1.12)
Move: at (0.223, 0.140, 1.152) pitch 35 yaw 0 roll 0  ±3 mm 0°  10 steps  [393 steps left]
Move: at (0.270, 0.141, 1.137) pitch 30 yaw 0 roll 0  ±9 mm 0°  15 steps  [378 steps left]
Move (dry run): reachable  target (0.270, 0.127, 1.235) pitch 26 yaw 16 roll 34
Move (dry run): reachable  target (0.270, 0.065, 1.314) pitch 14 yaw 26 roll 63
Move (dry run): reachable  target (0.270, 0.006, 1.344) pitch 5 yaw 30 roll 81
— step 72 of 450 · reply 6 of 60
```

Pictures seen: look: left, right, wrist (side by side); look: wrist

## Reply 7

Thinking:
I'm placing the fingers just under the head at the front, then reaching in a bit further and using an arc.

python:
```python
print(robot.push_arc((0.27,-0.05,1.16),80,axis='x'))
print(robot.state())
robot.look('all',tile=True)
```

Result:
```
EpisodeOver: the environment reports SUCCESS: the task is complete
— step 203 of 450 · reply 7 of 60
The episode is over: the environment reports SUCCESS: the task is complete.
```

## After the episode

I don't have an explicit success signal, but the episode ends on its own when it completes, and with 378 steps left the outcome is probably a success. The message itself doesn't confirm it, so I should say that plainly rather than claim it.
The stand mixer head should now be open, but I didn't get an explicit success message or a final picture. The episode ended during the lifting push with about 378 of the 450 steps left before it. An early end like that normally means the benchmark judged the task complete.

I backed the base up about 12 cm and slid the closed fingers under the front lower edge of the head's free end. From there I pushed it up around its hinge on the right side, aiming for up to 80 degrees. The session closed before I could check how far the head turned.
</record>
