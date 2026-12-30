### TurnOffStove (410 steps)
Scene: The stove knobs sit in a row on its vertical front face, at about hand height (z 0.84), with a guard rail just above them. The rear left burner's knob was at (0.215, 0.227, 0.840), left of the robot's centre line, and the base faced the stove at heading 0.
Key: The closed gripper, level and facing the knob, turned it by increasing roll; the episode ended during the move from roll 132 towards 175. Regripping at roll 35 left room for this long turn in one direction, after a turn the other way (195 to 148) had not ended the episode.
1. Back the base off so the level hand can reach both the knob and a point in front of it.
   before: Base at (-0.171, 0), heading 0, about 0.39 m from the knob face (x 0.215); hand still in its home pose relative to the base. -0.08: metres backwards.
   code:
       d = robot.drive(-0.08, 0, 0)
   after: Base at (-0.257, 0), about 0.47 m from the knob face. Points 1 cm and 8 cm in front of the knobs were both reachable at pitch 0, roll 150 to 210. (step 60)
   why: With the base at -0.171 the point in front of the knob was out of reach; at -0.358 a level hand reached neither point.
2. Bring the level hand in front of the target knob.
   before: Hand level at (0.118, 0.040, 0.827), in front of another knob in the row. Target: x 8 cm short of the knob face, y the first estimate of the target knob, z knob height.
   code:
       m = robot.goto(target, pitch=0, yaw=0, roll=180)
   after: Hand at (0.134, 0.216, 0.847), roll 180. The wrist picture from here corrected the knob centre to y 0.227, z 0.840. (step 150)
3. With the knob gripped, turn it by increasing roll, then release and back out.
   before: Gripper closed on the knob at (0.211, 0.230, 0.841), roll 148, after gripping at roll 195 and turning down. 0.140: x 7.5 cm in front of the knob face; 0.227, 0.840: knob centre.
   code:
       m1 = robot.goto(roll=180)
       m2 = robot.goto(roll=210)
       robot.gripper('open')
       m3 = robot.goto((0.140, 0.227, 0.840), pitch=0, yaw=0, roll=180)
   after: Roll reached 207 without the episode ending. Hand open at (0.144, 0.228, 0.841); the knob was judged from the wrist picture to be about 35 degrees clockwise from vertical. (step 272)
   why: Turning down from roll 195 to 148 had not ended the episode.
4. Regrip the knob at a low roll.
   before: Hand open, 7 cm in front of the knob. y, z: knob centre; x 0.145: 7 cm in front, 0.215: the knob face; roll 35: the knob's angle as read from the wrist picture.
   code:
       y, z = 0.227, 0.840
       m1 = robot.goto((0.145, y, z), pitch=0, yaw=0, roll=35, grip=0.5)
       m2 = robot.goto((0.215, y, z), pitch=0, yaw=0, roll=35)
       g = robot.gripper('close')
   after: Hand at (0.211, 0.226, 0.840), roll 35, holding something about 3.7 cm wide. (step 345)
   why: The earlier turn stopped at roll 207 without success; starting at 35 allowed a much longer turn the same way.
5. Turn the held knob by increasing roll in stages until the episode ends.
   before: Gripper closed on the knob at roll 35, base still. 90, 135, 175: successive roll targets in degrees, position unchanged.
   code:
       if g.holding:
           for r in [90, 135, 175]:
               m = robot.goto(roll=r)
   after: Roll reached 87 (finger gap fell from 3.7 to 1.6 cm, so the fingers slipped or settled on the knob), then 132. Success came during the move to 175, before release. (step 410)
