### CloseFridge (798 steps)
Scene: A fridge with two French doors, both open roughly 90°, with free edges toward the robot at x≈0.27: right door at y≈-0.2 to -0.3, left door at y≈0.39 to 0.47. The door bottoms are at z≈0.83, above a drawer.
Key: The closed hand was placed outside each door and pushed inward, with the base supplying the long travel: the right door first, then the left. The episode ended while the base was driving forward and slightly right, with the hand sweeping the left door shut.
1. Back off, then put the closed hand outside the right door.
   before: Base at (0, 0), arm at home. The base goes to y -0.55, about 0.25 m outside the right door's outer face (y≈-0.30). Hand targets: first 0.3 m outside that face and 0.12 m in front of the free edge (x≈0.27), then 6 cm past the edge and about 0.18 m outside the face. z 1.15 is about 0.3 m above the door bottom.
   code:
       print(robot.drive(-0.45,0,0)); robot.look(tile=True)
       print(robot.drive(to=(-0.4,-0.55),heading=0))
       print(robot.goto((0.15,-0.6,1.15),pitch=10,yaw=45,grip='close'))
       print(robot.goto((0.33,-0.48,1.15),pitch=10,yaw=60))
   after: Base at (-0.399, -0.558), hand at (0.326, -0.488, 1.149), not yet touching the door. (step 134)
2. Push the right door part of the way around its hinge with the arm.
   before: Hand outside the right door. (0.67, -0.28): the estimated right hinge, at the fridge front in line with the door's outer face; 1.15: hand height; negative degrees: the closing direction.
   code:
       r=robot.push_arc((0.67,-0.28,1.15),-85);print(r)
       r=robot.push_arc((0.67,-0.28,1.15),-88);print(r)
   after: The first call met nothing and only brought the hand to (0.265, -0.388). The second went -44° and stopped with the elbow straight, hand at (0.422, -0.307, 1.141); the door was about half closed. (step 380)
   why: The first push started too far from the door, so it was repeated from where the hand had ended.
3. Move the base in front of the half-closed right door and drive forward with the hand held ahead.
   before: Hand at the half-closed door, base at (-0.40, -0.558). Base y -0.13 and hand y -0.04 lie to the free-edge side of the hinge (y -0.28); hand x 0.15 is about 0.57 m ahead of the base. 0.45 and 0.15: forward drives, the second until blocked.
   code:
       print(robot.goto((0.12,-0.45,1.15),pitch=5,yaw=0))
       print(robot.drive(to=(-0.42,-0.13),heading=0))
       print(robot.goto((0.15,-0.04,1.15),pitch=0,yaw=0))
       print(robot.drive(0.45,0,0))
       print(robot.drive(0.15,0,0)); print(robot.state().at)
   after: Both arm moves stopped short, but the hand was ahead of the base at y -0.108. The drives took it to x 0.607, where the base was blocked at x 0.054. (step 516)
   why: The arm push had stopped because the elbow came straight; driving the base gave the missing reach.
4. Back away, fold the arm, and put the closed hand outside the left door.
   before: Hand at the right door, base at (0.054, -0.123). Left door's free edge at x≈0.25, outer face at y≈0.47. Base y 0.72 is 0.25 m outside that face; the hand target is 7 cm past the edge and about 0.2 m outside the face, yawed -40° toward the door.
   code:
       print(robot.drive(-0.55,0,0))
       print(robot.home())
       print(robot.drive(to=(-0.25,0.72),heading=0))
       print(robot.goto((0.32,0.68,1.15),pitch=5,yaw=-40))
   after: Base at (-0.248, 0.729), hand at (0.322, 0.686, 1.168). (step 751)
5. Sweep the left door shut by driving the base, arm held still: mostly sideways first, then mostly forward.
   before: Hand outside the left door, about 0.57 m ahead of the base and 4 cm to its right. First target: base 0.42 m right and 0.10 m forward. Second: 0.25 m forward and 0.08 m right, which would carry the hand to about (0.67, 0.18), at the fridge front.
   code:
       print(robot.drive(to=(-0.15,0.30),heading=0));print(robot.state().at)
       print(robot.drive(to=(0.10,0.22),heading=0));print(robot.state().at)
   after: The first drive brought the hand to (0.422, 0.250, 1.168); success came during the second. (step 798)
