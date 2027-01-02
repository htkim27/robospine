### SlideDishwasherRack (257 steps)
Scene: The top rack was reachable from the start position, its front top wire running sideways about 0.51 m long (y -0.15 to -0.67) at x 0.36, z 0.72. The counter edge above was at about x 0.35, z 0.91, so it overhung the wire until the rack had been pulled out a little.
Key: Closed fingers, pointing steeply down just behind the rack's front top wire, hooked it and pulled straight back; the episode ended 7 steps into that pull. An earlier pinch-and-pull had already brought the wire about 8 cm out before it slipped from the fingers.
1. Pinch the rack's front top wire, fingers one above and one below it.
   before: Base at its start (0, 0), never moved; hand in front of the rack at (0.08, -0.39, 0.98). T: a point on the measured wire, y -0.46 being near its middle (-0.41). d: approach direction, forward and 30° down; start 12 cm short of T, end 1.2 cm past it.
   code:
       d=np.array([math.cos(math.radians(30)),0,-.5])
       T=np.array([.366,-.46,.717])
       print(robot.goto(T-d*.12,pitch=30,yaw=0,roll=90,grip=.7))
       m=robot.goto(T+d*.012,speed=.12);print(m)
       g=robot.gripper('close');print(g)
   after: Hand at (0.375, -0.459, 0.714), holding something about 1.3 cm wide. (step 127)
2. Pull straight back toward the robot in 10 cm stages.
   before: Wire pinched at x about 0.37. -.1 in x: 10 cm outward along the rack's travel.
   code:
       for i in range(5):
         try: m=robot.goto(by=(-.1,0,0),speed=.15)
         except Exception as e: print(e);break
         if not m.ok or not robot.state().holding: break
   after: The wire slipped out during the second stage, with the hand at x 0.207. The rack was partly out: wire later measured at x 0.28, z about 0.717. (step 170)
3. Lift the hand clear, close the fingers and measure the wire again.
   before: Hand at (0.207, -0.452, 0.728), wire lost. Target: about 16 cm in front of the wire and 20 cm above it, looking down at it.
   code:
       print(robot.goto((0.12,-.44,.92),pitch=50,yaw=0,roll=0,grip=0.0))
   after: Hand at (0.121, -0.439, 0.916), fingers closed; wire measured at x 0.28. (step 208)
   why: The pinched wire had slipped out, so the method changed to hooking.
4. Lower the closed fingers just behind the wire.
   before: Wire at x 0.28, z 0.717, now in front of the counter edge. First point: 2 cm behind the wire and 5 cm above it. Second: 3 cm behind and 3 cm below its height. y -.46: near the wire's middle.
   code:
       print(robot.goto((.298,-.46,.77),pitch=78,yaw=0,roll=0))
       m=robot.goto((.312,-.46,.685),speed=.15);print(m)
   after: Hand at (0.312, -0.459, 0.689), pitch 78, reached without being blocked. (step 250)
   why: A hook does not depend on the grip that had slipped.
5. Pull straight back with the hooked fingers.
   before: Closed fingers behind the wire. -.15 in x: 15 cm outward per stage, up to three stages.
   code:
         for i in range(3):
           m=robot.goto(by=(-.15,0,0),speed=.15);print(m)
           if not m.ok: break
   after: Success was reported during the first 15 cm stage; the final rack position was not measured. (step 257)
