### CloseToasterOvenDoor (233 steps)
Scene: The toaster oven stands on a counter straight ahead of the robot (heading 0), its door hanging open about level. The door's front edge is near x 0.20, z 0.93 and its hinge near x 0.42, z 0.97 (rough two-view points, 6-9 mm ray gap).
Key: With the base 0.12 m closer, the closed gripper pushed forward and up in an arc towards the hinge side; the episode ended during the move to p3. The same kind of push from further back had been BLOCKED with the arm stretched.
1. Close the gripper and back the base away.
   before: Hand at home (0.24, -0.02, 1.30), base at x 0, door open. -0.25: metres backwards, to make room to reach under the door's front edge.
   code:
       g = robot.gripper('close')
       d = robot.drive(forward=-0.25)
   after: Gripper closed and empty, base at x -0.258. (step 32)
2. Bring the hand low in front of the door's front edge.
   before: Base at x -0.258. fx, fy, fz: measured middle of the door's front edge (0.197, -0.089, 0.931). Targets: 6 cm in front of it, then at it, both 2 cm below. chosen_p = 45, the first pitch whose dry run passed for all points.
   code:
       ('pre',   (fx - 0.06, fy, fz - 0.02)),
       ('under', (fx + 0.00, fy, fz - 0.02)),
       m = robot.goto(xyz, pitch=chosen_p, yaw=0, roll=0)
   after: Hand at (0.137, -0.089, 0.912), 6 cm short of the point under the edge: wrist at its joint limit and base pushed back slightly. (step 100)
3. Push up and forward against the door.
   before: Hand low at the front edge. hx, hz: measured hinge (0.420, 0.970); radius = hx - fx = 0.223, the door's depth. Points follow an arc from the front edge up to above the hinge.
   code:
       ('up1',   (fx + 0.02, fy, fz + 0.07)),
       ('up2',   (fx + 0.09, fy, fz + 0.15)),
       ('shut1', (hx - 0.02, fy, hz + radius - 0.02)),
       ('shut2', (hx + 0.02, fy, hz + radius - 0.02)),
       m = robot.goto(xyz, pitch=chosen_p, yaw=0, roll=0)
   after: All four moves BLOCKED, hand at (0.178, -0.057, 1.117). The door was not closed; judged from the pictures, it was partly raised, at about 45°. (step 166)
4. Pull the hand back in front of the door, then drive closer.
   before: Hand at (0.178, -0.057, 1.117), base near x -0.28. Target: about 4 cm back and 8 cm lower, same y. 0.12: metres forward.
   code:
       m0 = robot.goto((0.14, -0.06, 1.04), pitch=45, yaw=0, roll=0)
       d = robot.drive(forward=0.12)
   after: Hand reached (0.137, -0.058, 1.035) before the drive; base then at x -0.159. (step 202)
   why: From further back, the arm pressed at full force with the elbow too wide open and stopped; the result advised driving closer.
5. Push the door shut in an arc, forward and up.
   before: Base at x -0.159, hand in front of the partly raised door. y -0.06: the hand's current y, 3 cm from the measured door middle. x runs to the measured hinge x (0.42); z rises from 8 to 18 cm above the hinge.
   code:
       ('p1', (0.26, -0.06, 1.05)),
       ('p2', (0.35, -0.06, 1.11)),
       ('p3', (0.42, -0.06, 1.15)),
       for name, xyz in pts:
       m = robot.goto(xyz, pitch=45, yaw=0, roll=0)
   after: p1 and p2 reached unblocked, the latter at (0.344, -0.060, 1.103); success came during the move to p3. (step 233)
