### NavigateKitchen (137 steps)
Scene: The robot started at about (0, 0), heading 0, facing away from the dishwasher. After a 180° turn, the dishwasher was judged from the pictures to be ahead and slightly to the right, near the sink.
Key: The base turned to face the dishwasher, then closed in with short forward-and-right drives. The episode ended 12 steps into the last one, while the base was still being driven; the final pose was not reported.
1. Back away from the start and turn left 90°.
   before: Base at about (0, 0), heading 0. forward=-0.5: 0.5 m backwards; turn=90: degrees to the left.
   code:
       print(robot.drive(forward=-0.5, turn=90))
   after: Base at (-0.505, 0.000), heading 90. (step 42)
2. Turn another 90° to face the dishwasher side.
   before: Base at (-0.505, 0.000), heading 90. turn=90: the rest of the half turn from the start heading.
   code:
       print(robot.drive(turn=90))
   after: Base at (-0.505, 0.001), heading -180; dishwasher judged ahead, slightly to the right. (step 84)
3. Drive most of the way, shifting right.
   before: Facing the dishwasher side from (-0.505, 0.001). forward=0.6, left=-0.1: metres ahead and to the right (negative left), estimated from the pictures.
   code:
       print(robot.drive(forward=0.6, left=-0.1))
   after: Base at (-1.114, 0.098), heading -180; not yet a success. (step 125)
4. Drive closer and further right until the episode ends.
   before: Base at (-1.114, 0.098), heading -180. forward=0.25, left=-0.15: the commanded remaining offset ahead and to the right; no measurement is recorded.
   code:
       print(robot.drive(forward=0.25, left=-0.15))
   after: Success reported 12 steps into this drive; final pose not given. (step 137)
   why: The previous drive stopped at (-1.114, 0.098) without success.
