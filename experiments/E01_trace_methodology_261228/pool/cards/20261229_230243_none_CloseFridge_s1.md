### CloseFridge (329 steps)
Scene: Side-by-side fridge with the left door open about 90 degrees, its free edge pointing at the robot, and the right door closed. The robot started on the inner side of the open door; the hinge was at about (0.61, 0.56) and the free edge at about (0.11, 0.49).
Key: The closed hand swept the door most of the way from its outer side with an arc about the hinge. The base then moved in front of the fridge, and the episode ended during a short straight push of the hand towards it (+x).
1. Back away and go round the free edge to the door's outer side.
   before: Base at (0, 0) heading 0, on the inner side of the door, arm in home pose. First drive: 0.4 m back, slightly left; second: 0.45 m left, turning back to heading 0. Third target: about 0.36 m short of the free edge in x and 0.19 m beyond it in y, on the outer side, turned 15 degrees towards the door.
   code:
       d = robot.drive(forward=-0.4, left=0.1, turn=15)
       d = robot.drive(0, 0.45, -15)
       d = robot.drive(to=(-0.25, 0.68), heading=-15)
   after: Base at (-0.242, 0.684) heading -15. (step 90)
2. Put the closed hand beside the outer face, near the free edge.
   before: Base on the outer side. p_start: x 7 cm from the free edge towards the hinge; y about 0.15 m outside the measured free edge; z 1.05 m. Yaw -90 points the hand at the door's outer face.
   code:
       p_start = (0.18, 0.65, 1.05)
       m = robot.goto(p_start, pitch=0, yaw=-90, grip='close')
   after: Hand at (0.195, 0.657, 1.082), 36 mm short of target with joint 7 at its limit; good enough for the sweep. (step 136)
3. Sweep the door towards closed in an arc about the hinge.
   before: Closed hand on the outer side near the free edge. hinge: x, y of the measured hinge corner, z at hand height; 65: degrees of arc, less than the full swing.
   code:
       hinge = (0.61, 0.56, 1.05)
       pa = robot.push_arc(hinge, 65, axis='z')
   after: Hand went 60 degrees to (0.247, 0.377, 1.156), then was reported as slid off, with joint 7 at its limit. The door was not yet fully closed. (step 252)
4. Back the hand off and drive in front of the fridge, facing it.
   before: Hand at (0.247, 0.377, 1.156), base still at the side. by: 8 cm back, away from the fridge. Base target: about 0.66 m in front of the hinge in x, 0.21 m from it in y towards the door's closed side, heading 0 facing the fridge.
   code:
       print(robot.goto(by=(-0.08, 0, 0)))
       print(robot.drive(to=(-0.05, 0.35), heading=0))
   after: Base at (-0.046, 0.343) heading 0. (step 294)
   why: The arc from the side ended with the hand slid off and joint 7 at its limit, before the door was closed.
5. Reach forward to the door front with the hand still closed.
   before: Base facing the fridge. Target: x 6 cm before the hinge's x; y 0.26 m from the hinge towards the free edge, about mid-door; z 1.10 m; hand pointing straight ahead.
   code:
       print(robot.goto((0.55, 0.30, 1.10), pitch=0, yaw=0))
   after: Hand at (0.550, 0.324, 1.121), 31 mm short of target with joints 5 and 7 at their limits; episode still running. (step 322)
6. Push straight on towards the fridge.
   before: Closed hand at (0.550, 0.324, 1.121), base still. by: 6 cm further in x, towards the fridge; roll reset to 0.
   code:
       print(robot.goto(by=(0.06, 0, 0), roll=0))
   after: Success reported 7 steps into this move, before it returned. (step 329)
   why: The previous reach had not ended the episode.
