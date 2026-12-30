### NavigateKitchen (174 steps)
Scene: The robot starts close to one counter, facing it at heading 0. The sink is in the opposite counter, behind the robot and to one side: sink centre about (-1.48, -1.11), counter front edge at x about -1.14.
Key: The base faced the sink counter squarely (heading 180), lined up with the sink's middle, and drove towards a point about 0.2 m short of the counter edge. The episode ended during this last drive; the exact final pose was not recorded.
1. Back away from the start counter and turn round to face the opposite one.
   before: Base at (0, 0), heading 0, gripper empty, arm at home. drive(forward m, left m, turn in degrees): -0.5 backs off from the counter; 60 + 65 + 55 add up to a 180° turn, split up only to look for the sink on the way.
   code:
       print(robot.drive(-0.5,0,60)); robot.look('all',tile=True)
       print(robot.drive(0,0,65)); robot.look('all',tile=True)
       print(robot.drive(0.0,0,55)); robot.look('all',tile=True)
   after: Base at (-0.508, 0.001), heading -179, facing the opposite counter. (step 98)
2. Sidestep left along the counter until roughly in front of the sink.
   before: Base at (-0.508, 0.001), heading -179, sink further left. 0.9: estimated sideways distance to the sink (left is -y at this heading); -1: trims the heading to 180.
   code:
       print(robot.drive(0.0,0.9,-1)); robot.look('all',tile=True)
   after: Base at (-0.498, -0.907), heading 180; sink found by all three cameras, centre (-1.477, -1.114), counter edge about 0.64 m ahead. (step 153)
3. Compute the sink's middle along the counter, then drive to it and up to the counter, square on.
   before: Base at (-0.498, -0.907), heading 180. Pixels: near the lower left corner of the sink mask in the left picture and the lower right corner in the right picture; z 0.92: counter top height. yc: mean y of the two points (-1.475 and -0.513), so -0.994. x -0.95: about 0.2 m before the counter edge (x about -1.14). heading 180: facing the counter.
   code:
       a=robot.to_world('left',(106,278),z=0.92);b=robot.to_world('right',(346,272),z=0.92);print(a,b)
       try: yc=(a.xyz[1]+b.xyz[1])/2
       print(robot.drive(to=(-0.95,yc),heading=180)); robot.look('all',tile=True)
   after: SUCCESS reported during the drive; final base pose not shown. (step 174)
   why: At step 153 the base already faced the sink, but about 0.64 m from the counter edge, and the episode had not ended.
