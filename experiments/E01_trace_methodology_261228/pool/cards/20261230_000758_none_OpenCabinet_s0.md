### OpenCabinet (748 steps)
Scene: Single-door upper cabinet straight ahead, hinged on its right (hinge about x 0.385, y -0.46), with a vertical handle near its left edge (x 0.355, y 0.05, z about 1.41 to 1.69). Another cabinet stands on the right, near the hinge side, where the opening door and hand go.
Key: Pulling the handle opened the door only to about 60°. The episode ended while the closed gripper, placed behind the door well inside its free edge, was sweeping around the hinge in short 8° moves, past 68° and heading for 76° (hand angle, not measured door angle).
1. Back the base away from the cabinet.
   before: Base at (0, 0) facing the cabinet, arm at home, door closed. -0.35: metres straight back, leaving the handle plane about 0.7 m ahead of the base.
   code:
       print(robot.drive(-0.35,0,0))
   after: Base at (-0.358, 0); handle and door edges could be measured in both views, and the handle was in reach. (step 28)
2. Grasp the handle from the front with a level hand.
   before: Gripper open. y 0.051: measured handle; z 1.54: a height on the handle; x 0.22: about 13 cm in front of it; x 0.358: the handle itself.
   code:
       print(robot.goto((0.22,0.051,1.54),pitch=0,yaw=0,roll=0,grip='open'))
       m=robot.goto((0.358,0.051,1.54),speed=0.12);print(m)
       g=robot.gripper('close');print(g)
   after: Gripper holding something about 1.9 cm wide. (step 116)
3. Pull the door open along an arc around its hinge.
   before: Handle held, door closed. H: hinge line from the measured right door edge (0.368, -0.463), x set slightly deeper, z at grasp height. 30, then a = 20, 15: degrees to add.
   code:
       H=(0.385,-0.46,1.54)
           m=robot.arc(H,30);print(m)
               m=robot.arc(H,a);print(m)
   after: Hand at (-0.084, -0.212), yaw 60, still holding; it stopped 38 mm short of the 64° target. (step 221)
4. Let go, get the hand clear of the door and bring the arm home.
   before: Door about 60° open, hand stalled on the handle. After opening, two retreat moves were blocked and left the hand at (-0.102, 0.029, 1.402); the last move goes 5 cm back, 3 cm left, 8 cm down from there.
   code:
       print(robot.gripper('open'))
       print(robot.goto(by=(-0.05,0.03,-0.08)))
       print(robot.home())
   after: Arm home; the door had swung partly shut, free edge measured at (-0.013, -0.047), about 41° open. (step 353)
   why: The pull stalled at about 60° without success.
5. Take the closed gripper around the free edge to the inner side of the door.
   before: Arm home, base at (-0.349, 0.004). First point: about 25 cm left of the free edge, below push height; second: up to z 1.52; third: 8 cm deeper than the edge in x and 5 cm to its left. Yaw -80 to -85 points the fingers right.
   code:
       print(robot.goto((-0.03,0.2,1.35),pitch=0,yaw=-80,roll=0,grip='close'))
       print(robot.goto((-0.03,0.18,1.52)))
       print(robot.goto((0.07,0.0,1.52),yaw=-85))
   after: Hand at (0.067, 0.006, 1.519), yaw -85, not blocked. (step 435)
6. Move deeper behind the door, towards the hinge, then sweep towards it.
   before: Hand near the free edge, now measured at (0.007, -0.033). First point: back off left; then x 0.15: about 14 cm deeper than the edge; y -0.07: 4 cm right of it. push_arc: hinge x, y at hand height, 60°.
   code:
       print(robot.goto((0.05,0.05,1.5),pitch=0,yaw=-90))
       print(robot.goto((0.15,-0.01,1.5),yaw=-95))
       m=robot.goto((0.15,-0.07,1.5),speed=0.1);print(m)
       p=robot.push_arc((0.385,-0.46,1.5),60,press=0.04);print(p);print(robot.state())
   after: Hand at (0.055, -0.123, 1.502), 0.47 m from the hinge. push_arc reported 0° and no contact. (step 708)
   why: From near the free edge, one push_arc met nothing and one long straight push (22 cm) was blocked.
7. Sweep the hand around the hinge in 8° moves, pushing the door open.
   before: Hand behind the door. r0, a0: its measured distance and angle around the hinge (0.385, -0.46), here 0.47 m and 44°; a starts at a0. q: next point on that circle, radius shrinking slightly; yaw turns 0.3° per degree.
   code:
           a+=8
           r=max(0.40,r0-0.002*(a-a0)); t=math.radians(a)
           q=(0.385-r*math.sin(t),-0.46+r*math.cos(t),1.5)
           try: m=robot.goto(q,pitch=0,yaw=-95-0.3*(a-a0))
   after: Moves to 52°, 60° and 68° all arrived (11 steps each); success came during the move to 76°. (step 748)
   why: The long straight push had jammed, and push_arc had stopped after 11 cm reporting no contact.
