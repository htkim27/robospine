### CloseToasterOvenDoor (288 steps)
Scene: The toaster oven on the counter (surface z about 0.92) had its door folded down flat toward the robot: hinge edge at x 0.36, free edge at x 0.17, both at z about 1.00, left corner at y about 0.045. The robot faced the oven along +x, and there was room under the free edge for closed fingers.
Key: The closed gripper went under the free edge near the door's left corner, lifted it and swung it up around the hinge until the arm strained. The hand then backed off, the base drove 10 cm closer, and the episode ended in success during the arm's forward push at z about 1.14 toward the oven.
1. Back the base away from the counter and close the gripper.
   before: Base at x 0, too close to reach under the door. -0.4: metres backward, putting the base about 0.58 m from the door's free edge.
   code:
       print(robot.drive(-0.4,0,0))
       print(robot.gripper('close'))
   after: Base at x -0.408, gripper closed and empty. (step 39)
2. Bring the hand down in front of the free edge, to below door height.
   before: Free edge at x 0.17, z 1.00; left corner at y 0.045. x 0.06-0.07: about 10 cm in front of the edge; y 0.012: about 3 cm inside the left corner; z 1.10: 10 cm above the door, then 0.965: 3.5 cm below it. Pitch 38 tilts the fingers down, roll 90.
   code:
       print(robot.drive(0.06,0,0))
       print(robot.goto((0.06,0.012,1.10),pitch=38,yaw=0,roll=90))
       print(robot.goto((0.07,0.012,0.965)))
   after: Base at x -0.344; hand at (0.070, 0.013, 0.972), pitch 38, in front of and below the free edge. (step 112)
   why: From base x -0.408, dry runs at pitch 15 and 30 could not reach the low points; pitch 45 could.
3. Slide the fingers forward to the free edge, below the door.
   before: Hand 10 cm in front of the edge. Target x 0.185: just past the edge (0.17); z 0.948: 5 cm below the door.
   code:
       m=robot.goto((0.185,0.022,0.948),speed=0.15);print(m)
   after: Stopped 24 mm short at (0.162, 0.015, 0.950) with the wrist joint at its limit. (step 138)
4. Drive slightly closer, then lift the free edge with a steeper pitch.
   before: Hand at the edge, 5 cm below the door. 0.035: metres forward. Targets: x 2-4 cm past the free edge, z 3 cm then 10 cm above the flat door; pitch 42 instead of 38.
   code:
       print(robot.drive(0.035,0,0)); print(robot.state())
       for q in [(0.195,0.018,1.03),(0.215,0.018,1.10)]:
           m=robot.goto(q,pitch=42,speed=0.15);print(m)
           if not m.ok: break
   after: Base at x -0.320; hand stopped 25 mm short of the first target at (0.177, 0.016, 1.013), with the door lifting and tilted. (step 189)
   why: The wrist had hit its limit at pitch 38 from the previous base position.
5. Swing the door up by pushing in an arc around its hinge.
   before: Fingers under the partly lifted door. (0.36, 0.016, 0.985): hinge x, hand y, about hinge z; 85: degrees to turn; axis y: along the hinge.
   code:
       p=robot.push_arc((0.36,0.016,0.985),85,axis='y',press=0.05)
   after: Hand went 29 of 85 degrees, then the arm strained and pulled back 5 cm to (0.240, 0.007, 1.109); door nearly upright but not shut. (step 254)
6. Back the hand off, drive closer, and push the upper part of the door forward.
   before: Door nearly upright, base at x -0.323. x 0.20: 4 cm back from the hand; z 1.14: about 14 cm above the hinge; 0.1: metres forward; x 0.40: 4 cm beyond the hinge, so the hand presses the door shut.
   code:
       print(robot.goto((0.20,-0.01,1.14),pitch=50))
       print(robot.drive(0.1,0,0))
       m=robot.goto((0.40,-0.01,1.145),pitch=50,speed=0.15);print(m)
   after: Base at x -0.225 after the drive; success came 8 steps into the final forward push. (step 288)
   why: The arc push had stopped with the elbow opened too wide; its note advised driving closer if nothing was in the way.
