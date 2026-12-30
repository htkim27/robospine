### OpenCabinet (712 steps)
Scene: A wall cabinet above a counter, straight ahead of the base, bottom edge at z about 1.45, with two doors hinged at their outer sides. The two vertical bar handles are 9 cm apart at the middle, 3 cm in front of the door plane.
Key: Pulling each door about 50° by its handle did not end the episode; pushing both wider from the inside with the closed hand did. It ended while the hand was pushing outward on the right door, after the left had already been pushed wide.
1. Back the base off and grip the right door's handle.
   before: Base at (0, 0) facing the cabinet, hand at home. Handle measured at (0.40, 0.032), z 1.50 to 1.63; 1.56 is mid-handle. x 0.30: 10 cm in front of the handle; x 0.405: at the handle.
   code:
       print(robot.drive(-0.25,0,0))
       print(robot.goto((0.30,0.032,1.56),pitch=0,yaw=0,roll=0,grip=0.8))
       print(robot.goto((0.405,0.032,1.56),pitch=0,yaw=0,roll=0,speed=0.12))
       g=robot.gripper('close');print(g)
   after: Base at (-0.258, 0), handle held (2.6 cm wide). (step 96)
2. Swing the right door open 50° about its hinge in two arcs.
   before: Handle held. hR is the hinge: x 0.43 the door plane (3 cm behind the handle), y -0.42 the door's measured outer edge, z the grip height. Positive angle opens the right door.
   code:
       hR=(0.43,-0.42,1.56)
       print(robot.arc(hR,25)); print(robot.state().holding)
       print(robot.arc(hR,25)); print(robot.state())
   after: Hand at (0.070, -0.138, 1.558), yaw 50, still holding; door about 50° open. (step 186)
   why: From this base, a dry run of 25° more was out of reach (15° more was reachable).
3. Release, back off the handle, and drive back and left clear of the door.
   before: Hand on the right handle at yaw 50. d: the hand's pointing direction, so -0.07*d retreats 7 cm.
   code:
       print(robot.gripper(0.9))
       d=np.array([math.cos(math.radians(50)),math.sin(math.radians(50)),0])
       print(robot.goto(by=tuple(-0.07*d),speed=0.15))
       print(robot.drive(-0.15,0.15,0))
   after: Base at (-0.413, 0.155), hand free at (-0.133, -0.039, 1.559). (step 235)
4. Drive up to the left door and grip its handle.
   before: Hand free in front of the cabinet. Left handle measured at (0.40, 0.122). Base x -0.26 is the distance used for the right door; base y 0.155 is 3 cm left of this handle.
   code:
       print(robot.goto((-0.10,0.12,1.56),pitch=0,yaw=0,roll=0,grip=0.8))
       print(robot.drive(to=(-0.26,0.155),heading=0))
       print(robot.goto((0.30,0.122,1.56),pitch=0,yaw=0,roll=0))
       m=robot.goto((0.405,0.122,1.56),pitch=0,yaw=0,roll=0,speed=0.12);print(m)
       g=robot.gripper('close');print(g)
   after: Base at (-0.254, 0.155), left handle held (2.6 cm). (step 332)
5. Swing the left door open 50° about its hinge.
   before: Left handle held. hL: x 0.43 the door plane, y 0.575 the door's outer edge, z the grip height. Negative angle opens the left door.
   code:
       hL=(0.43,0.575,1.56)
           print(robot.arc(hL,-25)); print(robot.arc(hL,-25)); print(robot.state())
   after: Hand at (0.070, 0.293, 1.559), yaw -50, still holding; both doors about 50° open. (step 422)
6. Release, back off, recentre the base and put the closed hand between the doors.
   before: Hand on the left handle; d is its pointing direction, now at -50°. y 0.08: midway between the handles' closed positions; x 0.14: inside the door edges, in front of the cabinet.
   code:
       print(robot.goto(by=tuple(-0.07*d),speed=0.15))
       print(robot.drive(-0.17,-0.12,0))
       print(robot.goto((-0.10,0.08,1.56),pitch=0,yaw=0,roll=0,grip='close'))
       print(robot.goto((0.14,0.08,1.56),pitch=0,yaw=20,roll=0))
   after: Base at (-0.429, 0.030), closed hand at (0.138, 0.079, 1.551) between the doors. (step 521)
7. Push the left door wider from the inside.
   before: Closed hand between the doors. The targets move left from y 0.28 towards the left hinge's y (0.575), at x 0.14 to 0.08, about 30 cm in front of the door plane; yaw 35 points the hand at that door.
   code:
       for p,y in (((0.14,0.28,1.56),35),((0.10,0.44,1.56),35),((0.08,0.53,1.56),35)):
           m=robot.goto(p,pitch=0,yaw=y,roll=0,speed=0.15);print(m)
           if m.blocked: break
   after: Hand stopped at (0.096, 0.509, 1.553), 27 mm short; left door nearly 90° open. Episode still running. (step 621)
8. Cross to the right door and push it wider the same way.
   before: Closed hand inside the left door. The first two targets return through the gap; the rest move right towards and just past the right hinge's y (-0.42), at x 0.12 to 0.08, yaw -35.
   code:
       for p,y,s in (((0.13,0.30,1.56),10,.25),((0.14,-0.10,1.56),-30,.25),((0.12,-0.24,1.56),-35,.2),((0.09,-0.38,1.56),-35,.15),((0.08,-0.44,1.56),-35,.15)):
           m=robot.goto(p,pitch=0,yaw=y,roll=0,speed=s);print(m)
           if m.blocked: break
   after: Success 6 steps into the move from (0.121, -0.234) towards (0.09, -0.38); the right door's final angle was not measured. (step 712)
