### PickPlaceDrawerToCounter (415 steps)
Scene: An open drawer under the counter held the spoon flat at z 0.692, pointing into the drawer (yaw about -22°). Its far part lay beyond the counter's front edge (x about 0.33, top z 0.905), and the free counter behind the edge had a sponge on it.
Key: Backing the base while the hand was still down in the drawer left the drawer about 16 cm further open, with the spoon clear of the counter edge for a top grasp at its middle. Success did not come on release or after the 12 cm lift, but only while the arm was moving home, away from the released spoon.
1. Lower the hand into the drawer and drive the base back with the hand still in it.
   before: Base at (0, 0), hand empty. x, y: near the spoon's near end (0.269, 0.237); z 0.98: above the counter; z 0.80: about 11 cm above the drawer bottom. -0.25: metres backwards.
   code:
       print(robot.goto((0.235,0.24,0.98),pitch=78,yaw=-22,roll=0,grip=0.6))
       print(robot.goto((0.265,0.236,0.80)))
       print(robot.drive(-0.25,0.0,0))
   after: Base at x -0.257. The drawer was found about 16 cm further open, the spoon now spanning x 0.10 to 0.25, in front of the counter edge. (step 94)
   why: The drive was meant to give the arm room: the elbow was fully bent, the hand stopped 40 mm short, and a lift before the drive was blocked. The drawer's opening was not planned.
2. Lift the hand out, back the base further, and hover open above the spoon.
   before: Hand at (0.260, 0.237, 0.803) in the drawer, base at x -0.257. First line: same x, y, raised above the counter. 0.15, 0.215, 0.86: near the spoon's re-measured middle, 17 cm above it.
   code:
       print(robot.goto((0.26,0.237,1.0),pitch=80,yaw=-22,roll=0))
       print(robot.drive(-0.12,0.0,0))
       m=robot.goto((0.15,0.215,0.86),pitch=88,yaw=-22,roll=0,grip=0.6);print(m)
   after: Base at x -0.383, hand at (0.149, 0.216, 0.866), whole spoon in the wrist picture. (step 195)
   why: The spoon was now closer to the robot, and the arm had already failed on a target too close in.
3. Grasp the spoon at its middle from above and lift it.
   before: Hand open above the spoon. P: x, y of three wrist-picture points along the spoon (far, middle, near), put on plane z 0.695; g: the middle one, (0.1805, 0.2148); yaw: the spoon's direction, -21.6°. z 0.76: 7 cm above it; 0.692: the drawer-bottom height.
   code:
       d=P[0]-P[2];yaw=math.degrees(math.atan2(d[1],d[0]));g=P[1];print(yaw,g)
       print(robot.goto((g[0],g[1],0.76),pitch=88,yaw=yaw,roll=0))
       print(robot.goto((g[0],g[1],0.692),speed=0.12))
       G=robot.gripper('close');print(G)
       if G.holding: print(robot.goto(by=(0,0,0.1)))
   after: Holding (1.5 cm), hand at (0.179, 0.214, 0.786). (step 247)
4. Raise the spoon above the counter, then drive forward.
   before: Spoon held in the drawer, base at x -0.383. z 1.05: about 15 cm above the counter top; x, y almost unchanged. 0.12: metres forward.
   code:
       print(robot.goto((0.20,0.215,1.05)))
           print(robot.drive(0.12,0,0))
   after: Hand rose to z 1.043; base at x -0.257, spoon still held. (step 290)
   why: From x -0.383 the counter target was 8.3 cm out of reach.
5. Drive a little closer and bring the spoon over the counter, then down.
   before: Base at x -0.257, spoon held high. The chosen x, y, p were 0.46, 0.24, 88: about 13 cm behind the counter edge, hand pointing down. z 1.02 and 0.92: 11 cm and 1.5 cm above the counter top.
   code:
       print(robot.drive(0.07,0,0))
               print(robot.goto((x,y,1.02),pitch=p));print(robot.goto((x,y,0.92),pitch=p,speed=0.12));break
   after: Base at x -0.182, hand at (0.460, 0.241, 0.929), still holding. (step 335)
   why: At base x -0.257 a target at x 0.47 was refused because the arm would be almost straight.
6. Shift the spoon sideways, lower it onto the counter and open the gripper.
   before: Spoon held low over the counter, its tip almost touching the sponge. y 0.30: 6 cm to the left, away from the sponge; z 0.95, then 0.918: about 1 cm above the counter top.
   code:
       print(robot.goto((0.455,0.30,0.95)))
       print(robot.goto((0.455,0.30,0.918),speed=0.1))
       print(robot.gripper('open'))
   after: Hand stopped at z 0.929, 12 mm short of the target; gripper fully open. Episode not yet ended. (step 375)
   why: To keep the spoon clear of the sponge.
7. Lift the open hand straight up and send the arm home.
   before: Gripper open at (0.457, 0.302, 0.929), spoon released. 0.12: metres straight up.
   code:
       print(robot.goto(by=(0,0,0.12)))
       print(robot.home())
   after: The lift ended at z 1.042 (step 390) without success; the episode ended in SUCCESS 25 steps into the move home. (step 415)
