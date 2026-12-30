### TurnOnElectricKettle (75 steps)
Scene: Electric kettle on a counter (surface z 0.933), with its lever on the -y side, about 8 cm from the kettle centre and 5 cm above the counter. The handle's lower tip is 3-4 cm above the lever and about 2.5 cm further out in -y.
Key: The closed gripper, held horizontal and pointing +y, went in at 1.2 cm above the measured lever point, then moved straight down. The episode ended 5 steps into that slow descent, before the move reported reaching its target 3 cm below the lever point.
1. Close the gripper and bring it level with the lever, out in front of it.
   before: Hand at its start pose, kettle untouched. lx, ly, lz: lever point triangulated from the right and wrist views (rays 0.5 mm apart). y -0.22: about 10 cm outside the lever on the handle side; z: 1.2 cm above the lever; pitch 0, yaw 90: horizontal, pointing +y at the kettle.
   code:
       lx, ly, lz = 0.420, -0.117, 0.984
       m1 = robot.goto((lx, -0.22, lz + 0.012), pitch=0, yaw=90, grip='close')
   after: Hand at (0.415, -0.215, 0.992), pitch -1, yaw 88. (step 46)
   why: In dry runs of the press, pitch 0 and 20 at yaw 90 were reachable; pitch 20 and 30 at yaw 0 were not.
2. Slide horizontally in over the lever.
   before: Closed hand about 10 cm outside the lever, already at the right height and angle. ly - 0.008: 8 mm short of the lever point, on the approach side; lz + 0.012: 1.2 cm above it.
   code:
       m2 = robot.goto((lx, ly - 0.008, lz + 0.012), pitch=0, yaw=90, speed=0.1)
   after: Hand at (0.419, -0.127, 0.997), pitch 0, yaw 90, about 1.3 cm above the lever point. (step 70)
3. Press straight down slowly.
   before: Closed hand just above the lever. Same x, y and angle; lz - 0.030: target 3 cm below the lever point.
   code:
       m3 = robot.goto((lx, ly - 0.008, lz - 0.030), pitch=0, yaw=90, speed=0.1)
   after: Success reported during the descent; the final hand height was not recorded. (step 75)
