### OpenCabinet (547 steps)
Scene: A wall cabinet with two doors, each about 0.45 m wide, hinged at the outer edges, with vertical bar handles side by side near the middle (about 8 cm apart, x about 0.33-0.35, z about 1.45-1.68). The robot starts facing it, and the floor in front was free enough for the base to swing round each hinge.
Key: Each door was gripped by its handle and swung round its hinge, first with the arm (to about 65°), then by turning the base about the same hinge. The episode ended during the base turn on the right door, begun at about 65° with the handle held, while the left door had been left at about 85°.
1. Back the base away from the cabinet and grip the left door's handle.
   before: Base at (0, 0) heading 0, arm home, doors closed. Drive target: about 0.7 m back from the handles, y close to the left handle's. Handle measured at (0.33 to 0.355, -0.036), z 1.45 to 1.68; 1.53 is a height on the bar. First goto: 10 cm in front of the bar, gripper part open (0.6) because the other handle is 8 cm away; second: at the bar.
   code:
       print(robot.drive(to=(-0.35,-0.03),heading=0))
       print(robot.goto((0.24,-0.033,1.53),pitch=0,yaw=0,grip=0.6))
       print(robot.goto((0.342,-0.036,1.53),pitch=0,yaw=0))
       g=robot.gripper('close');print(g)
   after: Hand at (0.337, -0.037, 1.528), holding something about 2.0 cm wide; base at (-0.358, -0.031). (step 89)
2. Swing the left door open with the arm, in two arcs round its hinge.
   before: Handle held, door closed, base still. H: the left hinge, from the door's measured outer edge (0.361, 0.370), x set slightly deeper. Negative angles open this door. The second arc takes the first angle of -60, -55, -45, -35 whose dry run is reachable; that was -35.
   code:
       H=(0.375,0.37,1.5)
       try: print(robot.arc(H,-30))
       try: print(robot.arc(H,a))
   after: Hand at (-0.004, 0.214, 1.523) yaw -63, still holding the handle; door open about 65°. (step 175)
   why: After the first 30°, further arcs of 45° or more were out of the arm's reach from this base position.
3. Open the left door further by turning the base round the hinge.
   before: Handle held at yaw -63, base at (-0.357, -0.031) heading 0. H[:2]: the hinge's x, y; -30: the opening direction, aiming for about 90°.
   code:
       try: print(robot.drive(turn=-30,about=H[:2]))
   after: Base at (-0.460, 0.397) heading -30. The handle slipped out on the way, but the door's free edge was measured at (-0.080, 0.336), about 85° open. (step 207)
   why: The arm alone could not reach much beyond this angle.
4. Take the hand clear of the open door, back off, home the arm and drive in front of the right handle.
   before: Hand empty at (-0.030, 0.458) beside the open left door. by: 8 cm away from the door in +y. First drive: about 0.27 m back; then x -0.60 to move sideways clear of the door, then x -0.36, with y -0.12 the right handle's y.
   code:
       print(robot.goto(by=(-0.02,0.08,0)))
       print(robot.drive(to=(-0.72,0.42)))
       print(robot.home())
       print(robot.drive(to=(-0.60,-0.12),heading=0))
       print(robot.drive(to=(-0.36,-0.12),heading=0))
   after: Base at (-0.352, -0.120) heading 0, arm home, left door still open. (step 376)
5. Grip the right door's handle.
   before: Right handle measured at (0.332, -0.115, 1.458). First goto: about 10 cm in front of the bar, gripper part open; second: at the bar, at the same height as on the left door.
   code:
       print(robot.goto((0.23,-0.117,1.535),pitch=0,yaw=0,grip=0.6))
       print(robot.goto((0.345,-0.117,1.535),pitch=0,yaw=0))
       g=robot.gripper('close');print(g)
   after: Hand at (0.340, -0.119, 1.534), holding something about 2.0 cm wide. (step 437)
6. Swing the right door open with the arm, in two arcs round its hinge.
   before: Handle held, door closed. H2: the right hinge, from the door's measured outer edge (0.363, -0.519), x set slightly deeper. Positive angles open this door. a: the first of 40, 35, 30, 25 whose dry run is reachable; that was 40.
   code:
       H2=(0.375,-0.52,1.5)
       print(robot.arc(H2,30))
       print(a,robot.arc(H2,a));break
   after: Hand at (-0.018, -0.380, 1.530) yaw 65, stopped 5° short of the target but still holding; door open about 65°. (step 533)
7. Open the right door further by turning the base round its hinge.
   before: Handle held at yaw 65, base at (-0.351, -0.119) heading 0. H2[:2]: the hinge's x, y; 27: the opening direction, aiming for about 90°.
   code:
       try: print(robot.drive(turn=27,about=H2[:2]))
   after: The environment reported success during this turn; the final door angle was not measured. (step 547)
   why: The arm's last arc had stalled short of its target, with a note to drive the base.
