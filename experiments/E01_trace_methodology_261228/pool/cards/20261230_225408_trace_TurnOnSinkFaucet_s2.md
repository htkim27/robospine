### TurnOnSinkFaucet (172 steps)
Scene: Faucet with a central pipe (y about 0.01) whose spout arches toward -x, and a short upright lever on its -y side (tip about 0.67, -0.051, 1.029; root z about 0.98). The gap between lever and pipe is only about 6 cm in y, so a finger must enter it from above.
Key: The closed fingertip was lowered between lever and pipe with the hand flattened to pitch 42, then pulled in -y, away from the pipe. The episode ended during this pull; the lever's final position was not seen.
1. Stage the closed hand on the lever's side of the faucet, pointing at the pipe.
   before: Episode start, arm blocking part of the view. x, y, z: about 17 cm out in -y from the lever and 14 cm above its tip; yaw 90: hand points in +y, from lever to pipe.
   code:
       print(robot.goto((0.60,-0.22,1.17),pitch=55,yaw=90,roll=0,grip='close'))
   after: Hand at (0.598, -0.223, 1.171), pitch 55, yaw 91, fingers closed. (step 59)
2. With a flat hand, go above the lever, then over it, then down into the gap between lever and pipe.
   before: Hand at (0.672, -0.021, 1.081), pitch 60, blocked above the gap after a failed descent. x 0.672: measured lever x. Waypoints: y 2.4 cm outside the lever and 9 cm above its tip; y 2.3 cm inside the lever and 4.6 cm above; y 2.5 cm inside the lever (about 3.5 cm short of the pipe) at lever-tip height.
   code:
       A=dict(pitch=42,yaw=90,roll=0)
       for q,s in [((0.672,-0.075,1.12),.25),((0.672,-0.028,1.075),.2),((0.672,-0.026,1.025),.12)]:
           m=robot.goto(q,speed=s,**A);print(m);ok=ok and m.ok
   after: Fingertip at (0.671, -0.025, 1.027), pitch 42, between lever and pipe; no block reported. (step 151)
   why: The same descent at pitch 60 was blocked 5.4 cm too high; at pitch 42 it went through. The contact was presumed to be the wrist-camera side of the hand on the pipe.
3. Pull the lever away from the pipe, slowly.
   before: Closed fingertip in the gap at lever-tip height, hand still pointing in +y. by: 8 cm in -y (from pipe toward and past the lever) and 1.2 cm down; same hand angles A.
   code:
           print(robot.goto(by=(0,-0.08,-0.012),speed=.12,**A))
   after: The environment reported SUCCESS during this move; no final hand position was reported. (step 172)
