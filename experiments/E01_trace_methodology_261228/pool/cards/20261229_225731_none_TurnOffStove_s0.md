### TurnOffStove (384 steps)
Scene: The burner knob is on an upright stove front facing the robot, at about (0.219, 0.365, 0.854). It was the leftmost knob, with its bar off the vertical while the others stood vertical.
Key: With the hand level (pitch 0) and pointing straight at the knob, the fingers closed on it at roll 90, and the roll was then increased in place. The episode ended during the move to roll 180, after the hand had reached roll 126; an earlier turn with the hand at pitch 60 was blocked.
1. Park the base square to the knob, well back from it.
   before: Base at (-0.115, 0.365), heading 0, arm not yet at the knob. 0.365 is the knob's y; -0.35 is about 0.57 m short of the knob's x (0.219).
   code:
       print(robot.drive(to=(-0.35, 0.365), heading=0))
   after: Base at (-0.358, 0.365), heading 0. It stayed there to the end. (step 69)
   why: From about 0.33 m short of the knob, dry runs at pitch 0 to 45 were all unreachable.
2. Open the hand and bring it back to a tilted pose in front of and above the knob.
   before: Fingers on the knob after a failed turn at pitch 60, hand at (0.213, 0.352, 0.850). The target is 9 cm before the knob in x, at the knob's y, about 5 cm above it.
   code:
       print(robot.gripper('open'))
       print(robot.goto((0.13, 0.365, 0.90), pitch=60, yaw=0, roll=0))
   after: Hand free at (0.123, 0.377, 0.888), pitch 58. Dry runs to the knob at pitch 0 were now reachable with roll 0, 90 and 180. (step 259)
   why: At pitch 60 the turn was blocked: roll reached only 4 of 45 and 10 of 90 degrees. Level poses had been unreachable from this same base before the arm moved to the knob.
3. Level the hand and move it onto the knob with roll 90.
   before: Hand tilted in front of the knob. x, y, z: the measured knob centre; the first target is 7 cm before it in x.
   code:
       x, y, z = 0.219, 0.365, 0.854
       print("Approach:", robot.goto((x - 0.07, y, z), pitch=0, yaw=0, roll=90, grip='open'))
       print("Grasp:", robot.goto((x, y, z), pitch=0, yaw=0, roll=90))
   after: The first move was blocked at (0.162, 0.373, 0.923), pitch 52. The second brought the hand level to (0.214, 0.338, 0.851), roll 88, 27 mm off target, mostly in y. (step 308)
   why: The turn with the hand tilted at pitch 60 had been blocked.
4. Close the fingers on the knob.
   before: Hand level at the knob, roll 88, fingers open.
   code:
       g = robot.gripper('close')
   after: Holding something about 3.1 cm wide. (step 319)
5. Turn the knob by increasing the roll in place, slowly.
   before: Knob held at roll 88. x, y, z stay at the knob centre; the rolls are 45, 90 and 110 degrees beyond the grasp roll of 90.
   code:
           for r in [135, 180, 200]:
               print(f"Turning to roll={r}:", robot.goto((x, y, z), pitch=0, yaw=0, roll=r, speed=0.1))
   after: The first move reached roll 126 and was reported blocked at a joint limit, the finger gap going from 3.1 to 2.6 cm. Success came during the next move, to roll 180. (step 384)
