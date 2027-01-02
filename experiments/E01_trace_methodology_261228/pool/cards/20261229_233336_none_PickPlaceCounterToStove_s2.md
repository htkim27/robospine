### PickPlaceCounterToStove (318 steps)
Scene: A carrot lay on a plate on the counter, to the right of a pan on the stove; at the start only the right camera saw the carrot. Something not identified in the results blocked the raised arm around the pan.
Key: The carrot was held lightly and released low over the pan centre, but the episode did not end then: it ended 130 steps later, during the call that drove the base straight back. Arm-only retreats had been blocked, so backing the base away to take the hand off the pan appears to have been the deciding move.
1. Drive the base sideways to the right, then measure carrot and pan.
   before: Base at its start pose (0, 0), heading 0, hand empty. -0.35: metres sideways (negative y = right), which puts the base between carrot (y -0.554) and pan (y -0.140).
   code:
       d = robot.drive(0, -0.35, 0)
       carrot = robot.measure('carrot')
       pan = robot.measure('pan')
   after: Base at (0, -0.358). Carrot measured at (0.292, -0.554), top 0.969, on z 0.939; pan at (0.652, -0.140), top 0.977. (step 28)
   why: From the start pose the carrot was outlined only in the right camera and had no depth, so measuring it failed.
2. Go above the carrot with the hand pointing down, descend and grip lightly.
   before: Base between carrot and pan, hand empty. cx, cy: measured carrot centre; carrot.top + 0.10: 10 cm above its top; carrot.on_z: height of the surface under it; grip_yaw: measured grasp angle (-84°).
   code:
       m1 = robot.goto((cx, cy, carrot.top + 0.10), pitch=90, yaw=carrot.grip_yaw, grip=0.8)
       m2 = robot.goto((cx, cy, carrot.on_z), pitch=90, yaw=carrot.grip_yaw)
       g = robot.gripper('light')
   after: Hand at (0.291, -0.553, 0.944), holding the carrot. (step 92)
3. Lift the carrot and carry it to the pan.
   before: Carrot held at the plate. 0.15: 15 cm straight up; px, py: measured pan centre; pan.top + 0.15: 15 cm above the pan's top.
   code:
       m3 = robot.goto(by=(0, 0, 0.15))
       m4 = robot.goto((px, py, pan.top + 0.15), pitch=90, yaw=carrot.grip_yaw)
   after: The carry was blocked 75 mm short, at (0.604, -0.182, 1.090), pressing on something; the next, lower move still got through. (step 165)
4. Lower to just above the pan centre and open the gripper.
   before: Hand with carrot near the pan, slightly short of its centre. px, py: pan centre; pan.top + 0.04: 4 cm above the pan's top.
   code:
       m5 = robot.goto((px, py, pan.top + 0.04), pitch=90, yaw=carrot.grip_yaw)
       g2 = robot.gripper('open')
   after: Hand at (0.647, -0.142, 1.019), gripper open; episode still running. (step 188)
5. Drive the base straight back to draw the hand away from the pan.
   before: Carrot released, gripper open, arm still blocked 416 mm from home; base at about (0, -0.358). -0.25: metres backwards.
   code:
       d = robot.drive(-0.25, 0, 0)
   after: Success was reported during this call, before the drive returned a result. (step 318)
   why: After the release, lifting 12 cm, homing twice and pulling the hand back 25 cm were all blocked, costing 120 steps without ending the episode.
