### PickPlaceDrawerToCounter (605 steps)
Scene: The drawer was already open, with the tongs flat on its floor (z 0.70), pointing away from the robot: hinge end at x 0.25, head at x 0.45, under the counter. The counter edge (x about 0.33, top z about 0.92) and the drawer front (x about 0.10, top about 0.87) left only a gap of roughly 20 cm for the hand.
Key: With the base moved back and squared up behind the drawer, the hand reached the hinge end of the tongs, which it had not done in three tries from the first base pose. The episode did not end at release or after the 12 cm rise, but 17 steps later, while the empty hand was moving back and up away from the tongs.
1. Raise the hand out of the drawer, then drive the base back and sideways until it is in line with the tongs.
   before: Base at (0, 0), hand stuck in the drawer 4 cm above the grasp, gripper empty and open 0.70. by: 27 cm up in total, to well above the counter. x -0.33: about 0.6 m behind the grasp point; y -0.42: the y of the grasp point; heading 0 faces the drawer.
   code:
       print(robot.goto(by=(-.03,0,.12)))
       print(robot.goto(by=(0,0,.15)))
       print(robot.drive(to=(-0.33,0.0),heading=0))
       print(robot.drive(to=(-0.33,-0.42),heading=0))
   after: Base at (-0.330, -0.428), heading 0; hand at z 1.01, clear of drawer and counter. (step 281)
   why: From base (0, 0) the descent stopped 3 to 6 cm high at pitch 72, 87 and 79. From the new base it went all the way down at pitch 82.
2. Bring the hand over the drawer, then down to just above the gap.
   before: Hand off to the side at (-0.09, -0.87, 1.01). First point: short of the grasp and above the counter; second: about 1 cm short of the grasp in x, 20 cm above it. yaw 14: along the tongs, hinge to head.
   code:
       print(robot.goto((0.15,-.45,1.05),pitch=80,yaw=14))
       print(robot.goto((0.26,-0.432,0.90),pitch=80,yaw=14))
   after: Hand at (0.256, -0.433, 0.905), above the hinge end, not blocked. (step 346)
3. Go down slowly around the hinge end and close.
   before: Hand 20 cm above the tongs, gripper open 0.70. g2: 2 cm from the hinge end towards the head, in the part not under the counter; z about 0.5 cm above the drawer floor. yaw 13: along the tongs.
   code:
       g2=np.array([0.272,-0.430,0.706])
       m=robot.goto(tuple(g2),pitch=82,yaw=13,speed=0.12);print(m)
           g=robot.gripper('close');print(g)
   after: Hand at (0.272, -0.430, 0.710); gripper holding, 2.5 cm wide. (step 392)
4. Lift a little, pull the tongs back towards the robot from under the counter, then lift straight up.
   before: Tongs held at the hinge end, head about 12 cm under the counter. by: 3.5 cm off the floor, then 14 cm back in total while rising, then 20 cm up to clear the counter top.
   code:
               print(robot.goto(by=(0,0,.035),speed=0.12))
               print(robot.goto(by=(-.09,0,.03),speed=0.12))
       for a in [dict(by=(-.015,0,.065)),dict(by=(-.035,0,.01))]:
           m=robot.goto(speed=.12,**a);print(m)
           m=robot.goto(by=(0,0,.20),speed=.15);print(m)
   after: Hand at (0.138, -0.429, 1.037), still holding (2.2 cm). (step 485)
5. Carry the tongs over the counter and lower them onto it.
   before: Hand above the drawer, higher than the counter. x 0.44: about 11 cm in from the counter edge; y -0.39: nearly straight ahead; z 1.02: 10 cm above the counter, then 0.94, then 0.929, about 1 cm above it.
   code:
           m=robot.goto((0.40,-0.40,1.02),pitch=82,yaw=13);print(m)
       print(robot.goto((0.44,-0.39,0.94),pitch=82,yaw=13,speed=.15))
       print(robot.goto((0.44,-0.39,0.929),pitch=82,yaw=13,speed=.08))
   after: Hand at (0.441, -0.390, 0.931), not blocked. (step 544)
6. Open the gripper, rise, then move the hand back and up, away from the tongs.
   before: Hand about 1 cm above the counter top with the tongs. by: 12 cm straight up, then 20 cm back towards the robot and 8 cm up.
   code:
       print(robot.gripper('open'))
       print(robot.goto(by=(0,0,.12)))
       print(robot.goto(by=(-.2,0,.08)))
   after: Gripper empty at step 558, hand at z 1.047 at step 588; success was reported during the last move. (step 605)
