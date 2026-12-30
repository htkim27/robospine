### PickPlaceCounterToStove (217 steps)
Scene: A thin stick (11 × 1 × 2 cm) lay on a flat white plate on the counter, left of a pan on the stove. From the start pose, stick and plate could not be measured; the pan gave depth on only 24% of its outline.
Key: The stick was gripped across its narrow side, lowered to about rim height over the pan's centre and released. Success did not come at the release or after the 17 cm straight lift, but 11 steps into the arm's move home, with the hand already empty.
1. Drive the base sideways to between plate and pan.
   before: Base at the start pose, heading 0, hand empty. 0.45: metres to the left, to a y between the pan (about 0.28) and the plate (about 0.66).
   code:
       print(robot.drive(0,0.45,0))
   after: Base at (0.000, 0.459). Stick measured by 3 cameras: centre (0.349, 0.662, 0.942), grip_yaw 86°. Both plate and pan were then reached without driving again. (step 33)
   why: From the start pose, measuring the stick and plate failed: no depth readings.
2. Move the hand above the stick, pointing down, half open.
   before: Hand empty. x, y: the stick's measured centre; z 1.04: 10 cm above it; yaw 86: its measured grip_yaw, so the fingers close across the narrow side.
   code:
       print(robot.goto((0.349,0.662,1.04),pitch=90,yaw=86,roll=0,grip=0.5))
   after: Hand at (0.349, 0.658, 1.045), yaw 83. (step 69)
3. Descend slowly and close with a light grip.
   before: Hand open, 10 cm above the stick. z 0.936: just below the stick's centre (0.942), 3 mm above the surface it lies on (0.933).
   code:
       print(robot.goto((0.349,0.66,0.936),pitch=90,yaw=86,speed=0.12))
       g=robot.gripper('light');print(g)
   after: Hand at z 0.939; gripper reports holding, about 2.5 cm wide. (step 100)
4. Lift straight up, then carry the stick over the pan.
   before: Stick held at the plate. 0.17: lift in metres. x 0.362, y 0.275: pan centre, between the points to_world gave for its centre pixel in the right and wrist pictures (plane z 1.0); z 1.11: about 10 cm above the rim (1.01-1.02).
   code:
           print(robot.goto(by=(0,0,0.17)))
           print(robot.goto((0.362,0.275,1.11),pitch=90,yaw=86))
   after: Hand at (0.361, 0.281, 1.110), still holding. (step 155)
   why: The pan's measured centre came from a small part of it and shifted between views, from (0.429, 0.278) to (0.254, 0.398).
5. Lower slowly into the pan and open the gripper partway.
   before: Stick held above the pan centre. x, y: same pan centre; z 0.995: about 2 cm below the measured rim top; 0.6: gripper opening, a gap of about 4.5 cm.
   code:
       print(robot.goto((0.362,0.275,0.995),pitch=90,yaw=86,speed=0.12))
       print(robot.gripper(0.6))
   after: Hand at (0.363, 0.276, 1.001), gripper open; episode still running. (step 187)
6. Lift straight up out of the pan, then send the arm home.
   before: Hand open in the pan, stick released. 0.17: lift in metres.
   code:
       print(robot.goto(by=(0,0,0.17)))
       print(robot.home())
   after: Lift ended at z 1.161 at step 206 with the episode still running; success came during the move home. (step 217)
