from field import Field, Point
from collections import deque


input = """##################################################
#..OO#...OO.#..OO......O...O.##...O.O...#..O.....#
#.#.O..O.##.O#.....O#.O.O.O..O.#............OOO.##
#OO....#..O...##OO.#O#OO...O..#...........OO.O..##
#.#.#..O.O...OO.OO#....O.OOO.O#..#......O......#O#
#.O#O..O..O#O..O...OOO#OOO...O...O.#OOO..OOO.....#
##.#..O....#.......##......OO.O.....O#..OO..O....#
#....OO...OO....#O....O..#..O........#.O....O.O..#
#O..O.#...O#......O#OOOO....#.............OO.#.#.#
#....#.##.#...O#...#...O..O#O..O.O.......O.OO.##.#
#...O..OO.#..O.O#.#.....O..O..O..O....OOO..OO#...#
#O..O...O...#.O.O.OO.O.O.O#..O..#.#OO.O.....O....#
#.O.#....O......O.OO#..O....O..O...O#..#O....O#..#
#O.......OO.....O...OO........OO.#.#O.OO.O.....O.#
#....OO....#O.O......O............O.OO.O....##.#.#
#...O...O.#OO...O.....OOO...#.O.O.O..O.....O...O.#
#....O.O.....O.O........#.O....O..#.O..OO.OOO...O#
#O.O..O.....OO.O.O....O.....OO..O.....#.......O.##
#..#.#........#.#......O.....O..O.......O....O...#
#........O#..#....#...O...O..O..O......##OOO.....#
#O....O..O......#..#..#.OOO..O....O....#.....#O..#
#O....O...#.O....O...O.O.#O.....O.............#O.#
#..O..O...O.OO..O....OO........OO#..#..OO.O.OO.O.#
##.OO.O.O.....O.O.O......O.O.O...#O.....O..O.....#
#....O..#O..#O..O.O.OO..@#OO#................OOO.#
#....O...#....O.#..#.O...#.....O..#.....#...O#O..#
#.#O....O..O.......O...O#..O.....O..#.#....OOO...#
#...O....O..O.....O...OOO.O...OO##..##OO#...O...O#
#....OO...O...#.O...O.OO.#...O.OOO....#........O.#
#.O#...OO.OO.....O.......O.....#...#.O...........#
#.OO.O..OO...##.O......#.OO...O#O.....OO...O...#O#
#O..O..OO....#....O...O#.OO....##...O.#...O..O..O#
#O...#.OOOO...##O..............O.O....O#....O..OO#
#.....O.O...O...O..#O..#.O...O..O.#.....O...O.OO.#
#...#O...O.O...O.O#OO.#.O.........O..O...O...O...#
#OOO.OOO.O...O..OOO........O.OO.....O..OOOO......#
#.#.##.O#...O.....OO#..O...OOO..OO.#.O..#..OO....#
#.#.....OOO...O#..O..O#O.......OO.OO.O.O..O.O....#
#..O.O.O.....O.#....#..O.O..OO..OO.#OO#..OO#...#O#
#.O##O..O......O.......O..#O...O..O.O.OO..O......#
#.#..#.........O.#O...OOO....O.#O....O.....O#O.OO#
#O.OO..#....#........O...OO.......O...#O.......O.#
#......#...#.#.O...........#.OO.O......#.O.OO#...#
#.O#...O......O.O..O.........O...#.O.O...........#
#..O...O#.O..O..O......O.##.OOOOOOO.#O........O..#
#...O..O....O.O.#..O.O#...#O...#OOOO...O#.O.....O#
#.....#.OOO.........O.OO.O#.O#O...OO.........O...#
#.O...#OO.O......OO..........O....OO.#..O....O..##
#.OO#..#.#O......O.O........#O..O.O....O..O.OO.#O#
##################################################

^>>^>v^<^^v<^^>^<v>><vvv>><<<>^^^>v<^>v><v^v>vv<^<<v^^v<^>v^^^<v^>>^<<>>>^<>v^v<<^v^<v^<><v><<v<vv^<v<^v^v<<<^v>^>>>^<^^v>v><v><<^<^^^v>v<<<<<><v><>>>^vv<v<<vvv>^>^<vv><v>><^<^<v><vv<<^<<<v^^vv<>^>>^>v<>>^^>>v>v<^v<v^<^^^>>>vvv^^v^vv><<^>^v<^v<v^v^^v^^><><<>vv^<<vvv<v><^>^>^<^<>>^v>vv^^v^>vv<<><>>v>><^^^<^^>>>v>^<^<>^^^<<><^<>^v><v^^^v^^<>vv>^vvvv^v<<^<^^>>v<><>vv^>^<>^v<^v<<>>^^^>>^^^<v<>^>>><vv>v^v^<vv<vvvvv^<<>v^v>^^<^>><^v^^<^v>>^<v^>^^>^^>>>^<<>^v<<^>^vv<^^^v^><vv^<^v^>^v^><<<<<^^^><<<<v^>^>><vv>^^>v>^<>^>^<><^>>v<<^^v^vvv^>v>v><><^^^>v^>>^<>^>v><^>>^>v>vv^v<^v<<^^>v^v<v>vv<^^>>^vv^v><^v>^^^v>>v<vvvv<>>>>v<>^v>>^^^v><^^^>v>^><>^>v<><v<>>^<^<^^vv><^<<^<v^>vv<>>vv>>v>>><<v<v>^<vv<<>v^v<<^^>><^^^<v<v^v^<vv^^v>><<<<<^^<^^<v<v<v<^>v^v^<v^<>^>vv>><^<<>>>^v^<<><^<^>^<<vv<^>v>v<><v<^<>vv>vv<v^^^<^><<v<<^v<>^^^><^><>^><v<^^v<v^^><>>^v^^^vv>^<><^v<><^^<>><>vvv^v>>>>v<<<>v<>vv>v<^vv<^><^v>>^^vv>^v^v^v^^>>^>^v^<^>^^v^<<><^^<^^^<^v^<<<<v^^^<<<>>v^^>v<vvv<v^v>^<>v^^v>^<<<><>v<v^^<<><v<<<><^<vvv
vv>^^^v<<^v^^^>v^^<<^<>>^vv<<>v<^>>^^^<^vv<v^<^><^<>^<^v^^vv^vv^><v^v<<v^<^^<^vv>vv<vvv>^v<^vv>^>vvvvv^v^^>^><<v<>>><^<^v^><<><>>^^>><>^<><v^^<v>^>v<vvvv><<v^^v><>vv^^<^v<>vvvv>^^^^<^<^<^^^v>v<v^><>v^v><vvvvv^v^<vv><v>^>^>v<<^<vv^>v^>v><>^vv<v>v>>><^v>^<^<><v>v<<v>>v>>^<<>v^<<v<^<^v^^<>^v><vv>^^<<^<<<^>>v<v>^<>v^^<<v^<<v^v^>vv<>v<><<<>>v<>v<^><v^^vv<v<^^<^v>v^><><>v^v><><<^><<v<^><>^^^v><^^<>>v>>>>v<>^^<^>^>^<^^<v^<<^vv>v^^<v^^<v^><v<^<>v>v>^^<v>>v<v>v>v^v><^>>^>><<^<>^^^^><<>>v><v<>^<<v>v^v<>^^^<<^^vv><v^>v>><<^>^^>v>^<vv^>>^><^<>>v^^^^<>^v^v><^v>^v^<v>><vv>^^vv^<>>v^<<<^v>v>v^v^^<<<<vv<>vv^^><<>^>vvvv>v>v>>>^v<^<>v<^<v>>^>>^v<v<^>><v>v<<v>>^^v>><>vv>^>>v<<>>vv^vvv<^^v><><^<v^>vv^<v><vv^>^v<>><vv<<>v<^<v><^^^<v<><>^^v<v<^>>^><v^^^>>^v^<>vvv>^v^<><><^v<<>><>>^vvv><>^<<>>vv>vv<^>^vv>v^><^<<v><><v>v^^<>vv^><>^v>^><^^<>>^^^<<^^v^<^>>v^<<^v>>^>^^<^<>^<v>^>vv<v<>^><v>v<<^>^<><<>>>>>>>v>^v>><v^<<^<>^v<v<v^><^^vv<><v^>^<>vv<^v^vv^^^<v><^<v<^>>v>>^^>^<<^<>v^vv^vv><>>^<v><<<^>^><^v><<v<>v><>v<<
<<<v^<^^v<^<<<><^^><^<^<^v>^<<^v^>^<>^^^^vvvv^>v>^^<v<<^>><^<^^>v^^<vvvvv>>>>^<>^>^>>^vv<^>><^><v>^>^>v>v>>><^vv>>^<<^^><^vv<^><<>^<vv<^^vv^^>>vv><v^<^v<v^vv<v^v>>^^<>>^^v><<vv<^><<<^^><<>>vv>>>>^<<>>><^>^<^<^<<<<vv<^v>>v>vv>^v<vv<>vvv<v<^>>v^>vv>^^>v>><v><v<>v^v<<><>^v>v<>vv^v<<>^>^v>^><v^^><>vv<^^>vv<^<>v^^>^v^>^v><v>>vvv^<^<^>v<^v^>v^^^^^v^^>>>><<^>^^v^><><v>v^<v<vv>^^<^>v<v<>>^<<<<^>v><>>vv>><>^^<<v>v>^^><vv<v>^v>><vv><^<><^^>^v<><vv^>><<<v<v<^<^<^^<v>v>vv>v<<^^v^<v>>^<v<>>v>^v<^v^vv<v<>>^><>v<v>v<<<v>^vvv><>^^vv>v>><>>^>^v^>^>>v>><>>>>>>>v<v<><v>>v^>vv<<^><^<v><^v<^v>^<v^>^^>>v^<^^>v<^v<>^^<v^>>>v^^>v><^<<^v^>^^v><>><^<^><><^v>^<<v><^v^><<^^<^<^<>><^^^><<vv^^v^vv><>vv<v><<<v<<>vvv^^><<^v<><>^><>v<^vv>v^v<<^^^^v>vv<^<v^<vv>^^^<<<<^<v><>><^v^><^>v>v<<<>^vvv<<<^<<v>v<v>v>v<<>v><vv<<^<>>v><<<<><^<><<<>^^<>^<vv>><>v^><><v<^vvv><v<>vvv><^<^v<v^v<v><^vvv>v^<<v^^>><<v^^<<^<>>><>>v<^><<><^<>>^^v<^v><>>>^^>><<>^<^v^<>><^v^><>>>v^v^v>><>>><^><^v<<^>^<<<^>>>v<><>v<<<^>^v><<^v>^<v>v^<>v^>>^^^^
^<<^<<^<^><v>vv<<>^>^<vv>>^>^v<v>>>>>>><^<^>^<><><<^>^vv<^^v>^<^v^>^<^v>^v^v>v>vv><v^^^<>^^>v<>vv^^v<^<v^<^^^><<v<^<v^^v<^v<<v^<<>v<>^v^><v>^><v^v>vv<<^^vvv^^<<><v^>vv^<^<^>>vvv^vvvv<<vv>v^v>^><<v<>v^^>^<vv>^>v^<<vvvv^^<v<>v>v^<>>vv^><<<<vv<v^<>v<<^<^<<<^v^v<^<>^^v<<v^><><^><^><><>v^vv<<<>>vv>v<^<<^^>^<^>>><>v^vv^>vv^<>vvv^^v>v<^^^^^v>>><v><<^v>><v<^^^>>v<>v<vv^^vv><^><v<^v<^>>v<^v>>v^>^>>>v<<v>>><^>>^>^>>^><>>^>^><^<^>v^><^v><<<<<<^>^<>^<<vv>^<>vv<<vv<v<<<v^^<^>vv<^<<<^<>vv^^^<<<>>v^^<<<^^<>>>^<<v>^v^^>v^<vv<v^>vv^vv<^^^vvv>>v<vv>v^>v<vv<vv<<v<>v<<^<v><v<<^<<^v^^<v^v>>>vv<><<>>^><><>><<v>^>^v>>^<^>><<>v^v>^<>v>><v^^^<><>^<<v>>>^v>>v<v<<<v>^^^>><vvv<><^>v>^<vvv<^>^v<>^>v^<<<<<^v<^v><><v>vv^<vv<>^><>^><>^v<>>^<^>v^<v><<<^>^^^>^^v^>^<>><^v<vv<>^vv<^>v^>>>><<^<v<>^v<<>>^v<>v<^<<<><>>v^vv<v>^><v^^v^<<^^v<^vvvv<^>v><<>^<^><^vvv>^vv<>^>vv>v^>^^<>vv>>>>^vvv<v^<>>>>v^<<>v>v^^^^<>^>v<^^<<<<^<<<>v^>v^<<vv>>vvv<v^^^<<<<>>v<>v^>^>vv<v>^^<<v^^<^vv^<vv>v>><v<^<^^<^>^>>>><v<>>^>>><vv>vv^v<>^^^<<>^v^<
<><^vvv^><<<vv<><<^<^v<>v^<vvv>^vv^^<^<^>>^><v<>>^>v<v<<<v^^v^v>>^>><^^vvv>v^<<v><<>><>><^<<v^v><v^><^>>^^<<<^>v^v>>vv^^^v^<^v><<v>>>>v>^^v^<>vvv^>><^>^^^>v<vv^<^^<>v<<<<v>>^^v>^v<<><^<<^v^vv^v^^v<>^v>^>v^v^vv^^>>v>v<<<v^>^>^v^<^^<<^<>^>>>>>>v>>v<^^<>>v^<>v<<^>^>^>^><^^v^<vv>^^^v>v^v<^>v<v^>^<><v^^<v^v^^>><v>v>^>v<^^>>^v^>v^>^^<v<>>v<^^v>v^>^<<v><^v>^v^<v><^^<^>^<<vv^v<v<^>>^<v<<vvv>^>^<>><^>^^>>^^v^v^>><><^><^<v^v^>v>^v<^<<<<v<^^vv><>v^>v<^^<><>^>>>^^^<^^v<^vv<vv<v><<^<^^v><v>><v<><>vv<v<^<^v>>>v<><^<^^^^<>>^><^^v<<^v>vv>>^>v<^^v<^^v<^<>^>v>>>>v^vv><>>>v<<^^><>>>v<v^v>^^v^v><v<^^<>^vv>^^<>>^<>>v>v^^><><v^v<v<>>><^^vvvv<<^v<<<^<<^<<^>v<^v<v<>^vv>>><<>v<^>v^v>><^v<>v<><<^<^v<^>>^^^<<<vvvv<><<<<v^<^>^v<<>v>><^vv<^^^<<<><>^<vv^<<<>vv^<v><v>v>^vv<v>vv>><>>vv>v<^<v^v^^>v<>>>v^>vv^^v<>>v><<^vv^>vv>v<<<vv<<^<<^<v<vv^v^v^v>><^><>>v^v^<^vv<v<<^^<v>><vv^v<vvvvv^<^<<<<^>^v><<vvvv<v>><^v>^<<v^^<^v<v><<v<v><><>^<^>^^v>v><>>^^<vv>>^>v>vv<v<<v^<v>vv^><v^v><>v>>>^^>><vv^><v^<>^<^vvvv^^<v^^<<>>^^^^<>^<
>v<v>^<^vvv><^<^>^^<>>^v<v<^<>vv<<>><<v<^v^<^>v^<v>v>vv<<^>v<>>^v>v<v><>v^<^^^^>>^<<<vv^>^v<<^>^vv<>^v<vv<vv<><<>^>vv<>v<v^<v<>v<<<v<^vvv>>^<<<>>><v>>^v<<>vvv>>v>vv<vvv>>^v^>><^^>>vvvv^^vv^^<v>v^v^>vv^v<><^^^^><<^v>>>vv<<><<>vv^>>>vv>v<v>vvvv<vv^^><^>^v<^v>>>><v^<v^^v>^<><<<<<v>v><^>v^^v<v><v<v^>^<v^^<<^<v<<^^>v<vvvv>>>v<><vvvvv<>><<vv^>v^^>>>vv^^vv>>v<^vv<v>>>^^>><^^<><^^<v>vv^v<^^<v>v^^>><^v<v^v<><^v<<<<<<^^^>^<>v<^><<^>>vv^v><<v^<<^>v<v<^<<v>^v>>^^v^^^^v>><^^>v>>>^<v^^^^>>^<vvv>>^v>>v>^v^>>^<>><>v^<>>v>^vv^<><v<v<<<^>>>>v<<<<<<^<v>^<>^>v<^vv>v^v^>>><^v>v>v<<>^v>^<^<^<>v>><<>^v^^><v<^><<<v<<<v<>>>v>v<v<<^^v<vv^>>vv^<>v^<^>>v^^<^>>^<<v^vvv^<<><^<><><vvvv>^v><v>^vvvv<<<v^><vvv<^>^<<^<^v^v>^v>^>>^^^<<^^vv<>><>>^<<>>^>v>v<>^><<v^>vv^>>vv^vvv<^^^>><<>^><<>v^v><<^vv<^v^<v^><^vvv^<><>^^>>><>v<^<<v<>>v<>vv<>>^<>>><><^v^<^^v^v<^^<<>>>^>^<<v<^<<<v^v^>>>v^><^<v>^<^^<>vv>^^<>^^>>v<v>^v<>v<>^^<v^>vvvv^<<vv^>v<^v^v^<^vvv^^>>>>v><v<<^v<^<>><v><<v^v<vv<<vvv^v<<<v^>^<vv<^^<>>^vvv<><^<<vv>>^>v>>>>>v>^
<><v>>^v^vv><v<v^^>^^>>^^v^^<>^^^>^^^^v^v^<>><>v><^<>>>^v<vv^>v^<>^^v>vv<<^<<vv<<<^<<vv<<v^^>^^^<>vv^^^<>v><^><<>v<>vv<v<v^<v>v<<<>v>^<<<^^v>^<^<>v>>><>>^v<<<^>v>><v^><vv><>^><^v>><>^v^>^<>>^><<^><>>^v<^>v<vvv><<>^^>>v<v>^vv>^^^<<v^^<v>v^>>^>^^v<<^^<<vvv>vv^>^vvv<><^>^v^^v<<<<^v><^><^vv^^v^^<^vv^v<v^>>^><^<^v^v<>^><>v^v<>>>^<v^v<v>^><v^^v^v<<<^v<>><<<>^><v<v<>>v<>^>^>><v^<v<>^^<v^<v<<>><><<vv^^<vv<<<>^^^v>^>v<^<^<^>>^><<>><v^<v>vv<^^^>>^<^^<^<<<>^<<vvv^>><v^^^>><<<>>^>vv><^^><><><<>>>>^<>>>>><<<^<>v<v><>v<>v^><v>vv^^^vvv>v><v>>^>vv>vvv<vv<^>v>vv>^<<v^^<><>^>^<<vv<^<^<^^^^^v<^v<<>vvv><>>^v^^^v<^>vv>^>vvv>>>>>^^^>^<vv>v<^<>v><<>>vv^^v>v<>^<>vv<<<>vvv>>^vv<<>^^>v^>>v><<^>^<vvv<^<<<<<^>vvv><<>vv>>v>vv>^<>>^><v><^><<><^>>>^<^^v^<<^^<><^>vv^>v><v^^>v><^^<<<>^>v^^<^v>^<^v^^><v>^<<^^>><v>>v^<^>^v^>vv<><^^><v<>v^<>^v>^<^>>v><^>><^^v<v>vvv<v^>>^^v<^^><^^^>><vv>^>^^v<><>v^<v>^^v^><<v^vv>^>v<vv>>v<^<>vv><<>vvv^^^>^<v>>vvv<<<v>^v>vv>><^<v<>^v<v<^>vv<v>^>^vv><v^^>><v^v>^v<^^>^<>^<>^>v^<^vv><<<^<<<v^
<^<v^v>vv<^vvv<<<v>><^<>^v^<><>>>^<^v><v<v<^<<v>v><<<<^^^<<^<>^v^v<>v^<v<>^>><>v>><^^>>v><>>^>^<>v<v<>v>v<<v^>^>vv^<vv^>^><^><<v^v<<>^<vv<v>^^v<v<>^^<>^^>^v<v^^<v^v><<>>v^^^vvv<<v^^v<v>>^>>><v><^v>><vv>^>^<<^^v^<^<^>^^^>^v>>v<>>>v^^><<>>>>>^v<v>vv^v^><>v>>vv>^^v>><>v<v^v^><v>v^><v^<>^<v<>><>>><<^<v^v^v>><>><>>v>><v^><<><><^>v<<>>>v^<v^>^vv^vv>v<^^vv>v<v>^v>>^<v^^v^v<<<>vv<><<v<v^>>v^><v>^v><<^>>v^^>^^^>><vv<>>><^v^v^^>^v>v><^<^<>^^<v^v>^>><^v<<>v^v>v^^vv^^<v^>^vv>^v^>v^><<<^<v>^<v>>^>>v<v>v<vv<^>>v>>^^>^>v^v<>v^>>v^^vv>vv<^v>><>vv<^^><vv<vvv^<v>>vv^<<v>>>v><<^<^v>>^>vv>^>><vv^v>><v^v<><>>v<^<^^^^v^>v^>><><^<<>vvv>>v^<<^>>^<^>v<<^v>>>>^v><v<vv<>v>>v^<<^>>^<>v^^>^<<<<v^v<v<^^><^^>^>>>v^v>^<<<v^<v^>v>^>>>><>>v><>>v>><>v^v<v^vvvvv<<^><^^>^<<<^<^^><^>v>^>v<v^>>v^<>>>vv<^>>v<>><^<<><<>^<>^^<^^v^<v><<>v<v^<<v><<v>vv^<^<v^<v<<^^vv>^><<>v>v^v<^v^>>>^^><v<<>^vv>><v<^<<>>vv^^>v>v<<>v<^<v>>^<^>>^<<vvv^^>><<>^<^v^<v>v^<<^^><>^<^^v<v>vv^v<<<<><<<<<<v^^>>v>v>^^<>^<^<<vv<^<><v><>^>^^v>^^^<>^>^^>>v>v<>
^>><^^^<v>v<><>^^<v<<<<^><>>^^<^>vv>^>>^>^v>v^vvvv>^<^>>^v><^v>>><<>><<>v^><>^>><^><v^v><<v^<vv^v>>vv<><<<^^<>>v^<<><>v>vv><<^><>^<v>v<>^<>^>^<v<vvv<>^vv<<vv><<^vvv>v^<^<^v>>><^>vv>>v<>>>>^^^^^<^<v<>v<v<v<<<><v>vv><<^v>v><vv<^>><^vvv><v<v>^^v<^^v^^>^^><^<<v<<>^>^v<<^>^v^v^>vv^v^<^><<>>^v><>>>><^v><>^^v<^vv><^^<<<v>v<v^v>v^>>^><><^^v>^vv>v^<>vvv^>vv<vv^v^v>v^<>vvv<>v><<^<v^^>>^v<<<<vv^>^^<>v<<><v^v<<v><^^>^>^<^>^v>>^<<^>^v>vv>^<<^^^<vv<^<v^^vv><^v>v^<v<v^vv^<<vv^>>v><v><<>^^><^>vv<^<>><>^v^^^><>v^<><v^^v<<<<<<><^^v>vvvv^^^<<>^v><^^^^^v^<^<v<^vv^>>v>^v^^<<><><<>>>>><^<>^v<v>v><^^<<^>^>^<^v<^v>>^v^^><^^v>^<>vv<><^<vvv<^<<v^>^>^v^^>>>^^v<>>^>>><^vv<^<<<>v^<v<<>v^v^^^<^v<v>^>^^<>v<>>vv>^><^v<>>^^v><<vv<^>>v<>>v><<^v^v>^>><<^vv<>v^>^<v^^><^>v^<>v^v<><^vv^^v>^<><>>v>^<^<^><v>v^>><<vv<v<v>><^^<>>v>>^^^v>>>v<<>^v^^v<<v^^^<>v<v>^<<><<^vv<<<>>^v<>>vv><><>^^v^vv>>^v><v^>v^><^>v^v<^><^<<^>^>^^v>v<><<v^<vv^>v>><v^>v<<<^>v^^<<><v^v>^<^^vv<vv>vv^>>>>v><^v^>><vvv^<^>vv^v<<^>vv<v<>^<^<vv^^>><^^<^v><^v<^
>v>>>^v<>v<v<>>>^^<<vv^>^<<^v>>>^^^v^<^v>vv^><^v^^^^^v^<vv^v>vv^>v<<v>>>>^<v<^<<<<<>>^>^<>^v>^><<^>><><>><^><^^v^^^^>^<v>>v<^vv><^^^v>><^>>>><>^>^><vv^v>>v>v<^>v^vv^<^v>^<^^>^>>^><<<^>><^^v^vv^^>v><<^<^^<v^>^^vv^<>vv<vv^>>^<v>v^^>><v^vv<^<<><^<<<<>>vvv<<>v><v>>^^<v>>^>><>>v><<^v>^^<v>^>v><vv^>^^vv>v>><v><v^^v<v><vv^<vv<><>><^v^<><>^v<><<^^vvv<<>v>>^<>v<<>v<v>v<>vv^^vvv^v^>>>^^<<^<^><^vv^>v<<>vv<<^>>>v<vv<><^>^<^><<v>vvvv<^^>vv<<^<v<<^>^v<<>>^>^><vv<^>>>><v^<<^>>v<vvv>^><v^<<v^v^v<<^v>><>v^^><<v<>v>>>v^<^<^^^>>v<v^>^>><<v^^^>^v<>v>^<^v<^>^v<><<<>^>^v^v>v^vv<<>>>>^<<>vv<^>>>^^^^>^v>v<v<^v^>><>>v<v><>>vv^^^^^>^>>^^v>^>>^v><>><^<^>^^^vv^v>v<^v^<>>vv^<v^^^><^<<>>^>vv<<<v><^^v^<<v<v^^>^<v<>>^^^<vv^><<^<><>><v>><<v^<^v<^>v^v<vvv^^<<><v<vv<<^<>><^<^v^>^>><<<^>>^<<^<vv>v<^<v<v^><><vv^v>^<^<^^<<>><<^vv<^^<<v<v<>>v<><v<><<><><><<v>v>^>v^<^v^>><>v>v<<>v<>^>vv^v<<><>>^<><v>>>>^v^v>>^v>vv>v^^<v<^<<v^^<^>v<>^^<>^^>>><^v><<>^vv<^vv><v<^>vv>>>>v<vvv<^^v^<<^>v>v<>v^>v<<>>v<>><<v^>>v^^<<<^^v^<v><^vv>vvv>
>v^v^v>>v<^^^<^<^>vv>^^><<>^>><v<<<<<v^>><>^v^^vv<vv^>v<>><^<v^vv>v>>>^^vv<<v^vv<<<<^>>^v^>^^^^<>^v^^><^^v>v><v>v><v>vv><^^<^<^v>^v<<v><v<^<<v><<<<^v<v^v<v<><><<>^<v^^v^>>>><^v^>^><<<^<<v^v<>>><v^^^><<<<^vv^v<^^>v^v>^v<<>>>>>>v<^>^>^^v^^>^<vvvv<<>><<>v>v<>v>vvvv<>v^>^^vv<^v>v^^v<^<v<^^<><vv<^<v^v^^<vv<^^^^v<^<<v^<<v<^<<<^<vv>><v>>>><>vv^<^v^<^<<vv<^^^<<v>vvv<v>v><v^v^<<^<v>v>^^<<>>vv^v<>v^>v<>^<^v><><>vv><<<<<<^v<>><><<>>>^>>><>vv>^>><<^^>><v<^^^<v^<>^>^>>>v^v>v^v^^>v><^v^<v>^^^^>^v^<<^>>^<>^<><><<v<^^<vvv^^v>^^>><>^>v<<vv<<>><<^<>^>>vv<^>>v<><<>^<<v^^v<<<<<^><^v^>vv^v^<^vv^>>^<<^^^vv<vv^^>v<>><<<^^<v^<^<^>^v^<v^<v^><v^^^^>vv<vv<<v><>v^^>^<^<^<^^^v>^>>>>^^<^v^<>vvv<<<v<>v>v<^^^><><^><><<<<^><v<^^>vv<>^<^<v>v><<v>>>>v<<<>v<^v<v>^><<v^^>v<v>><<<vv>v>v>v<vv^^<>^^v><><<v><^^<v^><><<vv^^v^>v>^>>v>^^^<<^><^v>v>>^^v^vv^^^^v^v<<><>><<vv^vv<^>>^>>^<^^<<<<>^^><>>v<^^^^v^<>v>>v^^v<v^^>v>>^v<>>^<<^v^v^^v>^vvv^<v^>^<>v^^^v>^<v>>v^vv^<^>>>><>>^<^<<^>v>vvvvv<v<<<><<<vv><>^^^v>^>^>><<<><^<v>>^<><v^^><
>>><><^^^^v<>>v^^>^^^^v<>^<^v<>vvv^^>^v><vv><><>^^v^^v><<<<^v>>^>^<>v><^^v^v^>><v>v^>v<v>^v^<vvvvv<vv>v>><v^vv^^^v><>^v<>^^^>><vv<>><<<v<vvv^<<^v^v>^vv^<^>>v>^v<>v^v^><^>v^<vv^<>vv>>v^>^v>v<vv^^vv>>v<^<<^vv<<^^><^vv^>>><>^v<^<<v<>>^^v><^^v<^v^<v^><<<v<<>^<><^vvv<><<v^<v><>^>v^v>v>^^<<<>^^>><>v>^v<^<>v>v><<vv<>^^>>>^vvv<^v><vv>v^<vv^v<vv^^vv<^v^<>v><<v<v><v<vv^v^vv^^^^vvv^v>^^>v<^^v>v>>>v>>>>vvv>^<^>>^v>^<v<>>vv><^>v>^>^^><vvvv>>>>^<<<<>^^v^<^^^v<<>>^v^<v^^<<<>>^v>vv^^v>>>>^<v>^^<v>v<<>^v^v^><>>^<v>v>v^><vv<^v^^>^>v>^v^><^>v<^v^vvv^^^<<<vv<^>><v<>>>vvv<v>v>^>^>><<>vv^^vv>v^>><^^>^^v><v<>vvv<>vv^^^^<^<vv>>^^v^<^>v^><^vv>>>^<^<<^^<^<><<^v<^<<>^><>v><vvv^>^><^<vvvv^^<<v<v<v<>v>><^v<v>v^vv<<>^v>>v^^^v>v<^^^<>vv>v^vv^>v<^vv><^v^^>^^vv>^^>>v><><vv><v>v^v>v<vv><^^^vv<>vv<v^^^>^^>v>^<^><>^^>vvv^>v<^<v^v^<<v><^^^<v>v>v^>v<><>v>^>v>>v<^v<<><>>>>^>v<v^v<<<v><<>>v>><<v><v>^>>^><^v><^^v<>v<^^>v^v<<<><^>><>vvv>vv<^>v>><v>>>^^>v<<<>v^v>^^^v^vv>vvv>>^><<vv<^v<<<>v^^>>^vv^<><<^v>^^>vv>>>v^>v>^>^vv^^>>v>
v>><v<^v<>^>>v<v>^>v<^>^<<>^vv<v><^^v^<^^<^<<^<^>v<><>v<<>v<>><><vv^^<v><^^><v^^<<^^<<>v>vvv>vv<>^v^<><^^v^>v>^^v<><vv<>>v><<vv><<>>>^^^<vv>>v<>^v^<vv^v>^^vvvv^^v^<^^><><><<^>^>v<<>^^v>vv><<<v^>^>^<^v<^v^vv^<vvv>>v<>^^<v^vvv<><<v><>>^v<^<>v>^^>v^<v>>^><>^^^>>>^>^<<^^>^v^>^vv><v<v<>v^<v<<^v^^^>^^<>>^>^^v>v<<<>>v<>v<^^>vv<^<vv^<^<v<<>^<>v>>><>vvv<>^>^<<>><>^>><<>^>>v>v>v<^v>^>>>^>v^^<^v>v<<><^<^^<^>^^>vv>>>>^^<^v>v^<<>^>>^>>>^>v<v^<<<vv^<^>^<<v<vv<><^>>>^^v>>^^^vv><v><v>^^<>>v^^>^>vvv<>v<^v<^<>^^^^v^>v^<v^>^^^<<^<v^v<><v>^v<v^^><<><<^>>v<>v>v>^<^^^<v>>^^v<>>>^vv><<>v^v><<>>v>>^>v>>><>v^>v<vv<^>^<^v><vv^><>v><><>^>vvv^vv^<v^vv<vv^>v^v><>^><^>vv<>>>v>^>^v<^<<v<^>^^>vv<><>>v<<><<>>v>vv^^>^^v^^>>>^>v>>>^^<<<^<<<v^<>>>v>><><^<<>v<<><v<>>v<v<<^<v^>>^>^<>^<<vv^vv^><v^<^<>>>vv>v^<^vv>>^v><>><>>>><>vv^v>vvv>>vv<<v<>v>v>><^vv^<><>^^<^<>^><>>v>v^v>v^>^>v^<^>v^v^^^<v>vv^<<<v>vv<v<^<^v<^^>><^>^v<<^v<vv<><^^v><^<>vv<>v>>^<^^>>vvvv^^^<>>v^>^^v<>v>vvv><v<<<vv^v^^v^^<^>^<vvv><<<<>^>^v^^>><><vvv<v<^<>^^>^
v<v^v>^>^^vv<>v>^><v>^v<<>>^>v<^vv>^<v^>>>><<vvvvv><^v<vv<^<<vv<><<>^vv^>^^^>>>>>>v^<v>v><><<^<>v<>^<v<>><>><>v>^<vv<><>v<<v>^^<>>^v<^<v>><^<v^vv>>v^vv^>v<<<<^v^v><^<^<>v^>^><>^^vv<^vv<>^<v^><>^<^>^^<vv^>^>^^^<vvvv^vv<vv<<v>^><v>v^vv^vv^><vvv^<v^^v^^<v<v><>^v><v<v^<>>><^^v^^>^^v<><^^^><vv>><v<<^<v>>vv>^^><><>v>>^^>>vv>^v<v<>v<^><vv><<v^<vv^>^>^^><^>>^^>^vv^v^^v<>v^<<v^^v<<^v^v>^^v<^<v<<<^>><v>>^^v><>^v^>^v<^^^^<>v^^v>^<v>^<<>><>>^^><vvv<<><^vv^^^v><v>^v<<>v>^<<v><<>^<>v<vv^vv<v^<>v>v>^^<>v<><>v>^<<>vv>><^<^<vv^<v^^<<<^^^>vvv><^v><>v>^<^>v<^v<<><^<vvvv^<v<<<^vv>v<v<v><^>>vv>^>>^>>>><<v^v^^<^v<^>vv<><^^<>v<vv>v^>v<^<><<<>vvv<>^vv^v^>v<v^>vv<><v^>v><>^^>v^>>>vv>><^^>v^^^><v>>v^<>>^vvv>^^v>vv>v>^^^^vv>>>^<><^>^v^v><><v>^^v<>>v^vv^>v^vv^<v^v<^v^^>v<<>^<<<vvv><^<<<<^><<<<<v^^>v^>^>>^vv<><<>vv><><>^v^>^>^v^^v<v><vv<<<>^^v><^<^<<<><>vv><v<^>v<^>v><v>^>>^<v<^^^><<^>vv^>v^<^>>>^<<v>v<>>>^<^<vv^^<>><<v><vv><v<^v><^^^<<>vv>v><^^>v<<v^v>^vv><>vvv<<^<>vv><v^^>>^vvv<>^^<>>v<<>^vv>>>>v>^^vv>>v<^<^>v<^
vvvv^<<^v<^vv^^><v>>^vvvvv^^^>^>^<>^><<<vv>>><^vv>>>vvv><^>v<^>^<vv^^^^^><v<>^>^>^<vv^>>v>vv<<>>^v<^^<><<v<><>><<><>>><v<v^<>>>v^<^>>>>>v^>^v>^v><^<>^v><>v^^<<><v^^^><<>^^vvvv><<v^>>^^<>v^>>^>^^<^><v<vvv^>vv^^><v^<<vv^>v<>>>>^>vv<>vv<^<v^v^^v<>^>^^>vv>^<<^^>>v>v>^^><<<v><<<<^^>>v<<vvv<>>^^vv<v>v^>>^vv><^<^>>^>>^<^>>^<>><^<<<<<^v<v^>^^vv>^vv>v<>>^v<^^^v^^v<><<<^^v>>v>>^<<><v>vvv^>^^<^>v^^>v>v^vv<^v^vv<^v>^>>^>v<>v^<vvvv>v><<v>><v>^^<^^<^vv>^vvv^v<v><<^v^>>>>><><v>^^^vv>^v^><<^>^^v<<<>v^<vvv>^<^^^><^v<^^><vvv>^>>v>vv>vv^^>>v><^v<>^v<^^^<<^>v^v>>v<^v><<>>^^v<v^^^v<^vv<v^^<><<<vvv<>^<v<vv^^^><<>><v<v^<<<v<<<<>>v>vv>vvvv<vvvv<>v<><>>>>^vvv<<vv><^^>>v^<<^><^v>><v<<><<<^v^>><vv<<>^<^^^v<>^<><^v>v>vv^^><^>>v<^^vv^v>>v<<^^<^>><vv^^<^^>>v^><^vv>v><vvv>^vv^<^><^<^>v>v>v^>>^vv<<^<>>>>v<^^<v><^v^<^vvv>v><>^^^^vv>>^>>v<^vvv>v<v^v>^^<v^>^v^v<<<<^<v<^<^>^^vv^v<^^v^>>^>v<><<><>^<v>>^<<^<>^<>><^vv><><<vv<<vv^v^<vv>^>v<^^><>v^<>v<^<>v>>^vv>v^v<^>v^><^^>>><<v><v>><>>v<v^>^v>v<v^><^>^^^<<<>v^><<v^^v>v^^^v^
^>v<v<v>><>>^vv>>>>^>^>><vv<>v>>><^>^><vv^<<>^<vv^>v>>^<^v^<^v^v<>>>><><<>>^^^v^^>>>vv<<<v<<^vv^>^>^<><v^><>>>vv^^<<v<vv^>^vv<><v>^<^^>v>v><<^vvv>>><<v^v>>v<^vv^v<<v^<^^v>vvv<<>>v>><>>v<>^^<<>>><^<^v^^^v<^<^>v><<>v<<^>><^<^>><vv^^v<^v<><<^^<>^v<>v^v><>^>>>^><>^^>v<>^<<^v>v>><^vv<<>^><>^<v>^<vv<><<<<>^<><^v^v>^<<^><v<<>>^>v<v^^^v<^><^<v<^^<>^^v><>><>>>v>><>^>><v<^v<vv><<<>><><>v^<v><<<>>>>^<>>^<<v<<v<>>>^^<<>v<v<^^v<v>v>>v>>v>><^>vv^v><^v>v^v<<^<vv<v^<>^<>v>><^<^v>v>v^<^v>v^>v^><<>>^>vv<^<>>>^v<^v<v^vv><<^>^^<>>v>^^v^vv>^^^^>>vv<<<v<^^><>^v^^^^>>^>^v^v^v<v<^v^vvv<<><>^<<>>vv^>>>>v><<v<v<>><v^vvv^v<>>^v<<<v^^<<>><^<^v^v<v>>>vvvv^vv><<><>>^<^vvv>>><^v<>>^v^^^<>>^^><<v^v>>^<^>>v><<>vv>><^v^vv<^^<<>v^v><^^<^<^^><>^v^^>v>v>^^<><v^<^^v<><v>>vv^v^>^v><<<^v>v>>^>v>v<^<>>v><^^<^v^v^<<vv><^^>^>v<>^^<v>vv<>>>>^><<>>vv<^^<v>>>^v>v<<v^>^>>>^^^v>v^^>>^^^>^v><^>vv>vv<>^><v>^>vv^>^<<<<v^>v^>^^vv<<>><><<^^<^^v^vvv<<^<<v^^^<^v^v>>v<>v^v><^v^>^>v^v^v^<><<vv>><<<v^<v^vv><^<^<^<>>>>v<vv>^vvv^>^v<^^<v>>^v><v
><v>>>^^>^v>vv^v^v^><^v<v<>vv^>>^>>vv><>vv^^>^><>^^v<v^><v><^^^v><>><<v<vvv<^><^><>^^v<>vv<v^<>^>^<^vv^^<^<>^>^v<vv^<<^^<<v>^>>vvv>^v<><vvv>>>>><<v^<^<<<^><^>^>v^^><<<v<v^<<v<>v><<>vvv<<<v>vv>vv^>^>><>>^>><v^<<v>^^><^v<<^<^>>^^>^vvv<<v>>^<>>^>^><v><^<>v<<<^><^^^>^^>>^<^<>>^^<<vvvv<>^>>^v<>^v^v<><v<vv^<^<^^>v<^>^<<<<<>^<^>><v^<v^^<<>^v^>^<<><><>^<<vv^<^v>v<><><v>^^v<v>v>>vv^>>><<><^^^><^<v^><^vvv<>v>>^<>>vv<v<<>^^><^^^^^^<vv>^><^^><>>>^<^^v<<v>v^<>>^v><^><v^^vv<>v>>^v^vv^>>^<^vv><><>^^<vv^^<vv^v^^^vv^<<^^^>v<vv><>^>^>vv<^^^^^^<vv^^<<>^v<v^<^>vv><>>><><>^<v>v^v^vvvvvv^^><<<<><^^^^>^<v<vv^v^>v^v<<>v<>^>>^<><^^>v<<v^<<<<^>v<>v<^<<v>v<vv^>^>>v<^^v<vv<^<^v^><>^<v^<<><<>^^>^>>^^v^v><^<>v^<>v<<><><v^>>v>vvvvv<>^<<><^v<<<><<<v>>^<^<<^><^>v>v<>^v<v>^<v^^^<<<vv^<v<^v^<>>>v<^^^^^><^v^v^<v^<v>v<v<>vv^vv<>vv<v>>vvv>><>^v>v^<vvvv>^><<v>vv^v<v>^v>v^><>^>v^>v>v<vvv<>v^>v<^>^vvv<<vvv^<v^>v^>><v^<<^>^><><v>^<>^v>v^vvvvvvv>v<>v^<>>>^^>v>vv^>v^>><<<><<vv^<>^vvv^>v^^>>>^>v<^v>^^<>v<^v^^><^v<vv>>^v<><vv^v<><
^v><v<^v^^v^>v><<>v^>vv>v^vv^<^^><<^<<<<>>>><^^>v><vv<vv<<^>><>>>>v^^^>v^v^v^vv<^vvv^><<v>v<<vvv<v>>v<^><vv^>v<v>v^<<<v^>^v><^^>^>^vv>v<<<>v><>><>v^v^>vv<v^>v^vv>vvvv<>>^>^vv<<<^^^^v^<>^^<v>^><v^^><^v>v<v>>><^>>vv>^^>>>v<v<v<^^vv^>^<>v<><v^><v>>v<^v^>v^v><<>v^^^^^^^v^>^^^<^vv<<^>><<vvv>^>^>v<v<<>^<><<>>^>vv>vv>^>v<vv<^^>>^>^v>^v>><<><^^^^<v^<>>>^v^<v>^v<>>>v<v<v<<>vv^v<v<><v<><vv>>v>v<vv>^<>vvv<<>>v^<v><><^v><^^^vv^v<<<>vv<<vv^v<v^>v>^^v^>>><v^><<<<<^^<^^><<v^v>^v<^<v^<<><v<^<><<v>^v^<<^^<><v>><v^>^^<<<><>v<v>>vvv<<>>><^<v>>^^v>^vv^>v^<<^^^^>>>v^^<>><^<><vv^>>^vvv<^v<<>>^><^^v^<<^^^^<v>>><<<v^v<>>^v>><v<>>vvv^>><^vvv>v>^v^^v<>><^>><^>><<^>>v><>^>>^>v^>v<v<<<>v^vv<^vv>>v<v><^vv>v<^^>v>v>v^v<v^vvv^>v^<^v<v<>v^>>^<>v><>^><<>><v<>vv>^^<><^<><><<<>^>^^vv<><vvv>^>>><^v^<><<<v>v>v<^>>v<><^<^<^>v>^<vv<v^>^^^>^><<^>>>v<v<v<v>v>>vvv^>v>v<<^>^v^<^^^<<<<<^<^^><v>v^<v<>>>><v>v^<><v>^^<vv<vvv<vv^^<><><^><v<><vv^^^<^<<<>^vv<<^<v>^v>><v<vvv<^^v>^v^^v^vv^v^^><v<v^<>^<^v^>v<vv>v<v>^>vvv^>^<v<^^><>>v<<<v
^>^v<<>^<v<v^^<v>>vvvv^<v^v><>v>>v^^v>>><>>v^<><^>v><<v^>^>>><>v>vv^<v^>>>^<^^<><><v<>v^^>v><v<<vvvvv<v><vv<<v<v^^v<>v<^v^<^^><^^<v^<v><<^<>^^vvvv>^v<>^^<^v<v^v><v>>vv><v^>^>v<^^<^^>>v^v^^^v>^v^>^>>^vv^v>^<v<<vv><<>^><^^^v>v^><>>v<v^<v^^v>v>><vv^<v><>v<>>vvv^><>><v<<vv^<<^<<^>>^^>v^v<<<>v>v<<v>^>v><><<^>><<^>^>v><v>v^<^v><<v<^>vv^<<vvv<vv<>^>>^<v><<>v^^>>>vv^>^<>^^<<^^><>^<>^^><<^^<><>><<>>^^^<^^>v<>^^>>^<><<<v^^v<v>^vv^>v<<^>v^>^<><<v<><<>><^^^>>^><^v^<^<vv>>>v<vvv^^^<^v>v>^^vv^<v<>>^vv<>><><^>v>^><><^v><v<v^v<<<<>vvv<<^>^^^v>v^>^>v>^>^^<>v<<^<^<^><vv<v^v<v<<>>^><<>v^^><<^<<<vv<>vv><^^>><>vv<^>^>>><<^v><<^>vvv<^>vv>>>^^vv<><<^><^><>^>v><<^>^^^<>v>v<vv>^><v>^>v^><>>^<v^><<<vv>^<^vv<<<^v^<>^<<>^>v>>><<^^v>>v<v^v<<<vv^v^v>>v^^>vv<v^vv^v<vv>v^<<^<^^^v>>^>^>>v^<v^>^^vv>v<^>>^<v^>^^v<^^>vv<^v><>>vv<>>^>v>vv^v^^^>^v^^>^<<^<<^>>v<v<<>vv<v<v<^^v<v^^v<>><<<v>^>>vv<v>^^^><vv^<<><>^<<v^<><><>^>^vvv>><<<v^<<v^^<<v<<^<v<^<<<><^vvv><<vvv<v<<<>^>^<>v<^^v><<^><^><>v><^<^<>vv^^<vv^v>v^^^<>><vv^>vvvv<v^
^v<>vv>v<v<vv>>>v^^>>^vv>v>^v^^v><><<^<>>^v^>v<v><^v>^v<>^>>>>^>v>>v^>^<^^>v^^^vvv^v>^>v^^^^vv^^><v<v<>^<v^<vvv^<^>v^<>><^<<<><^^^v^v>v^<><<>^<>^vv<vv<^^^<><^^v><>v><v>v<<^<^v>^v>vv^^>vv<><<^>^<<v>>>v^<v<<>vv^<<v>v>><^<<v>><^<vv<v>>>>^<<><^<v<>^<><>vv><>v>v<><>^^<vv^<>>>^^vv^v<>vv<>vv<^v^>v<v^^v>^>^<^>^<^>v<><^v<>v^>>^<v<^v<v>>>v<vvv<^^<vv>>v<<>v<><<><<>^^<<^<v>^^>v^v>>v^vvv^<^>^v^^>^v>>^v^v^^^vv^^<<>^<<^<<v^vv>^>>^<<<^>vvvv<<>>>^<<>vvv^v>^>vv<<^>^>vv<vv>>v<v><vvv^^v^<<><><<^^^^^v<^<v^^^^vv<^>>><v>vvvvv^>^>>v<^>><>v<vv><^<<<v>v^<^>^^^<>>^^v><<>v<>v<^^<>>^><>>>^v^^v<<<<^<<<v^^v>^>v<>v>>^>v>^^<v>><<><<^>v^^^>^<^>v>v^>v<<^v<^<^v<><>>^>v^<<v>>^><<<^<<vvv<<vv><^>^>>>>>vv^v<v<^<v^<<<v<>v<vv>^>>>v>>^<<>>>>>><>vv>><vvv<><v<v^^>vv^<^>>v<>>^<>^v<>>v<>><^>^^^^<>v<v^>^^vvv>^^><^v>v^v<v<>>>>v><^^>^<><>>v^<^^^<^<<^v^v^vv>>v^<<^>^<>^^v^>^>v^^^>^^^<vvv<<<>v>><<>>^vv^^v^^><<>^>^>>^vv^v>^^<>^v^^^<>^v<^>v^^^><<v^^^>>^><<<^v<^v^v>v^>^<<><vv<<>^>^<v<^v<^><<^>v^<v<<>>><>^v^>v^^<^<vv><><><<^v<<<><v>>vv>^>^><"""


Direction = Point

def _get_command(char: str) -> Direction:
    if char == '<':
        return Direction(row_id=0, column_id=-1)
    if char == '>':
        return Direction(row_id=0, column_id=1)
    if char == 'v':
        return Direction(row_id=1, column_id=0)
    if char == '^':
        return Direction(row_id=-1, column_id=0)
    raise ValueError

def parse_input(input: str) -> tuple[Field, list[Direction]]:
    lines = input.split('\n')
    for i, line in enumerate(lines):
        rows = []
        if line == '':
            for line in lines[:i]:
                row = []
                for c in line:
                    if c == '#':
                        row += ['#', '#']
                    elif c == 'O':
                        row += ['[', ']']
                    elif c == '@':
                        row += ['@', '.']
                    elif c == '.':
                        row += ['.', '.']
                    else:
                        raise ValueError
                rows.append(row)
            field = Field(rows)
            commands = [_get_command(c) for c in ''.join(lines[i + 1:])]
            return field, commands
    raise ValueError


field, commands = parse_input(input)

class Warehouse:
    def __init__(
            self,
            field: Field,
            robot_char: str = '@',
            box_char_left: str = '[',
            box_char_right: str = ']',
            wall_char: str = '#',
            empty_char: str = '.',
            ):
        self.field = field
        self.robot_char = robot_char
        self.robot_point: Point = None
        self.wall_char = wall_char
        self.box_char_left = box_char_left
        self.box_char_right = box_char_right
        self.empty_char = empty_char
        for point in field:
            if field[point] == self.robot_char:
                self.robot_point = point
                break

        if self.robot_point is None:
            raise ValueError

    def _draw(self) -> None:
        for row in self.field.rows:
            print("".join(self.field[p] for p in row))

    def _point_to_direction_char(self, p: Point):
        if p == Point(1, 0):
            return 'v'
        if p == Point(-1, 0):
            return '^'
        if p == Point(0, 1):
            return '>'
        if p == Point(0, -1):
            return '<'

    def process_commands(self, directions: list[Direction], debug: bool = False) -> None:
        for i, direction in enumerate(directions):
            to_move = deque([self.robot_point])
            next_point = self.robot_point + direction
            points_to_check = deque([next_point])
            if debug:
                self._draw()
                print(i, self._point_to_direction_char(direction))

            while points_to_check:
                point = points_to_check.popleft()
                char = self.field[point]
                match char:
                    case self.wall_char:
                        break
                    case self.box_char_left:
                        other_side = point + Direction(0, 1)
                        next_point = point + direction
                        if next_point not in to_move and next_point not in points_to_check:
                            points_to_check.append(next_point)
                        if other_side not in to_move and other_side not in points_to_check:
                            points_to_check.append(other_side)
                        to_move.appendleft(point)
                    case self.box_char_right:
                        other_side = point + Direction(0, -1)
                        next_point = point + direction
                        if next_point not in to_move and next_point not in points_to_check:
                            points_to_check.append(next_point)
                        if other_side not in to_move and other_side not in points_to_check:
                            points_to_check.append(other_side)
                        to_move.appendleft(point)
            else:
                while to_move:
                    point = to_move.popleft()
                    move_to = point + direction
                    self.field[point], self.field[move_to] = self.field[move_to], self.field[point]
                self.robot_point = self.robot_point + direction
        if debug:
            self._draw()


    def _get_box_gps(self, point: Point) -> int:
        return 100 * point.row_id + point.column_id

    def get_gps(self) -> int:
        res = 0
        for point in self.field:
            if self.field[point] == self.box_char_left:
                res += self._get_box_gps(point)
        return res

w = Warehouse(field=field)
w.process_commands(commands)
print(w.get_gps())
