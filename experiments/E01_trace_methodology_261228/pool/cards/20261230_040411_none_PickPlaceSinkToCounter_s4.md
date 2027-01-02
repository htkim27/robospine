### PickPlaceSinkToCounter (270 steps)
Scene: Broccoli (about 5 cm) lay in the open on the sink floor (z about 0.735), 0.5 m ahead of the base. The plate was on the counter to the left (z taken as about 0.93), about 0.49 m away in y and within arm's reach without driving; it gave no stereo depth.
Key: The broccoli was held from above, carried high to the plate, lowered until the hand stopped, and released. Success did not come at release or during the 16 cm lift, but 18 steps into robot.home(), while the empty hand was moving away.
1. Move the open hand above the broccoli.
   before: Base at its start pose, not moved in the episode; hand empty. b: the measured broccoli; c: its centre; on_z: the sink floor under it, so the hand goes 14 cm above that floor, pointing down, at the measured grip yaw (64°).
   code:
       b=robot.measure('broccoli');print(b)
       c=b.center
       print(robot.goto((c[0],c[1],b.on_z+0.14),pitch=90,yaw=b.grip_yaw,grip=0.9))
   after: Hand at (0.505, 0.081, 0.880), above the broccoli. (step 47)
2. Lower onto the broccoli and close lightly.
   before: Hand open above the broccoli, which was measured again from here. c: new centre (0.501, 0.081); 0.747: about 1 cm above the sink floor (0.738); yaw 52: judged from the wrist picture.
   code:
       c=b.center
       print(robot.goto((c[0],c[1],0.747),pitch=90,yaw=52))
       g=robot.gripper('light');print(g)
   after: Holding, fingers 5.1 cm apart. (step 77)
3. Lift the broccoli out of the sink.
   before: Broccoli held at z 0.754. 0.36: rise in metres, to about 1.11, some 18 cm above the counter.
   code:
           print(robot.goto(by=(0,0,0.36)))
   after: BLOCKED: the arm pressed on something and pulled back, ending tilted at (0.427, 0.083, 1.084), 82 mm off target but above the counter and still holding. (step 131)
4. Carry it high to above the plate, through a point on the way.
   before: Hand tilted above the sink, holding. (0.36, 0.35, 1.1): a point at the plate's x, just over halfway in y, about 17 cm above the counter, with the hand upright again. (0.365, 0.572): plate centre, from its pixel in the left picture with to_world at an assumed counter z; 1.08: about 15 cm above the counter.
   code:
       m=robot.goto((0.36,0.35,1.1),pitch=90,yaw=60,roll=0);print(m)
       if m.ok:
           m=robot.goto((0.365,0.572,1.08),pitch=90,yaw=70);print(m)
   after: Hand upright at (0.364, 0.567, 1.081), still holding; gap down from 5.1 to 4.8 cm. (step 183)
5. Lower slowly to the plate until the hand stops.
   before: Hand 15 cm above the plate, holding. (0.367, 0.571): plate centre, confirmed by a wrist-picture pixel at z=0.93; 0.965: 3.5 cm above that z; -0.02: a further 2 cm down.
   code:
       m=robot.goto((0.367,0.571,0.965),pitch=90,yaw=70,speed=0.12);print(m)
       print(robot.goto(by=(0,0,-0.02),speed=0.08))
   after: Hand stopped at z 0.959, 12 mm short of the target. (step 223)
6. Open, lift straight up, then send the arm home.
   before: Broccoli held at the plate, hand at (0.367, 0.569, 0.959). 0.16: rise in metres to clear it.
   code:
       print(robot.gripper('open'))
       print(robot.goto(by=(0,0,0.16)))
       print(robot.home())
   after: Gripper open at step 232, hand at z 1.114 at step 252; SUCCESS during home(). (step 270)
   why: The episode was still running after the release and the lift; it ended only during the move home.
