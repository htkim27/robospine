### CoffeeSetupMug (339 steps)
Scene: An upright mug (about 10 cm tall) stood on the counter in front of and slightly right of a coffee machine, its handle pointing back toward the robot and to the right. The machine's tray was about 6 cm above the counter, and the spout left only about 2 cm above the mug once it was raised to tray height.
Key: The mug was held by its handle with a level hand, carried upright at just over tray height until its centre was under the spout, then set down and released. The episode did not end at release or after a 15 cm retreat, but 7 steps into a further move back and up, so clear the hand well away from the mug.
1. Home the arm and drive the base straight back.
   before: Base at its start pose, mug centre 0.28 m ahead in x, hand empty and raised. -0.28: metres backward, giving the arm room for a level hand at both mug and tray.
   code:
       print(robot.home())
       print(robot.drive(forward=-0.28,left=0,turn=0))
   after: Base at (-0.288, 0). Dry runs with a level hand at yaw 20 and 40 reach the mug, a point 14 cm before it, and the tray. (step 89)
   why: From the start pose, level poses at the mug were unreachable at yaw 0 and -30, and near a joint limit at yaw 30.
2. Line up the open, level hand behind the handle.
   before: Hand empty at (0.082, -0.266, 1.041), base unchanged. H: the handle's outer bar, triangulated from two camera views; y: heading 35°, roughly from the handle toward the mug; u: unit vector along it. Target is 11 cm short of H and 2 cm higher, gripper 0.6 open.
   code:
       y=35;ya=math.radians(y);u=np.array([math.cos(ya),math.sin(ya),0]);H=np.array([0.234,-0.216,0.98])
       print(robot.goto(tuple(H-u*0.11+[0,0,0.02]),pitch=0,yaw=y,roll=0,grip=0.6))
   after: Hand at (0.141, -0.274, 1.001), yaw 37, level, facing the handle. (step 180)
   why: An earlier approach at yaw 52, from farther right (y -0.32), was blocked by contact and cost 76 steps.
3. Advance slowly onto the handle, close, and lift straight up.
   before: Hand 11 cm short of the handle, gripper 0.6 open. H, u, y as before; 0.006: 6 mm past the bar; 0.085: lift in metres.
   code:
       m=robot.goto(tuple(H+u*0.006),pitch=0,yaw=y,roll=0,speed=0.12);print(m)
           g=robot.gripper('close');print(g)
           if g.holding: print(robot.goto(by=(0,0,0.085),speed=0.1))
   after: Holding something about 1.8 cm wide; grasp point at (0.238, -0.212, 1.063), mug off the counter. (step 233)
4. Turn the hand to yaw 18 with the mug in front of the machine, then slide it in under the spout.
   before: Mug held at yaw 35, base unchanged. off: mug centre minus grasp point at yaw 35; o: off rotated to yaw 18. (0.295, -0.105): mug centre before the machine; (0.418, -0.097): mug centre under the spout, triangulated at (0.421, -0.097, 1.108). 1.05: grasp height 0.98 on the counter plus 7 cm, so the base just clears the tray (top about 0.99) and the rim passes under the spout.
   code:
       off=np.array([0.0445,0.050])
       y2=18;t=math.radians(y2-35);o=np.array([off[0]*math.cos(t)-off[1]*math.sin(t),off[0]*math.sin(t)+off[1]*math.cos(t)])
       g1=(0.295-o[0],-0.105-o[1],1.052);g2=(0.418-o[0],-0.097-o[1],1.05)
       r=robot.goto(g1,pitch=0,yaw=y2,roll=0,speed=0.12);print(r)
           r=robot.goto(g2,pitch=0,yaw=y2,roll=0,speed=0.08);print(r)
   after: Grasp point at (0.358, -0.130, 1.049), still holding; both moves arrived within 3 mm. (step 288)
   why: Dry runs reached the tray poses at yaw 15 to 25, but not at 0 to 10.
5. Lower the mug onto the tray and open the gripper partly.
   before: Mug held under the spout, just above the tray. -0.009: slightly more than the estimated gap to the tray; 0.45: enough opening to free the handle.
   code:
       print(robot.goto(by=(0,0,-0.009),speed=0.05))
       print(robot.gripper(0.45))
   after: Hand came down only about 4 mm, to z 1.045; gripper open about 3.6 cm. Episode still running. (step 305)
6. Back straight out along the hand's heading, then farther back and up.
   before: Mug released on the tray, fingers still around the handle. 18: the hand's yaw; 0.16: metres back along it; then 8 cm back and 3 cm up.
   code:
       t=math.radians(18)
       print(robot.goto(by=(-0.16*math.cos(t),-0.16*math.sin(t),0.0),speed=0.15))
       print(robot.goto(by=(-0.08,0,0.03)))
   after: The first retreat ended at (0.210, -0.181, 1.043) at step 332 without success; success came during the second. (step 339)
