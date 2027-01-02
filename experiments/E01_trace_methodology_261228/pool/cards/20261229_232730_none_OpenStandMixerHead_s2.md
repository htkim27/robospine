### OpenStandMixerHead (213 steps)
Scene: Stand mixer on the counter, seen side-on: the head's nose points left (+y), the hinge is at the right end (-y), and the hinge axis runs along x (forward). The space to the left of the nose was free for the hand.
Key: The closed gripper went under the nose from its free end and pushed it up in a 65° arc about the hinge, without pressing any release button. Success was not reported at the end of the push (step 209), but 4 steps into the next move, which backed the hand away to the left and up.
1. Bring the closed gripper level to the left of the nose, pointing at the mixer.
   before: Hand at home, gripper open, base at (0, 0) heading 0. x 0.37: estimated centre line of the head; y 0.14: 10 cm outside the nose point (y 0.04); z 1.11: 4 cm below the nose point (z 1.15). yaw -90 points to -y, towards the hinge. The points were estimates, checked as marks in the right picture.
   code:
       m1 = robot.goto((0.37, 0.14, 1.11), pitch=0, yaw=-90, roll=0, grip='close')
   after: Hand at (0.384, 0.153, 1.107), 20 mm short of the target; this was close enough to go on. (step 52)
2. Slide the closed gripper in under the nose.
   before: Hand left of the nose at the height of its underside. Same x, z and angles; y 0.02: 2 cm past the nose point towards the hinge.
   code:
       m2 = robot.goto((0.37, 0.02, 1.11), pitch=0, yaw=-90, roll=0)
   after: Hand at (0.373, 0.039, 1.112), 19 mm short and near a joint limit; the push still worked from there. (step 73)
   why: In the first try this move sat behind `if m1.ok` and was skipped because the approach stopped 20 mm short; it was then sent without that check.
3. Push the head up in an arc about its hinge.
   before: Closed gripper under the nose. (0.37, -0.20, 1.06): estimated hinge point, 24 cm from the nose point towards -y and 9 cm below it; 65: degrees; axis 'x': the hinge line, with positive angle lifting a nose that points to +y.
   code:
       p = robot.push_arc((0.37, -0.20, 1.06), 65, axis='x')
   after: Hand went 67° to (0.379, -0.224, 1.366), and the head was seen nearly vertical. The hand's track turned about a line 9 cm from the given centre. Success not yet reported. (step 209)
4. Back the hand away from the raised head.
   before: Head up, hand still where the push ended. by = (0, 0.10, 0.05): 10 cm to +y, away from the hinge side, and 5 cm up.
   code:
       print(robot.goto(by=(0, 0.10, 0.05)))
   after: The episode ended in success 4 steps into this move; the homing after it was not needed. (step 213)
   why: The head looked fully open after the push, but the episode had not ended.
