### OpenStandMixerHead (428 steps)
Scene: A stand mixer stood on the counter ahead of the robot, side-on: hinge at about (0.456, 0.003, 1.113), head reaching about 22 cm to +y. The head opens by tilting up and back towards -y.
Key: The closed hand lifted the head from under its nose in an arc around the hinge, but 61° of hand travel did not end the episode. It ended during a further straight push towards the hinge side (-y), with the hand back at the arc's end point and roll 0.
1. Bring the closed hand level in front of the head's nose, then slide it in underneath.
   before: Gripper already closed (grip='close' in an earlier goto), hand near (0.389, 0.197, 1.298), head down. h: the hinge, measured from the same point in the left and right pictures. under: x about the hinge's, y 22 cm from the hinge towards the nose, z about 1 cm below the hinge; pre: same y and z, 12 cm nearer the robot.
   code:
       h = (0.456, 0.003, 1.113)
       pre = (0.32, 0.22, 1.10)
       under = (0.44, 0.22, 1.10)
           print('move pre:', robot.goto(pre, pitch=0, yaw=0))
           print('move under:', robot.goto(under, pitch=0, yaw=0))
   after: Hand at (0.434, 0.228, 1.111), 14 mm short of the target, with a wrist joint at its limit; the arc still worked from there. (step 196)
   why: An earlier try aimed at z 1.178, about 8 cm higher; its arc push touched nothing and went 0 of 60°.
2. Push the head up in an arc around the hinge.
   before: Closed hand under the nose at (0.434, 0.228, 1.111). h: the measured hinge; 60: degrees to turn; axis x: the hinge line runs along x, away from the robot.
   code:
           p = robot.push_arc(h, 60, axis='x')
   after: Hand went 61° to (0.432, 0.064, 1.346), roll 56; episode not over. Its track turned about a line 7 cm from the given hinge. (step 348)
3. Return the hand to where the arc ended, now with roll 0.
   before: Hand had been backed off to (0.189, 0.062, 1.443), roll 56, which did not end the episode. Target: the arc's end point, about 1 cm higher.
   code:
       print(robot.goto((0.43, 0.06, 1.36), pitch=0, yaw=0, roll=0))
   after: Hand at (0.425, 0.060, 1.358), roll 2. (step 411)
   why: The episode was still running after the 60° arc and after backing the hand away.
4. Push straight towards the hinge side to tilt the head further back.
   before: Hand at (0.425, 0.060, 1.358), 6 cm to the nose side (+y) of the hinge and about 25 cm above it. by: 10 cm along -y, from the nose side towards and past the hinge.
   code:
       print(robot.goto(by=(0.0, -0.10, 0.0)))
   after: The episode ended in success during this move. (step 428)
   why: The 60° arc alone had not met the success condition.
