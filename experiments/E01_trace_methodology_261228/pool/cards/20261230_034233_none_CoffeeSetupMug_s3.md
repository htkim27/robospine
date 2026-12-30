### CoffeeSetupMug (248 steps)
Scene: A mug stood upright on the counter, handle pointing right (-y), just in front and to the left of a coffee machine. The machine's drip tray was about 2 cm above the counter, under an overhanging head.
Key: The mug was pinched by its left wall just below the rim, opposite the handle, carried upright over the tray, lowered and released. The episode did not end on release or during the two retreat moves, but 3 steps into the final homing move, with the hand already well away from the mug.
1. Back the base off and shift it slightly left.
   before: Base at (0, 0) heading 0, gripper empty, mug centre about 0.28 m ahead and 0.13 m left. -0.28: metres back; 0.1: metres left, roughly in line with the mug; 0: no turn.
   code:
       print(robot.drive(-0.28,0.1,0))
   after: Base at (-0.288, 0.104) heading 0; dry runs at the mug and tray now reachable at pitch 45 and 60. (step 25)
   why: From the start pose, every dry run at the mug was unreachable.
2. Put the half-open hand above the mug's left wall, tilted 60°.
   before: Hand empty at about (0.20, 0.13, 1.13). Rim centre measured at (0.281, 0.133), rim height 1.013, radius about 0.04. x: rim centre + 0.5 cm; y: left wall (centre + 3.7 cm); z: about 6 cm above the rim. Roll 0 makes the fingers close across that wall.
   code:
       print(robot.goto((0.286,0.170,1.07),pitch=60,yaw=0,roll=0,grip=0.5))
   after: Hand at (0.286, 0.167, 1.072), gripper half open, above the wall. (step 102)
3. Lower slowly over the wall, close, and lift 5 cm.
   before: Hand above the left wall. Same x, y; z 1.001: 1.2 cm below the rim, one finger inside the mug and one outside.
   code:
       mv=robot.goto((0.286,0.170,1.001),pitch=60,yaw=0,roll=0,speed=0.1);print(mv)
           g=robot.gripper('close');print(g)
               print(robot.goto(by=(0,0,0.05),speed=0.1)); print(robot.state())
   after: Holding the wall (0.8 cm wide), hand at (0.285, 0.170, 1.049). (step 144)
4. Carry the mug at constant height over the drip tray, via a waypoint.
   before: Mug held 5 cm above its pick height. Tray target (0.410, 0.078) measured. Final x, y: grasp point shifted by (+0.112, -0.055), putting the mug centre near (0.393, 0.078); first point: on the way there; z: lift height kept.
   code:
       print(robot.goto((0.33,0.115,1.052),speed=0.12))
       mv=robot.goto((0.398,0.115,1.052),speed=0.08);print(mv);print(robot.state())
   after: Hand at (0.396, 0.115, 1.053), still holding the mug, over the tray. (step 184)
5. Lower the mug slowly onto the tray and open the gripper partway.
   before: Mug held over the tray. x, y unchanged; z 1.026: pick height 1.001 + 2.5 cm, about the tray's height above the counter. 0.4: partial opening.
   code:
       mv=robot.goto((0.398,0.115,1.026),speed=0.05);print(mv)
       print(robot.gripper(0.4))
   after: Hand at (0.398, 0.115, 1.028), gripper open with a gap of about 2.8 cm; episode still running. (step 207)
6. Withdraw back along the hand's tilt, then farther back and up, then home.
   before: Fingers open on either side of the wall. First offset: 7 cm backwards along the 60° pointing direction; second: 15 cm back and 8 cm up.
   code:
       print(robot.goto(by=(-0.035,0,0.0606),speed=0.1))
       print(robot.goto(by=(-0.15,0,0.08)))
       print(robot.home())
   after: Hand reached (0.219, 0.115, 1.158) at step 245; success was reported during the homing move. (step 248)
