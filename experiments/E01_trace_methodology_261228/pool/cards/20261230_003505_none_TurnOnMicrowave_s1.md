### TurnOnMicrowave (97 steps)
Scene: The microwave's front faced the robot, with its keypad to the robot's right at about hand height; START was the bottom-right button, at (0.340, -0.341, 1.224). The base stood at (0, 0) heading 0 and could reach it without driving.
Key: The closed fingers pushed straight into START until the hand stalled at the panel, then the hand moved well away. The episode did not end at the press or at about 10 cm back, but during the further retreat towards 22 cm from the button.
1. Close the gripper and bring the hand level in front of the keypad.
   before: Hand at home (0.260, -0.003, 1.284), gripper open, base at (0, 0). Button measured from two camera views at (0.340, -0.341, 1.224). x 0.2: 14 cm in front of the button; y: the button's; z 1.26: about 3.5 cm above it; pitch, yaw, roll 0: pointing straight at the panel.
   code:
       robot.goto((0.2,-0.341,1.26),pitch=0,yaw=0,roll=0,grip='close')
   after: Hand at (0.203, -0.334, 1.254), gripper commanded closed; the wrist view was used to confirm the START label. (step 35)
2. Line the fingertips up just in front of the button.
   before: Hand about 14 cm in front of the panel. x 0.29: 5 cm in front of the button; y, z: the measured button.
   code:
       robot.goto((0.29,-0.341,1.225),pitch=0,yaw=0,roll=0)
   after: Hand at (0.287, -0.338, 1.224), level. (step 48)
3. Push slowly straight into the button.
   before: Closed fingertips 5 cm in front of the button. x 0.355: 1.5 cm beyond the measured button surface; y, z unchanged.
   code:
       m=robot.goto((0.355,-0.341,1.225),speed=0.08);print(m)
   after: Hand stopped at (0.329, -0.341, 1.225), 26 mm short of the target; episode still running. (step 76)
4. Pull straight back from the button.
   before: Fingertips stalled at the panel. x 0.24: 10 cm in front of the button; y, z unchanged.
   code:
       robot.goto((0.24,-0.341,1.225))
   after: Hand at (0.245, -0.340, 1.225); episode still running. (step 89)
5. Move the hand further back.
   before: Hand about 10 cm in front of the button. x 0.12: 22 cm in front of the button; y: the button's; z 1.26: about 3.5 cm above it.
   code:
       robot.goto((0.12,-0.341,1.26),roll=0)
   after: The environment reported SUCCESS during this move. (step 97)
   why: After the press and the retreat to about 10 cm, the episode had not ended.
