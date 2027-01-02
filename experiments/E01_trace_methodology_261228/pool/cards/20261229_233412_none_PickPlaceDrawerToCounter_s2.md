### PickPlaceDrawerToCounter (667 steps)
Scene: The drawer was already open, with the whisk lying in it (on z 0.66) at x 0.374, where straight-down and tilted reaches were blocked; the thinking puts the counter's front edge at about x 0.30. The free counter spot was at z 0.92, about 28 cm to the side of the whisk (lower y).
Key: A failed grasp left the whisk about 11 cm nearer the robot (x 0.374 to 0.262); after re-centring the base and re-measuring, a vertical grasp at the handle's yaw held it (2.9 cm wide). Success was reported not at release or at the 15 cm rise, but during the homing move that followed.
1. Drive back, then sideways toward the open drawer.
   before: Start of the episode, base near (0, 0), heading 0, hand at home. -0.20: 20 cm back; 0.35: sideways toward the drawer.
   code:
       print(robot.drive(-0.20, 0, 0))
       print(robot.drive(0, 0.35, 0))
   after: Base at (-0.208, 0.358); whisk measured at (0.374, 0.493, 0.680), on z 0.660, grip yaw 44°. (step 48)
2. Shift the whisk toward the robot with a poor grasp that slipped (not planned).
   before: Base unchanged, hand in front of the whisk at about (0.357, 0.511, 0.736). cx, cy: measured whisk centre; 0.670: 1 cm above the drawer floor; yaw 44: whisk grip yaw; roll 180: the same grip turned round.
   code:
       robot.gripper(0.8)
       m = robot.goto((cx, cy, 0.670), pitch=75, yaw=44, roll=0, speed=0.10)
       m = robot.goto((cx, cy, 0.670), pitch=75, yaw=44, roll=180, speed=0.10)
       g = robot.gripper('close')
       print("lift:", robot.goto((cx, cy, 0.78), pitch=75, yaw=44))
   after: Both reaches were blocked. The fingers closed on 0.8 cm at (0.276, 0.454, 0.692), then the whisk slipped out. It was next measured at x 0.262, 11 cm nearer the robot. (step 369)
   why: Not a deliberate pull. Earlier reaches at pitch 90, 50 and 60 had been blocked or stopped at joint limits before the whisk.
3. Raise the hand, drive in line with the whisk and measure it again.
   before: Hand low at (0.251, 0.443, 0.687), empty; base at (-0.208, 0.358). 0.05: a little forward; 0.13: sideways, to bring base y to whisk y.
   code:
       print("home:", robot.home())
       print("drive:", robot.drive(0.05, 0.13, 0))
       whisk = robot.measure('whisk')
   after: Homing was blocked, but the hand was up at z 0.943. Base at (-0.162, 0.490); whisk at (0.262, 0.486), on z 0.664, grip yaw 46°. (step 418)
   why: From the earlier base position the arm kept stopping at wrist and hand-twist limits.
4. Descend vertically and grasp the whisk.
   before: Base in line with the whisk, 42 cm behind it. cx, cy, yaw: from the new measurement; 0.82: 12 cm above the whisk top; on_z + 0.005: 5 mm above the drawer floor.
   code:
       m1 = robot.goto((cx, cy, 0.82), pitch=90, yaw=yaw, roll=0, grip=0.8)
       m2 = robot.goto((cx, cy, whisk.on_z + 0.005), pitch=90, yaw=yaw, roll=0, speed=0.10)
       g = robot.gripper('close')
   after: Hand at (0.260, 0.486, 0.671), holding something 2.9 cm wide. (step 502)
   why: The same vertical grasp was blocked while the whisk lay at x 0.374.
5. Lift, carry to the free counter spot and lower.
   before: Whisk held in the drawer. 1.05: 13 cm above the counter; 0.354, 0.217: free counter spot read from the wrist picture with to_world (z 0.922); 0.945: about 2 cm above the counter.
   code:
       print("lift:", robot.goto((cx, cy, 1.05), pitch=90, yaw=yaw, roll=0))
       print("over_counter:", robot.goto((0.354, 0.217, 1.05), pitch=90, yaw=yaw, roll=0))
       print("place:", robot.goto((0.354, 0.217, 0.945), pitch=90, yaw=yaw, roll=0, speed=0.10))
   after: The lift and carry moves were both blocked, ending at (0.131, 0.487, 0.972); the place move still reached (0.351, 0.219, 0.944). (step 623)
6. Open the gripper, rise straight up and send the arm home.
   before: Hand with the whisk 2 cm above the counter spot. 1.10: about 15 cm above the release height.
   code:
       print("release:", robot.gripper('open'))
       print("clear:", robot.goto((0.354, 0.217, 1.10), pitch=90, yaw=yaw, roll=0))
       print("home:", robot.home())
   after: Release ended at step 637 and the rise at step 655, both without success; the episode ended in success 12 steps into homing. (step 667)
