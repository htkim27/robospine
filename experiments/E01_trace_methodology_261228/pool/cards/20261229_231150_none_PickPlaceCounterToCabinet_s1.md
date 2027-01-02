### PickPlaceCounterToCabinet (254 steps)
Scene: A dish brush (about 19 × 4 × 2 cm) lay flat on the counter within arm's reach. The target cabinet was above the counter, slightly to the right, with its doors already open; its shelf floor was at z about 1.48, and a carrot lay on the left, so the right part was used.
Key: The hand went in level at about 14 cm above the shelf floor; entry at 8 cm had been blocked. The brush was released inside, and success came only while the hand was backing out after the release, not at the opening itself.
1. Move the open hand above the brush, pointing down and turned to its grip yaw, then measure again from there.
   before: Hand at home, base at (0, 0), where it stays throughout. bx, by, bz: brush centre from the first measurement; +0.12: 12 cm above it.
   code:
       bx, by, bz = brush.center
       m1 = robot.goto((bx, by, bz + 0.12), pitch=90, yaw=brush.grip_yaw, grip='open')
       brush2 = robot.measure(brush)
   after: Hand at (0.410, -0.103, 1.067), yaw -39. The new centre is (0.393, -0.091), 2.5 cm from the first. (step 30)
   why: The first measurement came from one camera only, with a warning that the centre could be off.
2. Go down to the counter surface, close on the brush and lift it.
   before: Open hand above the brush. bx, by: re-measured centre; on_z: counter height (0.932); yaw -39: re-measured grip yaw; 0.12: lift in metres.
   code:
       bx, by, _ = brush2.center
       m_down = robot.goto((bx, by, brush2.on_z), pitch=90, yaw=-39)
       g = robot.gripper('close')
       m_up = robot.goto(by=(0, 0, 0.12))
   after: Grip holding, about 1.6 cm wide; hand at (0.392, -0.091, 1.046). (step 71)
3. Bring the brush in front of the cabinet with the hand level, pointing in and rolled 90°.
   before: Brush held above the counter. x 0.36: 26 cm short of the release point; y -0.20: free right part of the shelf; z 1.56: about 8 cm above the shelf floor; yaw 0: straight in.
   code:
       m1 = robot.goto((0.36, -0.20, 1.56), pitch=0, yaw=0, roll=90)
   after: Hand at (0.361, -0.198, 1.551), level, in front of the cabinet. (step 119)
4. Raise the hand to 14 cm above the shelf floor, then go straight in.
   before: Brush held; hand at (0.444, -0.183, 1.521) after a blocked entry. x 0.44: about where the hand was; x 0.62: release point, 16 cm short of the shelf's back corner (0.783); z 1.62: 14 cm above the shelf floor.
   code:
       m1 = robot.goto((0.44, -0.20, 1.62), pitch=0, yaw=0, roll=90)
       m2 = robot.goto((0.62, -0.20, 1.62), pitch=0, yaw=0, roll=90)
   after: Hand inside at (0.617, -0.202, 1.620), not blocked. (step 197)
   why: The same entry at z 1.56 was blocked: the arm pressed on something and was pulled back. 6 cm higher it went through.
5. Lower the brush and open the gripper.
   before: Hand inside at the release point. z 1.56: about 8 cm above the shelf floor.
   code:
       m3 = robot.goto((0.62, -0.20, 1.56), pitch=0, yaw=0, roll=90)
       g = robot.gripper('open')
   after: Lowering stopped 22 mm short, at z 1.580; the gripper was opened there anyway. The episode was still running. (step 232)
6. Back the empty hand straight out of the cabinet.
   before: Gripper open inside. x 0.36: in front of the cabinet, as on the approach; z 1.62: the entry height.
   code:
       m4 = robot.goto((0.36, -0.20, 1.62), pitch=0, yaw=0, roll=90)
   after: The episode ended in success during this move, 22 steps after the gripper had opened. (step 254)
