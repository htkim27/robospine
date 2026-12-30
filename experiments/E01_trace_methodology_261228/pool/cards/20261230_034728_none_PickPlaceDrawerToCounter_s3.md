### PickPlaceDrawerToCounter (622 steps)
Scene: The rolling pin lay diagonally on the floor of an open drawer (pin z 0.686), partly under the counter edge (edge x about 0.336, pin centre x 0.39). The counter top above was at z about 0.92, with a red bottle at (0.556, -0.232).
Key: Pulling the drawer out from inside with closed fingers brought the pin's middle clear of the counter edge, so a nearly vertical grasp worked. The episode did not end at release, after the 10 cm lift or during the wait, but while the arm was moving home, away from the pin on the counter.
1. Back the base away from the drawer.
   before: Base at its start pose, heading 0, hand empty. -0.3: metres straight back.
   code:
       print(robot.drive(-0.3,0,0))
   after: Base at (-0.308, 0.000); the tilted poses over the drawer that were tested became reachable. (step 25)
   why: From the start pose most tilted grasp poses, and a move to (0.20, 0, 1.02), were not reachable: too close.
2. Lower closed fingers into the drawer just behind its front panel.
   before: Failed grasps had pushed the drawer in about 10 cm. Hand empty above it. x .262: about 5 cm beyond the front panel's inner edge (x about 0.215); y -.13: near the handle's y (-0.113); z .90: above the drawer; z .722: below the panel top (taken as about 0.77).
   code:
       print(robot.goto((.262,-.13,.90),pitch=88,yaw=0,roll=0,grip='close'))
       m=robot.goto((.262,-.13,.722),speed=.15);print(m)
   after: Descent blocked at (0.285, -0.129, 0.789), short of the target but deep enough for the pull. (step 273)
   why: Reaching in under the counter edge failed: pitch 52 was blocked at z 0.80, pitch 68 at z 0.88, and the drawer got pushed in.
3. Drag the drawer out slowly in two pulls, then lift the hand clear.
   before: Closed fingers behind the front panel at x 0.285, z 0.789. x .12, then .05: pull towards the robot, about 23 cm in all; y unchanged; z .785: the height where the descent stopped. Last two lines: off the panel, then up above the drawer.
   code:
       m=robot.goto(xyz=(.12,-.13,.785),speed=.12);print(m)
       print(robot.goto((.05,-.13,.785),speed=.12))
       print(robot.goto(by=(.035,0,.05)))
       print(robot.goto((.10,-.08,1.12),pitch=75,yaw=0,roll=0,grip=.65))
   after: Hand at (0.099, -0.081, 1.112), open. Pin measured at centre (0.275, -0.103, 0.686), its middle now in front of the counter edge. (step 371)
   why: With the drawer further out, the hand could come down without meeting the counter edge.
4. Descend steeply onto the pin's middle, fingers across its long axis, and close.
   before: Open hand above the drawer. c: pin middle from the wrist picture, on plane z 0.686 (0.251, -0.082); G: c shifted 6 mm in x and y, z .683, about pin mid-height. P 82, Y 0: pitch and yaw; R: roll (43) that sets the closing direction across the pin. D(P,Y): pointing direction, so the hand starts 17 cm, then 10 cm, back from G.
   code:
       G=np.array([c[0]-.006,c[1]+.006,.683]); print(G)
       print(robot.goto(G-D(P,Y)*.17,pitch=P,yaw=Y,roll=R,grip=.7))
       print(robot.goto(G-D(P,Y)*.10,speed=.15))
       m=robot.goto(G,speed=.15);print(m)
           gr=robot.gripper('close');print(gr)
   after: Hand reached (0.243, -0.076, 0.686) unblocked; gripper holding, about 4.8 cm wide. (step 442)
5. Lift the pin out of the drawer and carry it over a clear part of the counter, then lower it.
   before: Pin held at (0.243, -0.076, 0.686). First two points: up and slightly back towards the robot, to above the counter. x .45: about 11 cm past the counter edge; y .03: about 26 cm from the bottle; z 1.05, .965, .942: down to just above the counter top (about 0.92).
   code:
               print(robot.goto((.21,-.07,.87),speed=.15))
               print(robot.goto((.19,-.06,1.08)))
       print(robot.goto((.42,.03,1.05)))
       print(robot.goto((.45,.03,.965),speed=.15))
       m=robot.goto((.45,.03,.942),speed=.08);print(m)
   after: Hand at (0.451, 0.030, 0.947), still holding the pin. (step 552)
   why: Dry runs from this base showed x 0.46 to 0.50 out of reach at z 1.06, but x 0.42 reachable.
6. Press down slightly, open, lift, and move the arm home.
   before: Pin held at the counter, hand z 0.947. -.008: 8 mm further down; .8: gripper opening; .1: 10 cm straight up.
   code:
       m=robot.goto(by=(0,0,-.008),speed=.05);print(m)
       print(robot.gripper(.8))
       print(robot.goto(by=(0,0,.1)))
       print(robot.wait(5))
       print(robot.home())
   after: The hand stayed at z 0.947 on the press, opened to a 6.1 cm gap and rose to z 1.036. SUCCESS came during the home move. (step 622)
   why: The lift to z 1.036 and the 5-step wait did not end the episode; the move home did.
