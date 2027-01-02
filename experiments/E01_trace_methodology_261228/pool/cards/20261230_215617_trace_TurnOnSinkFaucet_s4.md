### TurnOnSinkFaucet (562 steps)
Scene: Sink faucet with a thin upright lever rod (base at about 0.747, -0.217, 1.014; top about 7 cm higher), ahead and to the right of the start pose. Something, probably the counter, stopped the base from driving further forward or right.
Key: The lever was gripped from the right, tilted toward the robot with arcs about a y-axis at its foot, then pulled sideways to the right (-y) while still held. The episode ended during that sideways pull, before its result was printed; the arcs alone, and an earlier sideways pull without a fresh arc (the lever slipped out), did not end it.
1. Drive the base to the right, toward the lever.
   before: Base at (0, 0), heading 0, arm at home. Lever about 0.75 m ahead and 0.22 m to the right; the drives aim forward and to the right.
   code:
       d = robot.drive(forward=0.10, left=-0.30, turn=0)
       d = robot.drive(forward=0.0, left=-0.20, turn=0)
   after: Both drives were blocked short of their goals, but the base stood at (0.033, -0.209), almost level with the lever in y; the lever was reachable. (step 25)
   why: After the first drive the stage point beside the lever was still out of reach.
2. Move in from the right with open fingers and grip the rod.
   before: rx, ry: measured foot of the rod; grasp_z: halfway between foot and top (1.047). tg = (rx, ry, grasp_z); st = the same point 6 cm to the right (dy = -0.06). pitch 20, yaw 90 (hand pointing left, +y).
   code:
       m1 = robot.goto(st, pitch=pitch, yaw=yaw, grip='open')
       m2 = robot.goto(tg, pitch=pitch, yaw=yaw, speed=0.1)
       g = robot.gripper('close')
   after: Hand at (0.745, -0.216, 1.047), holding something about 0.9 cm wide. (step 140)
   why: A stage point 9 cm to the side was out of reach; 6 cm was reachable.
3. Tilt the lever toward the robot with two arcs.
   before: Rod held. pivot = (rx, ry, 1.009): foot of the rod, at the height of the red dot on the faucet. Negative angle about y moves the hand toward the robot (-x) and down.
   code:
       a1 = robot.arc(pivot, -60, axis='y', speed=0.08)
       a2 = robot.arc(pivot, -20, axis='y', speed=0.08)
   after: Hand at (0.711, -0.216, 1.027), roll -77, near a joint limit; faucet not yet on. The rod had turned or slid in the fingers. (step 243)
   why: A further arc of -35 was not reachable, -20 was.
4. Grip the tilted lever again with the hand back at roll 0.
   before: The lever had slipped out; hand at roll 0, about 5 cm to the right of the lever, fingers closed. Target: x 3.3 cm nearer the robot than the pivot, same y, 2.3 cm above it, where the tilted lever now is.
   code:
       g0 = robot.gripper('open')
       m1 = robot.goto((0.714, -0.217, 1.032), pitch=20, yaw=90, roll=0, speed=0.15)
       g1 = robot.gripper('close')
   after: Hand at (0.714, -0.220, 1.032), holding something about 3.1 cm wide. (step 500)
   why: The first grip ended near a joint limit, and pulling on by (-0.03, 0, -0.025) from there was blocked and lost the lever. Pressing down on the lever with the hand was blocked too.
5. Arc the lever further toward the robot about the same pivot.
   before: Lever held at roll 0; pivot as before, the foot of the lever.
   code:
       a1 = robot.arc(pivot, -50, axis='y', speed=0.12)
   after: Stopped 22 mm short at (0.709, -0.216, 1.019), roll -52, grip gap 1.7 cm; faucet not yet on. (step 545)
   why: A straight sideways pull right after an identical regrip, without this arc, had let the lever slip out.
6. Pull the held lever sideways to the right and slightly down.
   before: Hand still on the lever where the arc stopped. by: 6 cm to the right (-y), 1 cm down.
   code:
       m1 = robot.goto(by=(0.0, -0.06, -0.01), speed=0.15)
   after: Success 17 steps into this cell, during this pull; the next move (-x, -z) was not reached. (step 562)
   why: The arc had stopped short of its target without turning the faucet on.
