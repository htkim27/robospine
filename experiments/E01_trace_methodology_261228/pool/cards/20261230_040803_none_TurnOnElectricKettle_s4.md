### TurnOnElectricKettle (80 steps)
Scene: Electric kettle on a counter (z 0.919) in front of the base, which stayed put. Its lever is a small tab low on the kettle's -y end (robot's right): x 0.418, y 0.039 to 0.085, z about 0.95, with the handle's bottom only about 6 cm above it (z about 1.012).
Key: The closed gripper, pitched 45° and pointing along the tab (+y), went in under the handle over the tab's outer end, then moved down. The episode ended during this slow downward move, aimed about 1.5 cm below the tab's measured height.
1. Close the gripper and bring it to a point outside and above the tab, already tilted for the press.
   before: Arm at home, gripper open, base at (0, 0) heading 0, lever up. x: the tab's measured x; y: 10 cm outside its outer end; z: 11 cm above it. yaw 90: pointing from the outer end along the tab towards the kettle.
   code:
       print(robot.goto((0.418,-0.06,1.06),pitch=45,yaw=90,roll=0,grip='close'))
   after: Hand at (0.417, -0.065, 1.062), pitch 44, yaw 89. (step 36)
2. Move in and down to just above the tab's outer end.
   before: Closed hand outside and above the tab. x: the tab's; y: 4 mm short of its outer end; z: about 3 cm above the tab and 3 cm below the handle's bottom.
   code:
       m=robot.goto((0.418,0.035,0.978),speed=0.12);print(m)
   after: Hand at (0.417, 0.033, 0.980), pitch 45, yaw 90. (step 63)
3. Slide in over the tab.
   before: Closed fingertips just short of the tab's outer end and above it. y: 7 mm inside the outer end; z: about 2 cm above the tab.
   code:
       print(robot.goto((0.418,0.046,0.972),speed=0.1))
   after: Hand at (0.418, 0.045, 0.973), above the tab. (step 71)
4. Press down slowly.
   before: Closed fingertips above the tab's outer part. y: 9 mm inside the outer end; z: about 1.5 cm below the tab's measured height, so the move pushes through it.
   code:
       print(robot.goto((0.418,0.048,0.935),speed=0.1))
   after: The episode ended in success during this move. (step 80)
