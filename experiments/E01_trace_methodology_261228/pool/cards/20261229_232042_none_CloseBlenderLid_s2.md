### CloseBlenderLid (231 steps)
Scene: The lid lay on the counter, knob up, about 26 cm to the +y side of the blender pitcher. The pitcher's open rim was about 33 cm higher than the knob, and both were within arm's reach without moving the base.
Key: The lid was held by its knob from above, carried over the rim, lowered slowly until the hand stopped against resistance, and released. Success did not come on opening the gripper, but 18 steps later, while the open hand was rising straight up off the lid.
1. Move the open hand sideways away from the pitcher and up, then to 10 cm above the lid knob.
   before: Hand stopped at (0.258, 0.018, 1.295), tilted, after a blocked move; base never moved. by: 12 cm in +y (from pitcher towards lid) and 5 cm up. lk: knob x, y, z (0.204, 0.143, 0.991), from the same point marked in the left and right pictures.
   code:
       m1 = robot.goto(by=(0, 0.12, 0.05), grip='open')
           m2 = robot.goto(lk + [0, 0, 0.10], pitch=90, yaw=0)
   after: Open hand pointing straight down at (0.203, 0.141, 1.095), above the knob. (step 51)
   why: The direct move from the start pose to above the knob was blocked: the hand pressed on something near the pitcher, 245 mm short.
2. Lower onto the knob and close the gripper.
   before: Open hand 10 cm above the knob. Target: knob x, y, and 1.5 cm below the measured knob height.
   code:
       m_down = robot.goto([lk[0], lk[1], lk[2] - 0.015], pitch=90, yaw=0)
       g = robot.gripper('close')
   after: Hand stopped at z 0.989, 13 mm short of the target, but the grip closed on something about 5.4 cm wide and reported holding. (step 83)
3. Lift the lid straight up to above rim height.
   before: Lid held by the knob at the counter. 1.44: 12 cm above the measured rim height (1.320).
   code:
           m_up = robot.goto([lk[0], lk[1], 1.44], pitch=90, yaw=0)
   after: Hand at (0.206, 0.143, 1.430) with the lid. (step 126)
4. Carry the lid level to above the centre of the rim.
   before: Lid held at z 1.43 over its pick-up spot. rc: rim centre x, y, z (0.225, -0.119, 1.320), from the same point marked in the left and right pictures; 1.44: 12 cm above it.
   code:
       m1 = robot.goto([rc[0], rc[1], 1.44], pitch=90, yaw=0)
   after: Hand at (0.224, -0.113, 1.437), above the pitcher, same yaw as at the grasp. (step 153)
5. Lower the lid slowly onto the rim and open the gripper.
   before: Lid held about 12 cm above the rim centre. Target: hand 3 cm above the measured rim height; speed 0.05 for a slow descent.
   code:
           m2 = robot.goto([rc[0], rc[1], rc[2] + 0.03], pitch=90, yaw=0, speed=0.05)
           g = robot.gripper('open')
   after: Hand stopped at (0.225, -0.118, 1.364), 14 mm short of the target; the gripper then opened to 7.2 cm, holding nothing. Episode still running. (step 213)
6. Raise the open hand straight up off the lid.
   before: Open hand around the knob at z 1.364, lid released on the pitcher. 1.48: 16 cm above the measured rim height, same x, y.
   code:
           m3 = robot.goto([rc[0], rc[1], 1.48], pitch=90, yaw=0)
   after: Success was reported during this lift, before it finished; no sideways move was needed. (step 231)
