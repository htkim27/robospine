### SlideDishwasherRack (200 steps)
Scene: The dishwasher was already open, to the right of the robot's start pose, with its door extending into the floor space. The top rack's front edge was at about x 0.31, z 0.60, spanning y -0.27 to -0.73; the robot faced +x and the rack slid out towards -x.
Key: With the base centred on the rack, the gripper closed on something about 0.8 cm wide at the middle of the rack's front edge and held it. The episode ended in success during the slow, straight arm pull towards the robot, with the base standing still.
1. Back the base straight away from the counter.
   before: Base at the start pose (0, 0), heading 0, facing the counter; open dishwasher to the right. -0.35: metres backwards.
   code:
       print(robot.drive(forward=-0.35))
   after: Base at (-0.358, 0.000), heading 0. (step 28)
2. Drive sideways until the base is centred in front of the rack, facing it.
   before: Base backed off, hand empty. y -0.50: the middle of the rack's width; x -0.38: about 0.69 m in front of the rack's front edge (x 0.31); heading 0: facing into the dishwasher.
   code:
       print(robot.drive(to=(-0.38, -0.50), heading=0))
   after: Base at (-0.380, -0.508), heading 0. (step 64)
3. Bring the open hand, pointing down, to a point in front of and above the rack's front edge, then forward over it.
   before: Base in front of the rack. The front edge's middle (0.309, -0.500, 0.599) is the mean of its two front corners, each located from a pixel pair in the left and right views. First point: 16 cm nearer the robot and 8 cm above it; second: 6 cm directly above it. pitch 90: hand down; yaw 90 as used for this edge running along y.
   code:
       m1 = robot.goto((0.15, -0.50, 0.68), pitch=90, yaw=90, grip='open')
       if m1.ok:
           m2 = robot.goto((0.309, -0.500, 0.66), pitch=90, yaw=90)
   after: Hand stopped 29 mm short at (0.280, -0.500, 0.653), pitch 85, above the front edge; this was close enough. (step 149)
4. Lower the hand onto the front edge and close the gripper.
   before: Open hand at (0.280, -0.500, 0.653), pitch 85. x, y and pitch: where the hand had stopped; z 0.57: 3 cm below the measured edge height.
   code:
       m1 = robot.goto((0.280, -0.500, 0.57), pitch=85, yaw=90)
       g = robot.gripper('close')
   after: Hand stopped 24 mm short at (0.295, -0.497, 0.588); gripper holding something about 0.8 cm wide. (step 179)
   why: The previous move could not reach x 0.309 at pitch 90, so the pose actually reached was used.
5. Pull the held rack straight out towards the robot, slowly, with the arm.
   before: Gripper holding at (0.295, -0.497, 0.588), base still at (-0.380, -0.508). -0.35 in x: 35 cm out of the dishwasher, towards the base.
   code:
       if g.holding:
           m2 = robot.goto(by=(-0.35, 0, 0), speed=0.15)
   after: Success was reported during the pull, 21 steps after the grip; the distance pulled was not reported. (step 200)
