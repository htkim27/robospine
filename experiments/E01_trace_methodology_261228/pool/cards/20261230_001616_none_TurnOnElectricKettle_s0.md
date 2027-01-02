### TurnOnElectricKettle (79 steps)
Scene: An electric kettle stands upright on the counter (surface z 0.929). Its lever is a small blue tab low on the kettle's right side (-y), under the handle, about 4 cm above the counter, with free space to the right.
Key: The closed gripper, pitched 40° and pointing at the kettle from the lever side, pushed the lever down from above. The episode ended 4 steps into a further downward push with a target 2 cm lower than the previous one, which had stopped 1 cm short.
1. Close the gripper and move out to the lever side of the kettle, already in the pressing orientation.
   before: Gripper empty, base not moved. Lever measured on two views at (0.342, -0.051, 0.970), its outer tip at (0.341, -0.070, 0.970). x: the lever's; y: about 15 cm outside the lever tip; z: 15 cm above the lever. Yaw 90 points from the right (-y) towards the kettle; pitch 40 tilts the fingers down.
   code:
       robot.goto((0.342,-0.22,1.12),pitch=40,yaw=90,roll=0,grip='close')
   after: Hand at (0.341, -0.220, 1.123), pitch 40, yaw 88, clear of the kettle. (step 36)
2. Move in under the handle to just above the lever.
   before: Closed hand 15 cm outside the lever tip. x: the lever's; y: about the lever's outer tip; z: 3 cm above the lever. Orientation is kept.
   code:
       m=robot.goto((0.342,-0.075,1.0))
   after: Hand at (0.340, -0.083, 1.004), 9 mm off target, above the lever. (step 57)
3. Press down slowly on the lever.
   before: Closed fingers just above the lever. x, y: the lever's outer tip; z: 2 cm below the measured lever height.
   code:
       robot.goto((0.342,-0.07,0.95),speed=0.1)
   after: Hand stopped at (0.338, -0.070, 0.960), 1 cm above the target; episode still running. (step 75)
4. Push further down with a lower target.
   before: Hand still at the lever at z 0.960. x, y: within 5 mm of the last target, slightly closer to the kettle; z: 4 cm below the measured lever height, about counter level.
   code:
       robot.goto((0.345,-0.067,0.93),speed=0.1)
   after: Success during this downward move; the next, still lower goto was never reached. (step 79)
   why: The press with target z 0.95 stopped at 0.960 and did not end the episode.
