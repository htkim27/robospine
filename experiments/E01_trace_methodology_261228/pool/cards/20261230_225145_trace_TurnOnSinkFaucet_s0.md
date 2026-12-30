### TurnOnSinkFaucet (134 steps)
Scene: The faucet has a separate upright lever (x 0.755, y -0.305, z about 1.025 to 1.10) to the right of its column and spout, seen from the robot facing +x. The gap between lever and column was estimated at about 3.5 cm.
Key: The closed fingers went into the gap between column and lever, then moved sideways to -y, away from the column. The episode ended during the first push, commanded as 6 cm sideways and 1 cm down; no grasp was needed.
1. Drive the base in front of the lever, facing the faucet.
   before: Start of the episode. Target: y -0.30 is about the lever's y; x 0.05 is about 0.70 m short of the lever; heading 0 faces +x, towards the faucet.
   code:
       print(robot.drive(to=(0.05,-0.30),heading=0))
   after: Base at (0.051, -0.307), heading 0. (step 26)
2. Close the gripper and bring the hand to a point in front of, right of and above the approach line.
   before: Base in front of the lever. P: the gap point, at the lever's x, about 2 cm from the lever towards the column (+y), at mid-lever height. d: the pointing direction for yaw 30, pitch 20 down. q: 13 cm back from P along d. This move goes to q plus 10 cm back, 6 cm right, 6 cm up.
   code:
       P=np.array([0.76,-0.284,1.065]);best=None
       y=30;A=dict(pitch=20,yaw=y,roll=90)
       d=np.array([math.cos(math.radians(y))*math.cos(math.radians(20)),math.sin(math.radians(y))*math.cos(math.radians(20)),-math.sin(math.radians(20))])
       q=P-0.13*d
       print(robot.goto(tuple(q+[-0.1,-0.06,0.06]),grip='close',**A))
   after: Hand at (0.551, -0.400, 1.162), pitch 20, yaw 30, roll 89, commanded closed. (step 66)
   why: Roll 90 turns the hand's width vertical, planned to keep it clear of the spout. In dry runs at yaw 15, roll -90 was out of reach or near a joint limit at some points; roll 90 was reachable.
3. Move to the start of the straight approach.
   before: Hand at (0.551, -0.400, 1.162). q: 13 cm back from the gap point P along the pointing direction.
   code:
       print(robot.goto(tuple(q),**A))
   after: Hand at (0.649, -0.346, 1.109), pitch 20, yaw 30, roll 90. (step 82)
4. Slide the closed fingers slowly into the gap between column and lever.
   before: Hand 13 cm back from P on the approach line, pointing at P with the same angles.
   code:
       m=robot.goto(tuple(P),speed=0.15,**A);print(m)
   after: Hand at (0.755, -0.288, 1.065), about 2 cm to the column side of the lever's measured line. (step 105)
5. Push the lever sideways, away from the column.
   before: Closed fingers in the gap, base still. by: 6 cm to -y (from the column towards and past the lever) and 1 cm down.
   code:
           print(robot.goto(by=(0,-0.06,-0.01),speed=0.15,**A))
   after: SUCCESS was reported during this push, 29 steps after it began; the final hand and lever positions were not reported. (step 134)
