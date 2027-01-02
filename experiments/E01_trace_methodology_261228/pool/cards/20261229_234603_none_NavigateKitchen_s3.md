### NavigateKitchen (276 steps)
Scene: The sink was in a kitchen island, its centre about 2.6 m behind and 0.2 m to the right of the robot's start pose (start: origin, heading 0). The robot reached the sink's front through the aisle on the island's +y side.
Key: The base was lined up with the measured sink centre in x and turned to face it (heading -90) about 1.06 m away, then driven straight forward. The episode ended during this forward drive, with only the base commanded to move.
1. Back away from the start and turn around in two 90° turns to face the sink's side of the room.
   before: Base at the start pose (0, 0), heading 0. Arguments: metres forward, metres sideways, degrees of turn; -0.5: back up half a metre.
   code:
       print(robot.drive(-0.5, 0, 90))
       print(robot.drive(0, 0, 90))
   after: Base at (-0.505, 0.001), heading -180. The sink could then be measured: centre (-2.645, -0.208), 0.873 × 0.307 m. (step 84)
2. Shift sideways into the aisle in front of the island, keeping the heading.
   before: Base at (-0.505, 0.001), heading -180. x -0.505: current base x; y 0.85: aisle line, about 1.06 m from the sink centre's y (-0.208).
   code:
       d1 = robot.drive(to=(-0.505, 0.85), heading=-180)
   after: Base at (-0.505, 0.858), heading -180. (step 137)
3. Drive along the aisle until level with the sink, turning to face it.
   before: Base in the aisle at (-0.505, 0.858). x -2.65: the measured sink centre's x (-2.645); y 0.85: same aisle line; heading -90: facing -y, towards the sink.
   code:
       if d1.reached:
           d2 = robot.drive(to=(-2.65, 0.85), heading=-90)
   after: Base at (-2.659, 0.850), heading -90, centred on the sink and facing it. (step 255)
4. Drive straight forward to the sink.
   before: Base facing the sink, about 1.06 m from its centre. 0.45: metres forward, which would leave the base about 0.6 m from the sink centre; no sideways move or turn.
   code:
       print(robot.drive(0.45, 0, 0))
   after: Success was reported during this drive, after 21 steps; the final base pose was not printed. (step 276)
