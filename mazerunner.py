def maze_runner(maze, directions):
    for x in range(0, len(maze)):
        print(x, maze[x])


maze = [[1,1,1,1,1,1,1],
        [1,0,0,0,0,0,3],
        [1,0,1,0,1,0,1],
        [0,0,1,0,0,0,1],
        [1,0,1,0,1,0,1],
        [1,0,0,0,0,0,1],
        [1,2,1,0,1,0,1]]



print(maze_runner(maze,["N","N","N","N","N","E","E","E","E","E"]), "Finish")