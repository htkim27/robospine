### PickPlaceToasterToCounter (289 steps)
Scene: A toaster stood on the counter (top z 1.127) with a slice of toast sticking out of it, and a blue plate (top z 0.947) lay about 23 cm nearer the robot. Both were within reach without driving, but moves with the hand pointing steeply down were blocked or stopped short above the toaster.
Key: A flat hand (pitch 20) gripped the toast and lifted it fully to z 1.241 before moving sideways; at pitch 55 the lift had stopped at z 1.183 and the toast slipped out on the way. Success came neither at release nor after the 17 cm rise, but during the homing move that followed, with the hand empty and moving away.
1. Bring the open hand, nearly level, in front of the toast.
   before: Hand near (0.306, -0.149, 1.194), empty; base never driven. Toast point measured from two views: (0.531, -0.164, 1.165). x 0.40: 13 cm short of it; y: within 1 cm of it; z 1.18: 1.5 cm above it, 5 cm above the toaster top.
   code:
       m1 = robot.goto((0.40, -0.155, 1.18), pitch=20, yaw=0, grip='open')
   after: Hand at (0.398, -0.152, 1.164), pitch 19; reported 17 mm short, which did no harm. (step 162)
   why: At pitch 90, moves to above the toast were blocked twice (z 1.28 and 1.21). At pitch 55 the toast was gripped, but the lift stopped 53 mm short.
2. Move forward over the toast and close the gripper.
   before: Open hand 11 cm short of the grasp point. x 0.51: 2 cm short of the measured toast point; y and z as before.
   code:
       m2 = robot.goto((0.51, -0.155, 1.18), pitch=20, yaw=0)
       g = robot.gripper('close')
   after: Hand at (0.505, -0.153, 1.179), holding something about 1.9 cm wide. (step 187)
3. Lift the toast straight up.
   before: Toast gripped at z 1.179. Same x, y; z 1.25: 7 cm above the grasp, 12 cm above the toaster top.
   code:
       m3 = robot.goto((0.51, -0.155, 1.25), pitch=20, yaw=0)
   after: Hand at (0.509, -0.159, 1.241), within tolerance. (step 199)
   why: In the pitch 55 attempt the hand rose only to z 1.183, and the toast slipped out during the sideways move.
4. Carry the toast over the plate.
   before: Toast held above the toaster. x, y: the measured plate centre (0.298, -0.150); z 1.20: 25 cm above the plate.
   code:
       m4 = robot.goto((0.30, -0.15, 1.20), pitch=20, yaw=0)
   after: Hand at (0.307, -0.148, 1.202), no slip reported; arm near a joint limit. (step 222)
5. Tilt the hand steeply down while lowering to the plate, then open.
   before: Toast held 25 cm above the plate centre. p = 75, z = 1.00 (5 cm above the plate top): the first pair a dry run found reachable.
   code:
       m5 = robot.goto((0.30, -0.15, z), pitch=p, yaw=0)
       g2 = robot.gripper('open')
   after: Hand at (0.300, -0.152, 1.008), pitch 72, gripper open; episode not yet over. (step 260)
   why: Pitch 45 at the same point was refused as out of reach.
6. Raise the empty hand and send it home.
   before: Open hand at the plate, z 1.008. z 1.18: 23 cm above the plate top; p still 75.
   code:
       m6 = robot.goto((0.30, -0.15, 1.18), pitch=p, yaw=0)
       h = robot.home()
   after: The rise ended at z 1.175 (step 280) without success; success came 9 steps into the homing move. (step 289)
