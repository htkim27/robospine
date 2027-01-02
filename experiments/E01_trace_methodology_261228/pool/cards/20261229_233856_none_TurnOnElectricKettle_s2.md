### TurnOnElectricKettle (92 steps)
Scene: Electric kettle on a counter in front of the robot, within arm's reach without driving. Its small lever sticks out on the robot's right (-y), about 2 cm above the counter surface.
Key: The closed gripper moved slowly down at the lever point, aimed 2 cm below its measured height. The episode ended during this downward move, 14 steps in.
1. Close the gripper and move it to a staging point above and to the right of the lever.
   before: Base at its start position, hand not yet moved. p: the middle of the lever in x, y, z, triangulated from the same point in the right and left pictures (rays 2.7 mm apart). Offsets: 2 cm back in x, 5 cm to the right (-y), 5 cm up.
   code:
       p = (0.294, -0.148, 0.947)
       m1 = robot.goto((p[0] - 0.02, p[1] - 0.05, p[2] + 0.05), pitch=45, yaw=60, grip='close')
   after: Hand at (0.275, -0.198, 1.008), pitch 45, yaw 60, about 12 mm off target. (step 49)
   why: In dry runs above and below the lever, pitch 60 yaw 0 was unreachable, and pitch 70 yaw 0 and pitch 45 yaw 30 were near a joint limit; pitch 45 yaw 60 was reachable without that warning.
2. Move the closed gripper to just above the lever.
   before: Hand at the staging point, same orientation. p: the measured lever middle; +0.025: 2.5 cm above it.
   code:
           m2 = robot.goto((p[0], p[1], p[2] + 0.025), pitch=45, yaw=60)
   after: Hand at (0.291, -0.163, 0.974), about 15 mm off target, mostly to the right (-y); this was close enough. (step 78)
3. Press slowly down through the lever.
   before: Closed gripper about 2.7 cm above the measured lever height. p: the measured lever middle; -0.02: aim 2 cm below it, roughly counter height; speed 0.08: slow.
   code:
               m3 = robot.goto((p[0], p[1], p[2] - 0.02), pitch=45, yaw=60, speed=0.08)
   after: Success was reported during the downward move; the hand's final position was not recorded. (step 92)
