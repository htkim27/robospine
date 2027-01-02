### CloseFridge (819 steps)
Scene: Fridge with two side-by-side doors, both open roughly 90° towards the robot: hinges at about (0.6, 0.41) and (0.6, -0.45), free edges at about x 0.21. There was room for the hand on the outer side of each door.
Key: For each door, the closed gripper went round the free edge to the outer face, swept an arc about the hinge to 60° at pitch 45, then the base drove forward to push the door the rest of the way. The episode ended during that forward drive on the second (right) door, 14 steps after its arm sweep finished.
1. Bring the closed hand round the free edge to the outside of the left door.
   before: Arm home, gripper closed, base (-0.354, 0.262) heading -5: about 0.95 m in front of the hinge and 0.15 m inward of it. First point: in front of the free edge (x 0.21), 0.11 m outward of the hinge line y 0.41. Second: 4 cm past the edge towards the fridge, 0.12 m outward. z 1.05: push height.
   code:
       print(robot.goto((0.08,0.52,1.1),pitch=45,yaw=-45,roll=0))
       print(robot.goto((0.25,0.53,1.05),pitch=45,yaw=-60))
   after: Hand at (0.243, 0.533, 1.046), outside the left door. (step 522)
   why: Earlier tries at pitch 0 from other base positions were blocked at the 20° target or could not reach 42°; dry runs at pitch 45 from this base reached much further.
2. Sweep the hand on an arc about the left hinge, pushing the door towards closed.
   before: Hand outside the door. Q(a, r, off) = (0.6 - r*cos a, 0.41 - r*sin a, 1.05) for off = 0: (0.6, 0.41) is the hinge, r 0.33 m is the push radius, a is the closing angle (0 = door open 90°). Yaw turns from -60 to 0 over 90°.
   code:
       yw=lambda a:-60+a*60/90
       for a in (12,30,45,60,75):
           q=Q(a,0.33,0.0)
           try:m=robot.goto(q,pitch=45,yaw=yw(a))
           except Exception as e: print(e);break
   after: Hand at (0.428, 0.125, 1.045), the 60° point; the 75° target was refused as out of reach. (step 588)
3. Drive the base forward with the arm held, to push the left door shut.
   before: Hand still on the door at the 60° point, x 0.428; base (-0.354, 0.262) heading -5. 0.18 m is roughly the distance from the hand to the fridge front at x 0.6.
   code:
       print(robot.drive(forward=0.18))
   after: Base stopped against resistance at (-0.189, 0.247), 14 mm short; hand at x 0.577; the left door was judged closed and flush in the picture. (step 627)
   why: The arm could not reach the 75° point from this base without being stretched almost straight.
4. Back off, move the hand to the right side, then move the base in front of the right door.
   before: Hand at the closed left door. Base targets: x -0.35 is 0.95 m in front of the hinges; y 0.12 is for backing off; y -0.29 is 0.16 m inward of the right hinge (y -0.45). The hand target is in front of the doors' free edges.
   code:
       print(robot.drive(to=(-0.35,0.12),heading=0))
       print(robot.goto((0.06,-0.14,1.1),pitch=45,yaw=30,roll=0))
       print(robot.drive(to=(-0.35,-0.29),heading=5))
   after: Base (-0.350, -0.297) heading 5; hand (0.088, -0.518, 1.101), in front of and outward of the right door's edge. (step 719)
5. Go outside the right door and sweep the mirrored arc about its hinge.
   before: First point: 3 cm past the free edge towards the fridge, 0.135 m outward of the hinge line. R(a) = (0.6 - 0.33*cos a, -0.45 + 0.33*sin a, 1.05): right hinge (0.6, -0.45), radius 0.33 m. yr(a) = 60 - a*60/90.
   code:
       print(robot.goto((0.24,-0.585,1.05),pitch=45,yaw=60))
       for a in (12,30,45,60):
           q=R(a)
           m=robot.goto(q,pitch=45,yaw=yr(a)); print(a,m)
   after: Hand at (0.428, -0.165, 1.044), the 60° point; no move was blocked. (step 805)
6. Drive the base forward to push the right door shut.
   before: Hand at the 60° point, x 0.428; base (-0.350, -0.297) heading 5. 0.19 m is roughly the distance from the hand to the fridge front at x 0.6.
   code:
       if good: print(robot.drive(forward=0.19))
   after: The environment reported SUCCESS during this drive. (step 819)
   why: On the left door the arm alone could not reach past the 60° point from the same distance.
