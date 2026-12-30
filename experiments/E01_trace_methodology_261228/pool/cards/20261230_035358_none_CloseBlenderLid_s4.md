### CloseBlenderLid (487 steps)
Scene: A square lid (about 10 cm) with a central square knob lay flat on the surface at z about 0.92-0.94, right of an open, tall blender jar with its rim at z about 1.365. Both were in reach without driving the base (at the origin, heading 0).
Key: The lid was held level by its knob, centred over the measured rim and lowered slowly until the hand stopped descending, then released. The episode did not end at release or during the 7 cm rise, but 17 steps into the next move, as the empty hand retreated sideways and back from the jar.
1. Grasp the lid's knob from straight above.
   before: Hand empty and open, pointing down, base at the origin. x, y 0.329, -0.174: knob centre from the wrist picture; z 1.08: about 11 cm above the knob top (0.971); z 0.959: about 1 cm below the knob top.
   code:
       print(robot.goto((0.329,-0.174,1.08)))
       print(robot.goto((0.329,-0.174,0.959),speed=0.1))
       g=robot.gripper('close');print(g)
   after: Hand at z 0.962, holding the knob, grip width 6.4 cm. (step 211)
2. Lift the lid, pull it back, raise it above the rim, swing it across, then move forward over the jar.
   before: Lid held at the knob. x 0.18-0.2: about 15 cm nearer the base than the jar centre; z 1.45-1.47: 8-10 cm above the rim (1.365); 0.347, 0.067: jar rim centre, worked out from two wrist-camera views 7 cm apart in y.
   code:
           print(robot.goto(by=(0,0,0.12),speed=0.12))
       for p in [(0.2,-0.18,1.2),(0.18,-0.17,1.46),(0.2,0.067,1.47),(0.347,0.067,1.445)]:
           m=robot.goto(p,speed=0.2);print(m)
       m=robot.goto((0.347,0.067,1.43),speed=0.05);print(m)
   after: Lid still held (6.4 cm), hand level at (0.348, 0.067, 1.428), above the jar. (step 375)
3. Lower the lid slowly in 1 cm steps until the hand stops following.
   before: Lid held over the rim centre, hand at z 1.428. z list: hand heights from 4.5 cm above the rim down to about rim height; the loop stops when the hand stays over 6 mm above its target.
   code:
       for z in (1.41,1.40,1.39,1.38,1.37):
           m=robot.goto((0.347,0.067,z),speed=0.04);print(m)
           if not m.ok or m.at[2]-z>0.006: break
   after: Hand stopped at z 1.388 with 1.38 commanded; it had been at 1.389 the step before, so the lid was resting on the jar. (step 418)
4. Open the gripper and rise slowly off the knob.
   before: Lid resting on the rim, hand at (0.348, 0.067, 1.388). x 0.335: about 1 cm back from the jar centre; z 1.46: about 7 cm above the release height.
   code:
       print(robot.gripper('open'))
       print(robot.goto((0.335,0.067,1.46),speed=0.1))
   after: Fingers opened only to 6.5 cm, holding nothing; hand at (0.336, 0.067, 1.459). Episode still running. (step 470)
5. Move the empty hand away from the jar.
   before: Hand empty, 7 cm above the release height. 0.18, -0.1: about 16 cm back and 17 cm sideways from the jar centre, at about the same height.
   code:
       print(robot.goto((0.18,-0.1,1.45)))
   after: The environment reported SUCCESS during this move. (step 487)
