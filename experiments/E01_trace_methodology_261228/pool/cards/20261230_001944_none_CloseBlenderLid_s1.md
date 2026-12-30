### CloseBlenderLid (370 steps)
Scene: The square black lid lay on the counter in front of the robot, with a grey knob on top (knob top z 0.970). The open blender jar stood about 28 cm to the left, its square rim at about z 1.368 and nearly aligned with the robot, all within reach without driving the base.
Key: The lid was held by its knob, centred over the fitted rim centre, lowered to just above the rim and released. The episode did not end at release or after the 5 cm retreat, but only while the open hand was moving back and sideways away from the blender: clear the hand after placing.
1. Grip the lid by its knob from above.
   before: Open hand (0.9) hovering over the lid at z 1.09, pitch 90; base at its start pose. kx, ky: knob centre, from its wrist-camera pixel projected onto the knob-top height 0.970. 1.0: 3 cm above the knob top; 0.956: 1.4 cm below it.
   code:
       try: kx,ky=k.xyz[:2]
       print(robot.goto((kx,ky,1.0),pitch=90,yaw=0,speed=.15))
       m=robot.goto((kx,ky,0.956),pitch=90,yaw=0,speed=.08);print(m)
       g=robot.gripper('close');print(g)
   after: Holding, 6.4 cm wide, hand at (0.328, -0.105, 0.960). (step 87)
2. Lift the lid, then raise it above rim height while still to the side of the jar.
   before: Lid held at the counter. x 0.25: about 7 cm nearer the robot than the lid; y -0.09/-0.07: still on the lid's side, about 25 cm from the jar centre; z 1.44: about 7 cm above the rim (1.368).
   code:
           print(robot.goto(by=(0,0,0.1)))
       print(robot.goto((0.25,-0.09,1.25),pitch=90,yaw=0))
       print(robot.goto((0.25,-0.07,1.44),pitch=90,yaw=1))
   after: Lid held at (0.252, -0.071, 1.431), clear of the jar. (step 159)
   why: A dry run over the jar at z 1.50 was out of reach (arm almost straight); 1.45 was reachable.
3. Carry the lid over the jar and correct the remaining position error.
   before: Lid held beside the jar above rim height. rim: jar rim centre (0.3045, 0.1758), fitted to rim edge pixels in the left and right cameras; yaw 1: the rim's fitted yaw in degrees; 1.445: about 8 cm above the rim. servo is the record's helper: it repeats goto, adding the measured error, until within 3 mm.
   code:
       T=(rim[0]-.001,rim[1])
       servo((*T,1.445),n=3)
   after: Hand at (0.304, 0.177, 1.446), lid lined up over the jar. (step 231)
   why: The first move stopped 5 mm low; the second corrected it.
4. Lower the lid slowly onto the jar.
   before: Lid centred above the jar. T: rim centre; 1.415 and 1.392: grasp heights about 4.7 and 2.4 cm above the rim (the lid hangs below the grasp point); +.002: small y correction.
   code:
       servo((*T,1.415),n=2,speed=.06)
       m=robot.goto((T[0],T[1]+.002,1.392),pitch=90,yaw=1,speed=.04);print(m)
   after: Hand at (0.304, 0.178, 1.389), lid still held. (step 275)
5. Release the lid and lift the hand straight up.
   before: Lid at the rim, hand on its knob. 0.05: retreat of 5 cm upward.
   code:
       print(robot.gripper('open'))
       print(robot.goto(by=(0,0,0.05),speed=.1))
   after: Gripper open, hand at (0.304, 0.177, 1.440) above the jar; episode still running. (step 309)
6. Move the open hand away from the blender, back and to the right.
   before: After a blocked home(), the hand was beside the blender at (0.266, 0.096, 1.408), pitch -24. d: offsets toward the robot (-x) and away from the jar (-y); the first reachable one was used, 8 cm back and 12 cm right.
   code:
       for d in [(-.08,-.12,0.0),(-.05,-.1,0),(0,-.15,0),(-.08,0,0.0)]:
           m=robot.goto(by=d,dry_run=True);print(d,m)
           if m.ok:
               print(robot.goto(by=d));break
   after: The environment reported SUCCESS during this move. (step 370)
   why: home() straight from above the jar pressed on something and stopped beside the blender, with the episode still running.
