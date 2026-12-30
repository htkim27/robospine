### TurnOnMicrowave (93 steps)
Scene: The microwave keypad faced the robot within arm's reach, so the base was never commanded to move. Start was the bottom-left key, left of 0 and Stop, at about (0.283, -0.293, 1.174), some 0.29 m to the robot's right.
Key: The closed gripper pressed Start straight on, with a target about 2 cm behind the key face, and was then pulled straight back. The episode did not end during the press; it ended 16 steps later, during the retreat, so backing off the button was needed.
1. Close the gripper and bring it level in front of the Start key.
   before: Arm at home, gripper open, base at (0, 0) heading 0, facing the keypad. x 0.18: about 10 cm in front of the key face (measured x 0.283); y, z: the measured Start key; pitch, yaw, roll 0: pointing straight at the panel.
   code:
       print(robot.goto((0.18, -0.293, 1.174), pitch=0, yaw=0, roll=0, grip='close'))
   after: Hand at (0.184, -0.285, 1.170), within 10 mm of the target, gripper commanded closed. (step 36)
2. Move to just in front of the key, lined up with it.
   before: Closed hand about 10 cm in front of the key. x 0.24: about 4 cm before the key face; y_target: measured key y (-0.293) shifted 5 mm to the robot's right after a camera check; z_target: measured key height.
   code:
       y_target = -0.298
       z_target = 1.174
       print(robot.goto((0.24, y_target, z_target), pitch=0, yaw=0, roll=0))
   after: Hand at (0.238, -0.294, 1.171), within 5 mm of the target. (step 46)
3. Push slowly straight into the key.
   before: Closed hand about 4 cm in front of the key, base still. x 0.305: about 2 cm behind the measured key face; y and z unchanged.
   code:
       print(robot.goto((0.305, y_target, z_target), pitch=0, yaw=0, roll=0, speed=0.08))
   after: Hand stopped at (0.278, -0.299, 1.174), 27 mm short of the target, and the base was pushed: signs of contact. The episode had not ended. (step 77)
4. Pull the hand straight back from the key.
   before: Closed hand pressed against the key at x 0.278. x 0.12: about 16 cm in front of the key face; y and z unchanged.
   code:
       print(robot.goto((0.12, y_target, z_target), pitch=0, yaw=0, roll=0))
   after: SUCCESS during this move, before it finished. (step 93)
   why: The press alone had not ended the episode.
