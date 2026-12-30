### TurnOnMicrowave (88 steps)
Scene: The microwave's keypad faced the robot within arm's reach of the starting base pose (0, 0, heading 0), so the base was never driven. The start button was at the bottom left of the keypad, at (0.325, -0.302, 1.167), with stop about 8 cm to its right (y -0.382).
Key: The closed gripper pressed straight into the start button until it was blocked, then backed straight out. The press alone did not end the episode; success came during the retreat, 15 steps after the press move ended.
1. Close the gripper and line it up level in front of the start button.
   before: Hand at home (0.242, -0.005, 1.288), gripper half open, base at (0, 0) heading 0. sx, sy, sz: the start button, triangulated from the right and left camera views; -0.12: 12 cm in front of it; pitch, yaw, roll 0: pointing straight at the panel.
   code:
       sx, sy, sz = 0.325, -0.302, 1.167
       m = robot.goto((sx - 0.12, sy, sz), pitch=0, yaw=0, roll=0, grip='close')
   after: Hand at (0.208, -0.294, 1.162), level, about 12 cm in front of the button; noted as near a joint limit. (step 35)
2. Move straight in to just before the button.
   before: Closed hand about 12 cm in front of the button. 0.28: 4.5 cm short of the button's x; sy, sz: the button's y and z.
   code:
       robot.goto((0.28, sy, sz), pitch=0, yaw=0, roll=0)
   after: Hand at (0.278, -0.297, 1.164), about 5 cm from the button. (step 46)
3. Press slowly, straight in, aiming past the button surface.
   before: Closed hand about 5 cm in front of the button. 0.345: 2 cm beyond the button's x; speed=0.08: slow press.
   code:
       robot.goto((0.345, sy, sz), pitch=0, yaw=0, roll=0, speed=0.08)
   after: Hand stopped at (0.318, -0.301, 1.166), 27 mm short of the target, and the base was pushed during the move, which indicates contact. The episode was still running. (step 73)
4. Pull the hand straight back from the button.
   before: Closed hand against the panel at the button. 0.12: about 20 cm in front of the button's x, same y and z.
   code:
       robot.goto((0.12, sy, sz), pitch=0, yaw=0, roll=0)
   after: Success was reported during this move, before it finished; the hand's final position was not recorded. (step 88)
   why: The press move had ended without success; it came only while the hand was backing away.
