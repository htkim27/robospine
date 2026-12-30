### PickPlaceSinkToCounter (284 steps)
Scene: A milk carton (6.3×4.4×15 cm) stood upright in the sink, its top at z 0.822 and its base at z 0.672. The plate was on the counter at about z 0.935, to the robot's left, and only the left camera gave a position for it.
Key: Turning the hand 45° from the measured grip_yaw let the fingers get 1.7 cm below the carton's top and hold it. The carton was then released just above the plate, at a point taken from the plate's outline; success came as the arm began to go home, with the hand already open and raised about 16 cm.
1. Raise the open hand above the carton and turn it 45°.
   before: Hand closed and empty above the carton after a failed grasp; base at its start position. cx, cy: measured carton centre, with a 1.5 cm shift in x and y; 0.95: about 13 cm above the carton top; yaw -3: measured grip_yaw (-48) + 45.
   code:
       m1 = robot.goto((cx + 0.015, cy - 0.015, 0.95), pitch=90, yaw=-3, grip='open')
   after: Hand open at (0.547, 0.232, 0.949), yaw -6, with the carton in the wrist picture. (step 94)
   why: At the measured grip_yaw of -48 the hand was blocked at z 0.883, 6 cm above the carton top, and closed empty.
2. Centre over the carton from the wrist picture, descend and close.
   before: Open hand above the carton. (230, 355): carton pixel in the wrist picture; z=0.82: carton top; 0.94: 12 cm above the top; 0.76: 6 cm below the top.
   code:
       spot = robot.to_world('wrist', (230, 355), z=0.82)
       tx, ty, _ = spot.xyz
       m1 = robot.goto((tx, ty, 0.94), pitch=90, yaw=-3)
       m2 = robot.goto((tx, ty, 0.76), pitch=90, yaw=-3)
       g = robot.gripper('close')
   after: The descent was blocked at z 0.806, 1.7 cm below the carton top and 13.4 cm above its base, but the grip held at about 6.2 cm wide. (step 131)
3. Lift the carton straight up, then draw it in towards the robot.
   before: Carton held near its top in the sink. tx, ty: grasp point; 1.08: about 27 cm above the grasp height; (0.40, 0.20, 1.15): 13 cm closer in x and 7 cm higher.
   code:
       m3 = robot.goto((tx, ty, 1.08), pitch=90, yaw=-3)
       m_in = robot.goto((0.40, 0.20, 1.15), pitch=90, yaw=-3)
   after: Hand at (0.403, 0.201, 1.143). (step 176)
4. Drive the base left to the plate.
   before: Carton held high and close in. 0.45: metres to the left, towards the plate.
   code:
       d = robot.drive(0, 0.45, 0)
   after: Base at (0.000, 0.457), heading 0; plate outlined in the left picture. (step 209)
5. Locate the plate from its outline and lower the carton onto it.
   before: Carton held high, base beside the plate. u, v: centre of the plate outline in the left picture; z=0.935: plate height; 1.16: 22.5 cm above the plate; 1.075: plate height + 14 cm, just over the 13.4 cm from grasp point to carton base.
   code:
       u, v = pm[0].centroid
       spot = robot.to_world('left', (u, v), z=0.935)
       px, py, pz = spot.xyz
       m1 = robot.goto((px, py, 1.16), pitch=90, yaw=-3)
       m2 = robot.goto((px, py, 1.075), pitch=90, yaw=-3, speed=0.10)
   after: Hand at (0.282, 0.698, 1.078), over the plate centre, not blocked. (step 246)
   why: measure('plate') had depth on only 44% of the outline and gave a centre about 10 cm away from this one.
6. Open the hand, rise straight up and send the arm home.
   before: Carton just above or on the plate, still in the hand. px, py: plate centre; 1.24: 16.5 cm above the release height.
   code:
       g = robot.gripper('open')
       m3 = robot.goto((px, py, 1.24), pitch=90, yaw=-3)
       h = robot.home()
   after: Hand open and at z 1.235 by step 278; success was reported 6 steps into the move home. (step 284)
