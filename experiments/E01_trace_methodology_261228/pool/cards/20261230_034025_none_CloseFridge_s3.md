### CloseFridge (704 steps)
Scene: Fridge with two side-by-side doors, both standing open about 90° toward the robot: free edges at x≈0.32, front at x≈0.63, outer faces at y≈0.26 (left) and y≈-0.49 (right). There was floor space to drive back and to pass in front of both doors.
Key: The closed hand was held on the outer side of each door in a bent-arm pose at handle height (z 1.3), and the base did the pushing: sideways to swing the door past halfway, then forward to shut it. The episode ended during the forward drive against the right door, with the left already shut.
1. Bring the base close and put the closed hand outside the left door.
   before: Hand already on the outer side of the left door, gripper closed. Base target: x about 0.44 m short of the free edge, y about 0.10 m outside the door's outer face. Hand target: x 0.40 = about 8 cm past the free edge toward the hinge; y 0.43 = about 17 cm outside the outer face; z=1.3 (handle spans about 1.13-1.51), p=15, y=0 (yaw), chosen by dry runs as reachable without a joint limit.
   code:
       print(robot.drive(to=(-0.12,0.36),heading=0))
       m=robot.goto((0.40,0.43,z),pitch=p,yaw=y);print(m)
   after: Base (-0.112, 0.359), hand (0.398, 0.432, 1.308), pitch 15, yaw 2. (step 392)
   why: From a base at x -0.36, arm moves to z 0.92-0.95 were blocked (wrist joint limit, then arm too stretched), and push_arc touched nothing.
2. Drive the base right so the hand swings the left door inward.
   before: Hand outside the left door as above, arm held still. -0.30: carries the hand from 17 cm outside the open door's face to about 14 cm past it.
   code:
       if m.ok: print(robot.drive(0,-0.30,0))
   after: Base (-0.111, 0.051), hand (0.402, 0.122, 1.288); door partly closed. (step 418)
3. Drive further right, then forward, to shut the left door.
   before: Hand against the outside of the partly closed door. The sideways parts total about 0.18 m, taking the hand to y≈-0.07, near where the free edge ends up when shut (y≈-0.05); the forward parts total 0.24 m, taking it to the fridge front.
   code:
       print(robot.drive(0,-0.12,0))
       print(robot.drive(0.12,-0.06,0))
       print(robot.drive(0.12,0,0))
   after: Last drive stopped 11 mm short against resistance; hand (0.608, -0.074, 1.292). Door's outer edge at x 0.623, level with its hinge side (x 0.636): shut. A second push left it in the same place. (step 487)
4. Open the gripper, back away, and drive right past the open right door.
   before: Base (0.095, -0.060), hand (0.571, 0.036, 1.300) at the shut left door. -0.36: brings the hand to x 0.24, about 9 cm short of the right door's free edge. -0.70: hand y about 21 cm outside the right door's outer face.
   code:
       print(robot.gripper(0.7))
       print(robot.drive(-0.36,0,0))
       s=robot.state()
       print(robot.drive(0,-0.70-s.at[1],0)); print(robot.state())
   after: Base (-0.269, -0.781), hand (0.245, -0.710, 1.300), same arm pose. (step 623)
   why: The gripper was opened first in case it had closed on the handle (it read 2.5 cm open) and would pull the door open again.
5. Move forward beside the right door, close the gripper, and drive left to swing the door inward.
   before: Hand right of the open right door and short of its free edge. 0.17: puts the hand about 9 cm past the free edge toward the hinge; -0.04: extra side clearance; 0.42: sweeps the hand from outside the door to about 17 cm past its open position.
   code:
       print(robot.drive(0.17,-0.04,0)); print(robot.gripper('close'))
       d=robot.drive(0,0.42,0);print(d);print(robot.state().at)
   after: Base (-0.095, -0.393), hand (0.416, -0.317, 1.301); right door more than halfway shut. (step 685)
6. Drive forward to push the right door shut.
   before: Hand against the outside of the partly closed right door. 0.12 + 0.14: a little more than the roughly 0.2 m from the hand to the fridge front; 0.05: a small shift toward the free edge.
   code:
       print(robot.drive(0.12,0.05,0));print(robot.state().at)
       print(robot.drive(0.14,0.0,0));print(robot.state().at)
   after: After the first drive the hand was at (0.536, -0.250, 1.300); success came 2 steps into the second. (step 704)
