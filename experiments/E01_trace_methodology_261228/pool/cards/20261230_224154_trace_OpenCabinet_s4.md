### OpenCabinet (545 steps)
Scene: Upper cabinet with two doors hinged at the outer edges (y 0.45 and -0.55, front x about 0.455). The two vertical handles sit side by side at the middle seam (x 0.406, y -0.006 and -0.094, z about 1.46 to 1.58).
Key: Each door was gripped by its handle and swung about its measured hinge edge, about 65° with the arm, then further by driving the base around the same hinge. The episode ended during the base turn on the second (right) door, with the left door already released.
1. Park in front of the left handle and grip it.
   before: Base at (-0.358, 0), arm home, gripper open. Base target: about 0.69 m back from the handle, y close to the handle's. Hand: y of the handle, z 1.55 on the handle's length; x 0.29 is about 12 cm in front of it, x 0.415 about 1 cm past its measured x.
   code:
       print(robot.drive(to=(-0.28, -0.01), heading=0))
       print(robot.goto((0.29, -0.005, 1.55), pitch=0, yaw=0, grip=0.6))
       print(robot.goto((0.415, -0.005, 1.55), pitch=0, yaw=0))
       g = robot.gripper('close')
   after: Holding something about 2.1 cm wide, hand at (0.409, -0.005, 1.549). (step 102)
2. Swing the left door with the arm in two arcs about its hinge.
   before: Left handle held, base at (-0.275, -0.011). H_L: measured outer edge of the left door (x, y) at grip height. Negative angle opens the left door; a was -35, the largest angle tried that the dry run found reachable.
   code:
       H_L = (0.455, 0.450, 1.55)
       print('arc -30:', robot.arc(H_L, -30))
       print('arc', a, robot.arc(H_L, a))
   after: Hand at (0.031, 0.286, 1.548), yaw -64, still holding. (step 190)
   why: After the first -30, dry runs of a further -60, -50 and -40 were not reachable from this base position.
3. Swing the left door further by driving the base around the hinge.
   before: Handle held at yaw -64, base at (-0.274, -0.010) heading 0. H_L[:2]: the left hinge x, y; -28: further opening angle in degrees.
   code:
       print('drive turn:', robot.drive(turn=-28, about=H_L[:2]))
   after: Base at (-0.405, 0.392) heading -28. The handle slipped out on the way; the door's final angle was not measured. (step 222)
   why: The arm alone could not reach much further from the parked base.
4. Open the gripper, back away, home the arm and park in front of the right handle.
   before: Hand empty beside the open left door, base at (-0.405, 0.392) heading -28. (-0.65, 0.35): about 25 cm back from there; (-0.55, -0.10): clear of the cabinet, at the right handle's y; (-0.28, -0.10): same standoff as for the left.
   code:
       print(robot.gripper('open'))
       print(robot.drive(to=(-0.65, 0.35)))
       print(robot.home())
       print(robot.drive(to=(-0.55, -0.10), heading=0))
       print(robot.drive(to=(-0.28, -0.10), heading=0))
   after: Base at (-0.272, -0.100) heading 0, arm home. (step 386)
   why: Moving the hand away first (2 cm back, 8 cm sideways) was refused because the arm would be stretched almost straight; backing the base worked.
5. Grip the right handle.
   before: Base in front of the right handle, arm home. y -0.094: the measured right handle; x and z as for the left.
   code:
       print(robot.goto((0.29, -0.094, 1.55), pitch=0, yaw=0, grip=0.6))
       print(robot.goto((0.415, -0.094, 1.55), pitch=0, yaw=0))
       g = robot.gripper('close')
   after: Holding something about 2.1 cm wide, hand at (0.409, -0.094, 1.549). (step 447)
6. Swing the right door with the arm in two arcs about its hinge.
   before: Right handle held, base at (-0.272, -0.100). H_R: measured outer edge of the right door at grip height. Positive angle opens the right door; a was 35, the largest angle tried that the dry run found reachable.
   code:
       H_R = (0.455, -0.553, 1.55)
       print('arc 30:', robot.arc(H_R, 30))
       print('arc', a, robot.arc(H_R, a))
   after: Hand at (0.029, -0.386, 1.548), yaw 63, still holding. (step 532)
   why: After the first 30, dry runs of a further 60, 50 and 40 were not reachable from this base position.
7. Swing the right door further by driving the base around its hinge.
   before: Right handle held at yaw 63, base at (-0.272, -0.101) heading 0. H_R[:2]: the right hinge x, y; 28: further opening angle in degrees.
   code:
       print(robot.drive(turn=28, about=H_R[:2]))
   after: Success was reported during this drive, 13 steps in. (step 545)
   why: The arm alone could not reach much further from the parked base.
