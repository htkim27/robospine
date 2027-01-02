### OpenCabinet (584 steps)
Scene: Closed upper cabinet with two doors, each about 0.6 m wide, hinged at the outer edges. Vertical bar handles (z about 1.46-1.67) sit side by side at the centre, about 12 cm apart.
Key: Each door was held by its handle and swung about its measured hinge: two 30° arm arcs, then a base drive turning about the same hinge for the last 30°. The episode ended during that drive on the second (right) door, after its arcs to about 60° had not yet triggered success.
1. Grasp the left handle at mid-height.
   before: Base at (-0.358, 0.000) heading 0, arm home, gripper open. hx, hy, hz: measured left handle, z midway between its two ends (0.414, 0.027, 1.565); 0.11: stop 11 cm in front. forward=0.09: brings the base to about 0.68 m from the handle.
   code:
       print(robot.goto((hx - 0.11, hy, hz), pitch=0, yaw=0, grip=0.6))
       print(robot.drive(forward=0.09, left=0, turn=0))
       print(robot.goto((0.415, 0.027, 1.565), pitch=0, yaw=0))
       g = robot.gripper('close')
   after: Base at (-0.264, 0.000), hand at (0.414, 0.029, 1.563), holding something about 1.9 cm wide. (step 100)
   why: Without the 9 cm drive, the move to the handle was refused: the arm would be stretched almost straight.
2. Swing the left door to about 60° with two arm arcs about its hinge.
   before: Left handle held, base at (-0.264, 0.000). H1: left hinge, x, y as measured at the door's outer edge (within 1 cm), z = handle mid-height. Negative angle opens the left door.
   code:
       H1 = (0.445, 0.610, 1.565)
       print(robot.arc(H1, -30))
       print("arc -30:", robot.arc(H1, -30))
   after: Hand at (-0.072, 0.336, 1.562), yaw -60; base not moved. (step 207)
3. Swing the left door a further 30° by driving the base around the hinge.
   before: Left handle held at yaw -60, base at (-0.264, 0.000) heading 0. H1[:2]: x, y of the left hinge.
   code:
       print("drive -30:", robot.drive(turn=-30, about=H1[:2]))
   after: Base at (-0.475, 0.440) heading -30, hand at (-0.145, 0.644, 1.562) yaw -90. The handle slipped out on the way; the gripper is empty. (step 242)
4. Back away from the open left door, home the arm, and drive in front of the right handle.
   before: Hand empty beside the left door, base at (-0.475, 0.440) heading -30. (-0.75, 0.52): about 28 cm back and 8 cm further left. y -0.09: measured y of the right handle; x -0.60: clear of the cabinet, x -0.27: about 0.68 m from the handle.
   code:
       print(robot.drive(to=(-0.75, 0.52)))
       print(robot.home())
       print(robot.drive(to=(-0.60, -0.09), heading=0))
       print(robot.drive(to=(-0.27, -0.09), heading=0))
   after: Base at (-0.262, -0.090) heading 0, arm home. (step 406)
   why: Shifting the hand 8 cm sideways first was refused (arm almost straight), so the base moved instead.
5. Grasp the right handle at mid-height.
   before: Base at (-0.262, -0.090) heading 0, arm home. (0.415, -0.090, 1.565): measured right handle, mid-height; x 0.30: 11.5 cm in front of it.
   code:
       print(robot.goto((0.30, -0.090, 1.565), pitch=0, yaw=0, grip=0.6))
       print(robot.goto((0.415, -0.090, 1.565), pitch=0, yaw=0))
       g = robot.gripper('close')
   after: Hand at (0.409, -0.092, 1.564), holding something about 1.9 cm wide. (step 467)
6. Swing the right door with two arm arcs, then a base drive about its hinge.
   before: Right handle held, base at (-0.262, -0.090) heading 0. H2: right hinge, x, y near the measured outer edge (within 2 cm), z = handle mid-height. Positive angle opens the right door.
   code:
       H2 = (0.445, -0.675, 1.565)
       print("arc +30:", robot.arc(H2, 30))
       print("arc +30 more:", robot.arc(H2, 30))
       print("drive +30:", robot.drive(turn=30, about=H2[:2]))
   after: The arcs brought the hand to (-0.072, -0.397, 1.563), yaw 59, at step 565. Success came 19 steps later, during the drive. (step 584)
