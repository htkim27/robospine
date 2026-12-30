### PickPlaceCounterToCabinet (223 steps)
Scene: A white ladle lay on the counter (z about 0.93), its handle pointing along x towards the robot, below an upper cabinet that was already open. The shelf's front edge was at x about 0.38-0.41, z about 1.43, with free space on its right side.
Key: The ladle was gripped by the handle from above, carried up in front of the cabinet, then moved in over the shelf with the hand tilted to pitch 45 and released, all without moving the base. Success came not at the release but 22 steps later, while the open hand was backing out of the cabinet.
1. Go above the ladle handle with the gripper pointing down and partly open, then lower onto it.
   before: Hand empty, base at its start pose, never driven. pick_xy: near the middle of the handle, from triangulation and depth; 1.05: about 12 cm above it; 0.933: measured handle height; yaw -5: roughly along the handle, so the fingers close across it.
   code:
       pick_xy = (0.361, -0.172)
       m1 = robot.goto((*pick_xy, 1.05), pitch=90, yaw=-5, grip=0.6)
       m2 = robot.goto((*pick_xy, 0.933), pitch=90, yaw=-5)
   after: Hand at (0.359, -0.171, 0.938), around the handle. (step 47)
2. Close the gripper and lift straight up.
   before: Fingers on either side of the handle. 1.15: about 22 cm above the grasp height.
   code:
       g = robot.gripper('close')
           m3 = robot.goto((*pick_xy, 1.15), pitch=90, yaw=-5)
   after: Holding at a 1.1 cm gap; the lift stopped 18 mm short at z 1.133 and the gap shrank to 0.4 cm, so the handle had turned or slid in the fingers. (step 82)
3. Back away from under the cabinet, then rise in front of it while tilting the hand to pitch 45.
   before: Ladle in hand, z 1.133. x 0.25: about 13-16 cm in front of the shelf's front edge; y -0.20: near the middle of the shelf's width; 1.15: about the current height; 1.55: about 12 cm above the shelf.
   code:
           ("back", (0.25, -0.20, 1.15), 90),
           ("up", (0.25, -0.20, 1.55), 45),
       for name, xyz, p in wps:
           m = robot.goto(xyz, pitch=p, yaw=-5)
   after: Hand at (0.250, -0.200, 1.544), pitch 47, in front of the opening. (step 134)
   why: The straight lift at the pick position had stopped short. In dry runs of a pose inside the cabinet, pitch 90 and 70 were out of reach from this base position; 45 was reachable.
4. Move the hand into the cabinet, then lower it towards the shelf.
   before: Hand in front of the opening with the ladle. x 0.50: about 10 cm behind the shelf's front edge; 1.53: about 10 cm above the shelf; 1.46: about 3 cm above it.
   code:
           ("in", (0.50, -0.20, 1.53), 45),
           ("down", (0.50, -0.20, 1.46), 45),
       for name, xyz, p in wps:
           m = robot.goto(xyz, pitch=p, yaw=-5)
   after: Hand at (0.499, -0.201, 1.469), pitch 46, inside the cabinet. (step 187)
5. Open the gripper and back out of the cabinet.
   before: Hand low over the shelf with the ladle. Retreat target: x 0.25, y -0.20 as in front of the cabinet before; 1.53: the entry height.
   code:
           print("open:", robot.gripper('open'))
           print("retreat:", robot.goto((0.25, -0.20, 1.53), pitch=45, yaw=-5))
   after: Gripper fully open at step 201 with no success yet; the episode ended in success during the retreat. (step 223)
   why: Releasing alone did not end the episode; it ended only as the hand withdrew.
