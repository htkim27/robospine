### NavigateKitchen (190 steps)
Scene: The base started at (0, 0) heading 0. The coffee machine stood on a counter ahead (+x) but about 2.1 m to the left (+y), centre (0.465, 2.096), and the way along the counter at x = -0.3 was free.
Key: The base drove parallel to the counter to the coffee machine's measured y, then turned to face the counter while closing in from x = -0.3 towards 0.0. The episode ended during this last turn-and-approach drive, not on reaching the right y with heading 90.
1. Back away from the counter and turn left to face along it.
   before: Base at (0, 0) heading 0, coffee machine not yet measured. -0.3: metres backwards; 0: no sideways motion; 90: left turn in degrees, to face along the counter.
   code:
       print(robot.drive(-0.3, 0, 90))
   after: Base at (-0.301, 0.000) heading 90; the coffee machine could be measured from here. (step 42)
2. Drive along the counter until level with the coffee machine.
   before: Base at (-0.301, 0.000) heading 90. cm: the measured coffee machine; y: its centre y (2.096). -0.3: the x the base already has after backing up; 90: the heading it already has.
   code:
       cm = robot.measure('coffee machine')
       y = cm.center[1]
       print(robot.drive(to=(-0.3, y), heading=90))
   after: Base at (-0.300, 2.105) heading 90, level with the machine but side-on to the counter; episode still running. (step 157)
3. Turn to face the coffee machine and move up to the counter.
   before: Base at (-0.300, 2.105) heading 90. y: the machine's centre y; 0.0: the starting x, about 0.47 m short of the machine's centre x (0.465); heading 0: facing the counter (+x).
   code:
       print(robot.drive(to=(0.0, y), heading=0))
   after: Success was reported during this drive, 33 steps in; the final base pose was not printed. (step 190)
