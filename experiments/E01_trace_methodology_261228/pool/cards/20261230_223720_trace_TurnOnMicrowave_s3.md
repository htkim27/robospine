### TurnOnMicrowave (110 steps)
Scene: The microwave's keypad faced the robot (heading 0), with START just below digit 9, at about (0.337, -0.206, 1.185). From the starting base position, the arm could not reach the points 5 and 15 cm in front of the button with a level hand.
Key: The closed gripper pushed straight at START until it was stopped by contact, then backed straight out. Success did not come at the end of the press (step 95) but 15 steps into the retreat, so pressing alone was not enough: the hand also had to move back from the panel.
1. Back the base away from the microwave.
   before: Base at (0, 0) heading 0, hand at home (0.240, -0.008, 1.302), gripper half open. -0.20: metres backward, chosen because dry runs with targets shifted 0.20 m farther away were reachable.
   code:
       d = robot.drive(forward=-0.20)
   after: Base at (-0.208, 0.000), heading 0. (step 20)
   why: From the original base position, dry runs to 15 and 5 cm in front of the button were not reachable.
2. Close the gripper and bring the hand in front of the button.
   before: Base backed up. start_est: START at (0.337, -0.206, 1.185), extrapolated 1.15 key spacings below digit 9 from digits 3, 6 and 9 triangulated in two camera views. -0.10: 10 cm in front of it.
   code:
       m = robot.goto((float(start_est[0] - 0.10), float(start_est[1]), float(start_est[2])), pitch=0, yaw=0, roll=0, grip='close')
   after: Hand at (0.240, -0.208, 1.163), about 2 cm too low, with the wrist joint at its limit. (step 55)
3. Align at button height, close to the panel, with the hand pitched 10 degrees.
   before: Hand about 10 cm in front of the button and 2 cm too low. x 0.28: about 6 cm in front of the button; y, z: the button's.
   code:
       m1 = robot.goto((0.28, -0.206, 1.185), pitch=10, yaw=0, roll=0)
   after: Hand at (0.278, -0.209, 1.179), pitch 8, within 7 mm of target. (step 65)
   why: At pitch 0 the wrist joint hit its limit and the hand stopped 23 mm off target.
4. Press slowly straight in, aiming past the button surface.
   before: Hand about 6 cm in front of the button at its height, gripper closed. x 0.355: about 2 cm beyond the estimated button; y, z unchanged.
   code:
       m2 = robot.goto((0.355, -0.206, 1.185), pitch=10, yaw=0, roll=0, speed=0.08)
   after: Hand stopped at (0.320, -0.205, 1.190), 35 mm short; the base was pushed, a sign of contact. The wrist was also at its limit. No success yet. (step 95)
5. Pull the hand straight back from the panel.
   before: Hand pressed against the panel at x 0.320. x 0.15: about 19 cm in front of the button; y, z unchanged.
   code:
       m3 = robot.goto((0.15, -0.206, 1.185), pitch=10, yaw=0, roll=0)
   after: The episode ended in success during this move, 15 steps in. (step 110)
   why: The episode was still running when the press ended; success came only during the retreat.
