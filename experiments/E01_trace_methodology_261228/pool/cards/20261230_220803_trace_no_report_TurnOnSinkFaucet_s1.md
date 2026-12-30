### TurnOnSinkFaucet (598 steps)
Scene: A sink faucet at the back of the counter has a short lever on a hub (about x 0.855, y -0.125, z 0.985), starting nearly upright with its tip at about (0.879, -0.127, 1.059). The spout is close beside it, on the +y side. The robot faces the counter (heading 0), and -y is the side away from the faucet body.
Key: The episode ended while the closed fingers, placed on the faucet-body side of the lever, were sweeping outward in -y. Tilting the lever about 50° toward the robot had not ended it, and two gripped outward pulls slipped off after moving the tip only about 1 cm.
1. Drive the base in front of the counter, to the -y side of the lever.
   before: Lever tip measured at (0.879, -0.127, 1.059). The target is about 0.79 m short of the tip in x and 0.18 m to its -y side.
   code:
       print(robot.drive(to=(0.09,-0.305),heading=0))
   after: Base at (0.092, -0.313), heading 0. The lever is reachable at yaw 75 or 60, but the side approach at yaw 90 is not. (step 26)
2. Grip the lever from the -y side and arc it toward the robot.
   before: Lever nearly upright. First point: about 11 cm to the -y side of the lever; second: on the lever, about 2 cm below its tip. Arc centre: the estimated hub; axis y, -50°.
   code:
       m1=robot.goto((0.83,-0.24,1.05),pitch=20,yaw=75,grip='open');print(m1)
       m2=robot.goto((0.86,-0.13,1.04),pitch=20,yaw=75,speed=0.12);print(m2)
       g=robot.gripper('close');print(g)
       print(robot.arc((0.846,-0.124,0.985),-50,axis='y',speed=0.1))
   after: Hand at (0.814, -0.128, 1.029). The lever leans toward the robot; its tip was later measured at (0.779, -0.131, 1.043). No success: this only set the lever pose used below. (step 162)
3. Regrip the leaning lever and turn it outward (-y) about the hub's x axis.
   before: Hand at (0.796, -0.180, 1.023), gripper open, on the -y side of the lever. A: hand angles matched to the lever's lean. Goto point: on the lever between hub and tip. Arc centre: the hub.
   code:
       A=dict(pitch=2,yaw=66,roll=-50)
       m=robot.goto((0.798,-0.137,1.022),speed=0.15,**A);print(m)
       g=robot.gripper('close');print(g)
       try: print(robot.arc((0.855,-0.125,0.985),35,axis='x',speed=0.1))
   after: Hand at (0.798, -0.145, 1.018). A further straight pull in -y slipped off; the tip was then at (0.779, -0.144, 1.042), about 1 cm further out, with no success. (step 471)
   why: Further forward turning had slipped, and pushing down on the leaning lever was blocked, so the direction was changed to outward.
4. Move the closed fingers in from the front to the faucet-body side of the lever.
   before: Fingers closed and empty, hand in front of the lever at (0.677, -0.183, 1.112), pitch 21 yaw 25 roll -78. C: about those same angles. P: 2-3 cm beyond the tip in x, about 3 cm to its +y side, 1-2 cm below it.
   code:
       C=dict(pitch=22,yaw=25,roll=-78)
       P=(0.803,-0.110,1.028);Q=(0.803,-0.185,1.018)
       m=robot.goto(P,**C);print(m)
   after: Hand at (0.807, -0.112, 1.044), 17 mm short because joint 7 was at the end of its travel, but on the +y side of the tip. (step 585)
   why: Gripped pulls had slipped off the lever twice. An earlier entry at yaw 20, roll -90 was blocked and cost 62 steps, so the angles the hand had reached were kept.
5. Sweep the closed fingers outward in -y against the lever.
   before: Fingers on the faucet-body side of the lever; the check on y confirms this (-0.112, tip at -0.144). Q: 7.5 cm from P in -y, past the tip, and 1 cm lower.
   code:
       if m.at[1]>-0.125: print(robot.goto(Q,**C))
   after: The environment reported SUCCESS during this sweep. (step 598)
   why: Pushing from behind needs no grip, and both gripped pulls had slipped.
