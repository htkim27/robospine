### TurnOnElectricKettle (62 steps)
Scene: A green electric kettle stands on a surface at z 0.935. Its lever, with a green ball tip at about (0.425, -0.086, 0.983), sits roughly 3.5 cm below the underside of the handle, so the handle blocks the way from straight above.
Key: The closed fingertips came in under the handle at an angle (pitch 30, yaw 45) and pressed slowly straight down on the lever tip. The episode ended during this downward press, before the lift.
1. Move the hand to a point diagonally in front of the lever, closing the gripper on the way.
   before: Hand at its start pose, nothing held. lx, ly, lz: the lever's ball tip, triangulated from two camera views. Target: 4 cm back in x, 4 cm back in y (the side the hand comes from at yaw 45) and 3 cm above the tip.
   code:
       lx, ly, lz = 0.425, -0.086, 0.983
       m1 = robot.goto((lx - 0.04, ly - 0.04, lz + 0.03), pitch=30, yaw=45, grip='close')
   after: Hand at (0.378, -0.122, 1.007), pitch 29, yaw 43, clear of the handle. (step 33)
   why: The handle is above the lever, so a vertical approach risked hitting it. In dry runs, pitch 30 with yaw 0 could not reach the approach or pressed pose; pitch 30 with yaw 45 reached all.
2. Slide the closed fingertips in under the handle to just above the lever tip.
   before: Gripper closed, hand diagonally in front of the lever. Target: 6 mm short of the tip in x and y, 1.5 cm above it; same pitch and yaw.
   code:
       m2 = robot.goto((lx - 0.006, ly - 0.006, lz + 0.015), pitch=30, yaw=45, speed=0.1)
   after: Hand at (0.417, -0.094, 0.997), about 1.4 cm above the measured tip. (step 49)
3. Press slowly straight down on the lever.
   before: Closed fingertips just above the lever tip. Target: same x, y and angles, 2.5 cm below the measured tip, so 4 cm of commanded downward travel.
   code:
       m3 = robot.goto((lx - 0.006, ly - 0.006, lz - 0.025), pitch=30, yaw=45, speed=0.05)
   after: Success was reported during this move; the depth reached was not recorded. (step 62)
