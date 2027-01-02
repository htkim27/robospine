### CloseToasterOvenDoor (372 steps)
Scene: A toaster oven on a counter (z 0.92), its door hinged at the bottom and lying open, nearly level, towards the robot: front edge x 0.20, hinge x about 0.43, right side edge y about -0.03, underside z about 0.975. That left a gap of about 5 cm under the door, open from the right side.
Key: Closed fingers hooked about 7 cm under the door's side edge swung it most of the way up around its hinge. The hand then moved to the front and pushed the door's face towards the oven; the episode ended 3 steps into a second, short forward push.
1. Back the base off to make room for the arm.
   before: Base at its start (0, 0), facing the oven, with the door's front edge 0.20 m ahead. -.15: metres straight back.
   code:
       print(robot.drive(-.15,0,0))
   after: Base at (-0.156, 0), heading 0. (step 18)
2. Put the closed fingers beside the door's right edge, at gap height, pointing sideways under it.
   before: Gripper already closed, hand right of the door. x .28: 8 cm behind the front edge; y -.13: 10 cm outside the right edge; z .95: between counter (0.92) and door underside (0.975). yaw 90: fingers point left along the door's width.
   code:
       print(robot.goto((.28,-.13,.95),pitch=15,yaw=90,roll=0))
   after: Hand at (0.278, -0.129, 0.955), door still flat. (step 167)
3. Slide the fingers deep under the door.
   before: Hand beside the right edge in the gap. y .045: about 7 cm inside the right edge (y -0.03); x and z almost unchanged.
   code:
       m=robot.goto((.275,0.045,.945)); print(m)
   after: Fingers under the door at (0.272, 0.040, 0.946). (step 186)
   why: A first try only about 3 cm under the edge (y -0.004, x 0.253), swung at default speed, left the door flat.
4. Swing the hand up in an arc around the door's hinge.
   before: Fingers hooked under the door. (.43,0,.97): a point on the hinge line, x and z measured; axis y: along the hinge; a: degrees per piece; speed .12: slow.
   code:
       for a in (20,25):
           m=robot.arc((.43,0,.97),a,axis='y',speed=.12); print(m)
       for a in (20,20,12):
           m=robot.arc((.43,0,.97),a,axis='y',speed=.12); print(m)
   after: Door raised to about 20° short of closed (judged from pictures). The fourth piece was blocked at hand roll 75; the door stayed up. (step 272)
5. Take the hand out sideways and bring it round to the front of the door.
   before: Hand blocked at (0.302, 0.034, 1.107), beside the raised door. by: 2 cm back, 13 cm out to the right, 2 cm down. (.16,-.05,1.065): in front of the raised door, just below its handle.
   code:
       print(robot.goto(by=(-.02,-.13,-.02)))
       print(robot.goto((.16,-.05,1.065),pitch=5,yaw=45,roll=0))
   after: Hand in front of the door at (0.160, -0.043, 1.063), yaw 45. (step 325)
   why: The arc could not finish: the arm pressed on something at full force and stopped.
6. Push the door's face towards the oven at an angle, then push a little further.
   before: Hand in front of the door, fingers closed and nearly level. (.27,0,1.065): in front of the face; (.43,.07,1.065): at the hinge's x, below the handle; .455: 2.5 cm further in. yaw 28: slanted from the right.
   code:
       m=robot.goto((.27,0.0,1.065),pitch=2,yaw=28,roll=0); print(m)
           print(robot.goto((.43,.07,1.065)))
       print(robot.goto((.455,.075,1.065)))
   after: Door almost flush after the push to x 0.423 (step 369); success during the last push. (step 372)
   why: Squaring up first at (.18, .13) with yaw 0 failed: too close to the base, the elbow was fully bent.
