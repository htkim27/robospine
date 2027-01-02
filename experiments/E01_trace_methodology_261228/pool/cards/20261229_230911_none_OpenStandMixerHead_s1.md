### OpenStandMixerHead (346 steps)
Scene: A stand mixer stood on the counter in front of the robot, side-on: head pointing to the robot's left (+y), hinge at the right end (y -0.09, z 1.10), nose at about (0.34, 0.147, 1.20). From the start position the arm could not get down to nose height beside it.
Key: A closed hand beside the nose tilted the head up with a 60° push_arc about the measured hinge. That alone did not end the episode: success came 4 steps into moving the hand back off the head, after a further 6 cm nudge; the record does not separate the nudge's effect from the withdrawal's.
1. Back the base away and shift it toward the nose side.
   before: Base at (0, 0) heading 0; hand already closed (grip='close' in an earlier goto), at (0.340, 0.245, 1.187), left of the nose. Numbers: 25 cm back, 15 cm left, so that the base is level in y with the nose (y about 0.147).
   code:
       d = robot.drive(-0.25, 0.15, 0)
   after: Base at (-0.258, 0.152), heading 0. (step 82)
   why: From the original base position, two gotos to z 1.14 beside the nose stopped 79 mm and 47 mm away.
2. Lower the closed hand beside the nose.
   before: Base backed off, hand closed. x: that of nose and hinge; y: about 7 cm beyond the nose tip; z: about 6 cm below the measured nose point (1.20).
   code:
       m1 = robot.goto((0.340, 0.220, 1.140), pitch=30, yaw=0)
   after: Hand at (0.321, 0.230, 1.151), pitch 30; 24 mm short, but low enough for the push. (step 118)
3. Push the head up around its hinge.
   before: Closed hand at (0.323, 0.229, 1.149), beside the nose; a goto to slide it under the nose had been blocked and barely moved it. center: the measured hinge; axis 'x': horizontal, across the head; angle: 60° of opening.
   code:
       p = robot.push_arc(center=(0.345, -0.090, 1.104), angle=60, axis='x')
   after: Hand went the full 60° to (0.319, -0.068, 1.441); head tilted back, but no success yet. Took 204 steps; the hand's track turned about a line 15 cm from the given center. (step 331)
4. Nudge the head further in the opening direction.
   before: Hand at (0.319, -0.068, 1.441), where the push ended. by: 6 cm toward the hinge side (-y), away from where the nose was, and 2 cm down.
   code:
       m1 = robot.goto(by=(0, -0.06, -0.02))
   after: Hand at (0.317, -0.126, 1.429); episode still running. (step 342)
   why: The episode had not ended after the 60° push.
5. Move the hand back off the head.
   before: Hand at (0.317, -0.126, 1.429). by: 15 cm back toward the original nose side (+y) and 5 cm up.
   code:
       m2 = robot.goto(by=(0, 0.15, 0.05))
   after: Success reported during this move, before it finished. (step 346)
   why: The episode was still running after the push and the nudge.
