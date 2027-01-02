### TurnOnMicrowave (93 steps)
Scene: The microwave keypad was ahead and to the right of the base (about x 0.33, y -0.31, z 1.23), facing the robot and visible in both the left and right cameras. The start button was the upper-right oval button, and the arm reached it without a base drive.
Key: The closed gripper pressed straight into the start button until it was stopped by contact, then pulled straight back. The episode did not end during the press but 15 steps into the retract, so backing the hand away from the panel was part of what completed the task.
1. Locate the buttons from two camera views and bring the closed gripper in front of the keypad.
   before: Arm at home, gripper half open, base at (0, 0) heading 0. The pixel pairs are the same button in the right and left pictures: br is the lower-right oval, ur the one above it (start). view_pos: 16 cm in front of br, 2 cm to the left and 2 cm up.
   code:
       br = robot.to_world('right', (318, 262), pair=('left', (448, 237.5)))
       ur = robot.to_world('right', (318, 254), pair=('left', (450, 230)))
       tx, ty, tz = br.xyz
       view_pos = (tx - 0.16, ty + 0.02, tz + 0.02)
           print(robot.goto(view_pos, pitch=0, yaw=0, roll=0, grip='close'))
   after: ur measured at (0.328, -0.311, 1.230). Hand at (0.173, -0.285, 1.224), level and pointing at the panel, gripper commanded closed. (step 35)
2. Line the hand up about 5 cm in front of the start button.
   before: Closed hand about 16 cm in front of the panel. y, z: the measured start button; x: button x (0.328) minus about 5 cm.
   code:
       m1 = robot.goto((0.275, -0.311, 1.230), pitch=0, yaw=0, roll=0)
   after: Hand at (0.273, -0.305, 1.225), level. (step 49)
3. Press slowly straight into the button.
   before: Hand about 5 cm in front of the button. y, z unchanged; x: button x plus 1.7 cm, a target behind the surface.
   code:
       m2 = robot.goto((0.345, -0.311, 1.230), pitch=0, yaw=0, roll=0, speed=0.08)
   after: Hand stopped at (0.317, -0.311, 1.229), 28 mm short of the target, and the base was pushed during the move: signs of contact. Episode still running. (step 78)
4. Pull the hand straight back from the panel.
   before: Hand pressed against the button. y, z unchanged; x: about 18 cm in front of the button.
   code:
       m3 = robot.goto((0.150, -0.311, 1.230), pitch=0, yaw=0, roll=0)
   after: Success was reported during this move, before it returned a final hand position. (step 93)
   why: The press alone had not ended the episode; success came only while the hand was backing away.
