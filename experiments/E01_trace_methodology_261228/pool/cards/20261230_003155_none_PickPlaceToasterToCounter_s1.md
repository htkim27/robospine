### PickPlaceToasterToCounter (300 steps)
Scene: A slice of toast stood in a toaster slot, its long side pointing away from the robot and its top about 5 cm above the rim (rim z about 1.105, toast top 1.157). An upper cabinet (front edge x about 0.42, underside z about 1.46) hung over the toaster, and the plate lay on the counter nearer the robot and to the left.
Key: The hand came in tilted (pitch 60) under the cabinet, gripped the exposed toast across its thickness, backed it out and released it low over the plate. Success did not come at release or during the first 12 cm retreat, but about 10 steps into the next move, as the empty hand moved up and further away.
1. Bring the open, tilted hand in from the front and down over the exposed toast.
   before: Base at its start (0, 0), hand empty in front of the toaster at (0.416, -0.141, 1.217), pitch 57. Toast spans x 0.56-0.68 at y -0.14. First target: short of the toast and about 4 cm above its top. Second target: x near the toast's middle, y its centre line, z about 2 cm above the toaster rim. Yaw 0 makes the fingers close across the toast's thickness.
   code:
       m=robot.goto((0.55,-0.140,1.20),pitch=60,yaw=0,grip=0.5);print(m)
           m=robot.goto((0.615,-0.140,1.122),speed=0.12);print(m)
   after: Hand at (0.613, -0.141, 1.125), pitch 60, fingers either side of the toast. (step 87)
   why: An earlier move toward (0.50, -0.12, 1.28) at pitch 90 was blocked, probably by the upper cabinet.
2. Close the gripper on the toast.
   before: Open fingers either side of the part of the toast above the rim.
   code:
           g=robot.gripper('close');print(g)
   after: Holding something about 1.8 cm wide. (step 92)
3. Lift the toast, then back it out toward the robot.
   before: Toast gripped in the slot. 0.09: lift in metres. (0.40, -0.14, 1.27): same y, about 20 cm back toward the robot and higher, clear of the toaster.
   code:
       m=robot.goto(by=(0,0,0.09),speed=0.12);print(m)
       m=robot.goto((0.40,-0.14,1.27),pitch=50,yaw=0);print(m)
   after: The lift stopped 15 mm short at z 1.198. The hand then reached (0.406, -0.139, 1.262), still holding the toast. (step 152)
   why: More height over the toaster was not available: between these two moves, a tilt to pitch 45 at z 1.232 was blocked and the hand was pulled back about 4 cm. Backing out then worked.
4. Carry the toast over the plate and turn the hand so the toast leans over sideways.
   before: Toast held in front of the toaster. Plate centre (0.341, 0.094), top z 0.940. First target: near the plate, high up. Second: grasp point over the plate, 18 cm above it. A = pitch 41.6, yaw 48, roll 59: the pitch-60 grasp rotated 40° about the x axis, the toast's long direction.
   code:
       print(robot.goto((0.33,0.05,1.25)))
       m=robot.goto((.33,.093,1.12),**A);print(m)
   after: Hand at (0.329, 0.091, 1.120), pitch 42, yaw 46, roll 56, holding the toast, which reached further forward than the fingers. (step 193)
5. Raise the hand a little, back the base away, then bring the hand back and down.
   before: Hand over the plate, base at (0, 0). 0.03: lift in metres; -0.15: base backward in metres. (.27, .09, 1.055): about 7 cm short of the plate centre in x, because the toast sat forward of the fingers; z about 11 cm above the plate.
   code:
       print(robot.goto(by=(0,0,0.03)))
       print(robot.drive(-0.15,0,0))
       m=robot.goto((.27,.09,1.055),**A);print(m)
   after: Base at (-0.157, 0), hand at (0.263, 0.090, 1.052), toast's lowest corner about 5 cm above the plate. (step 234)
   why: With the base at its start, this hand pose was out of reach; after backing off it was reachable.
6. Lower the toast to the plate, open the fingers and wait.
   before: Toast held tilted just above the plate. (.288, .082, 1.012): x about 5 cm short of the plate centre, y about 1 cm off it, z about 7 cm above the plate top, so the toast's low corner is near the plate. 0.6: gripper opening; 10: steps to wait.
   code:
       m=robot.goto((.288,.082,1.012),speed=0.1,**A);print(m)
           print(robot.gripper(0.6)); print(robot.wait(10))
   after: Gripper open (gap about 4.5 cm); the toast was on the plate, leaning on the lower finger. The episode had not ended. (step 269)
7. Slide the open hand straight back out along its pointing direction, then move it up and away.
   before: Open hand at (0.287, 0.081, 1.014) with the toast leaning on a finger. a and y are the hand's pitch and yaw; v is the reverse of its pointing direction; 0.12 is metres. (0, -.08, .12): 8 cm sideways toward -y, away from the plate centre, and 12 cm up.
   code:
       a=math.radians(41);y=math.radians(48)
       v=-np.array([math.cos(a)*math.cos(y),math.cos(a)*math.sin(y),-math.sin(a)])
       m=robot.goto(by=tuple(v*0.12),speed=0.15);print(m)
       print(robot.goto(by=(0,-.08,.12)))
   after: The slide ended at (0.229, 0.018, 1.089) at step 290 with no success yet; success came during the up-and-away move. (step 300)
