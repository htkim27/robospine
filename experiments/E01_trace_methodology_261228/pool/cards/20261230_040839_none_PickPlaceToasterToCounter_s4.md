### PickPlaceToasterToCounter (278 steps)
Scene: A slice of toast stuck up out of a slotted toaster on the counter, with an upper cabinet above that left little room for the hand. A round plate (22 cm, top z 0.943) lay on the same counter, nearer the robot, and no base drive was commanded.
Key: A nearly level hand (pitch 20) at the height of the protruding toast reached it from the front, where pitch 90 moves were blocked; the toast was then lifted out and released low over the plate at pitch 75. Success did not come at the release or during the 10 cm rise, but 11 steps into the homing move, as the empty hand moved away.
1. Back the hand off, lower it and tilt it in front of the toaster.
   before: Hand blocked at (0.395, 0.022, 1.226), pitch 74, gripper empty. x: about 20 cm short of the toast; y 0.02: the toast's y from two-view triangulation; z: about 6 cm below the triangulated toast points (1.205-1.218).
   code:
       m1 = robot.goto((0.35, 0.02, 1.15), pitch=45, yaw=0, grip=0.8)
   after: Hand at (0.350, 0.019, 1.145), pitch 46, gripper open. (step 81)
   why: Moves towards the toast at pitch 90 were blocked at z 1.32 and 1.22; tilting to 45 at x 0.40 was blocked too, and pitch 30 at x 0.30 was out of reach.
2. Raise and flatten the hand, then push forward so the open fingers surround the toast.
   before: Hand at (0.477, 0.021, 1.159), pitch 30, just in front of the toaster after a forward move that stopped short. x 0.47: about the current x; x 0.56, y 0.02, z 1.20: the triangulated toast (x 0.537-0.568, z 1.205-1.218).
   code:
       m1 = robot.goto((0.47, 0.02, 1.20), pitch=20, yaw=0, grip=0.8)
           m2 = robot.goto((0.56, 0.02, 1.20), pitch=20, yaw=0)
   after: Hand at (0.555, 0.018, 1.197), pitch 20, at the toast. (step 128)
   why: The forward move at z 1.17, pitch 30 stopped 54 mm short and the base was pushed.
3. Close on the toast and lift it straight up in two moves.
   before: Open fingers around the toast. by: 6 cm, then 4 cm straight up from the current pose.
   code:
           g = robot.gripper('close')
               m3 = robot.goto(by=(0, 0, 0.06))
       m_up = robot.goto(by=(0, 0, 0.04))
   after: Grip holding something about 2.5 cm wide; hand at (0.558, 0.013, 1.280), the second lift ending 14 mm short. (step 159)
4. Carry the toast back to above the plate.
   before: Toast held above the toaster. px, py: measured plate centre (0.325, 0.081); z 1.22: about 28 cm above the plate top.
   code:
       px, py, pz = plate.center
       m_over = robot.goto((px, py, 1.22), pitch=45, yaw=0)
   after: Hand at (0.333, 0.077, 1.226), pitch 43, over the plate. (step 184)
5. Lower the toast to the plate with a steeper hand and open.
   before: Hand over the plate centre px, py. z 1.03: about 9 cm above the plate top; p: 75, the first pitch whose dry run was reachable.
   code:
               m_down = robot.goto((px, py, 1.03), pitch=p, yaw=0)
       g_open = robot.gripper('open')
   after: Hand at (0.324, 0.086, 1.041), pitch 73; gripper fully open. (step 242)
   why: Pitch 45 at z 1.02 over the plate was out of the arm's reach.
6. Raise the empty hand and send the arm home.
   before: Gripper open just above the plate. by: 12 cm straight up.
   code:
       m_lift = robot.goto(by=(0, 0, 0.12))
       h = robot.home()
   after: Hand rose to (0.314, 0.086, 1.141) by step 267; success was reported during the homing move. (step 278)
   why: The episode was still running after the release and after the rise.
