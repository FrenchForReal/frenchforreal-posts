import json
cube = """Method|Cube notation: read any algorithm (R U R' U')
Method|Beginner step 1: the white cross (daisy trick)
Method|Beginner step 2: white corners with R U R' U'
Method|Beginner step 3: middle layer, edge goes right (U R U' R' U' F' U F)
Method|Beginner step 3: middle layer, edge goes left (U' L' U L U F U' F')
Method|Beginner step 4: yellow cross (F R U R' U' F')
Method|Beginner step 5: match the yellow edges (R U R' U R U2 R')
Method|Beginner step 6: place the yellow corners (U R U' L' U R' U' L)
Method|Beginner step 7: twist the yellow corners (R' D' R D, repeat)
Recap|The whole beginner method on one page
Fact|43,252,003,274,489,856,000 possible positions
Quiz|Which step of the beginner method is this cube at?
Mistake|Turning the whole cube during step 7 (keep the cube still, only turn U)
Tip|How to hold the cube: thumbs on the front, fingers behind
Fact|God's number is 20: every position can be solved in 20 moves or fewer
Pattern|Checkerboard pattern (M2 E2 S2)
Algorithm|The 'sexy move' R U R' U' and why it is everywhere
Algorithm|The 'sledgehammer' R' F R F'
Quiz|How many times must you repeat R U R' U' to get back to solved? (6)
Tip|Why the cross goes on the bottom
Troubleshoot|Step 2: white sticker facing up on a corner
Troubleshoot|Step 3: edge stuck in the wrong slot of the middle layer
Troubleshoot|Step 4: dot, L-shape and line, which case are you in?
Troubleshoot|Step 7: the cube looks scrambled in the middle of the algorithm, that is normal
Pattern|Cube in a cube pattern
Fact|The cube was invented by Erno Rubik in 1974 and first called the Magic Cube
Tip|Speedcube vs old cube: what a smoother cube changes (no brand)
Finger tricks|U and U' with the index finger
Finger tricks|R and R' with the wrist
Algorithm|Sune: R U R' U R U2 R'
Algorithm|Anti-Sune: R U2 R' U' R U' R'
Quiz|Sune or Anti-Sune? Recognize the case
CFOP|What speedcubers do differently: the CFOP method
CFOP|Cross, F2L, OLL, PLL explained in one picture
F2L|F2L idea: pair a corner with its edge and insert them together
F2L|F2L basic case: pair already made on top
F2L|F2L basic case: corner and edge apart on top
F2L|F2L: corner with the white sticker facing up
Quiz|F2L: where does this pair go?
OLL|2-look OLL step 1: orient the edges (F R U R' U' F' and f R U R' U' f')
OLL|2-look OLL step 2: the 7 corner cases at a glance
OLL|OLL H case: R U2 R' U' R U R' U' R U' R'
OLL|OLL Pi case
OLL|OLL headlights and bowtie cases
PLL|2-look PLL step 1: corners first
PLL|PLL T-perm: R U R' U' R' F R2 U' R' U' R U R' F'
PLL|PLL Ua-perm
PLL|PLL Ub-perm
PLL|PLL H-perm: M2 U M2 U2 M2 U M2
PLL|PLL Z-perm
PLL|PLL Y-perm
Quiz|Name this PLL
Recap|Day 50: your progress map from beginner to CFOP
Fact|The first world championship was held in Budapest in 1982
Concept|26 visible pieces: 6 centers, 12 edges, 8 corners
Concept|Centers never move relative to each other
Concept|Why you can never swap just two edges
Tip|Look ahead: slow down to go faster
Tip|How to practice: timed solves and average of 5
Speed|What TPS (turns per second) means
Tip|Plan your cross during the 15 seconds of inspection
Drill|Cross on the bottom drill
Quiz|How many moves does this cross need?
Pattern|Six spots pattern
Myth|Myth: you need to be a genius to solve it
Myth|Myth: everyone who solves it has memorized hundreds of algorithms
Algorithm|Niklas: R U' L' U R' U' L
Algorithm|A-perm
Algorithm|J-perm
Algorithm|Jb-perm
Quiz|What happens if you do Sune 6 times? (back to start)
Concept|Every corner can be twisted 3 ways, every edge flipped 2 ways
Puzzles|2x2, 4x4, Pyraminx, Megaminx: what changes
Puzzles|Solve a 2x2 with the algorithms you already know
Tip|Cleaning and tensioning your cube
Recap|Beginner method recap in 5 slides
Mistake|Memorizing algorithms without understanding them
Speed|Roadmap: from 2 minutes to 1 minute
Speed|Roadmap: from 1 minute to 30 seconds
Quiz|One move fixes this cube: which one?
Challenge|One-handed solving tips
Challenge|7-day practice plan
F2L|F2L: using an empty slot
F2L|F2L: avoid rotating the cube
OLL|Recognize Sune vs Anti-Sune from the sides
PLL|PLL recognition: headlights
PLL|PLL recognition: bars
Quiz|OLL or PLL?
Fact|The cube was released worldwide in 1980
Recap|The 6 algorithms of the beginner method
Quiz|Complete the algorithm: R U R' U ...
Troubleshoot|How to get unstuck when step 7 goes wrong
Speed|Inspection habits of fast solvers
Pattern|Checkerboard on two faces
Algorithm|T-perm finger tricks
Tip|How to learn a new algorithm in 3 days
Concept|Why any algorithm repeated enough times comes back to the start
Quiz|Spot the mistake in this solve
Recap|What you learned in 100 days
Milestone|Day 100: thank you and what comes next"""
math_ = """Multiplication|Multiply any 2-digit number by 11 in 2 seconds
Squares|Square any number ending in 5
Multiplication|Multiply any number by 5 in one step (halve, then x10)
Multiplication|The x9 trick on your fingers
Multiplication|Multiply by 9 for any number (x10 minus the number)
Division|Divide by 5 in one step (double, then /10)
Percentages|Any tip in seconds: 10%, then halves
Percentages|x% of y = y% of x (8% of 50 = 50% of 8)
Addition|Add from left to right
Subtraction|Subtract by rounding first
Multiplication|x4 = double, then double again
Multiplication|x25 = /4 then x100
Multiplication|x12 = x10 + x2
Multiplication|x15 = x10 + half of it
Divisibility|Divisible by 3? Add the digits
Divisibility|Divisible by 9? Add the digits
Divisibility|Divisible by 4? Look at the last two digits
Divisibility|Divisible by 11? Alternate + and -
Quiz|Quiz: x11 and squares ending in 5
Visual proof|1 + 3 + 5 + ... = n squared
Visual proof|1 + 2 + ... + n = n(n+1)/2
Story|The famous story of young Gauss adding 1 to 100 (5050)
Squares|Squares near 50: 47 squared in your head
Squares|Squares near 100: 97 squared = 9409
Multiplication|Multiply two numbers near 100 (97 x 96)
Multiplication|Difference of squares: 47 x 53 = 50 squared - 3 squared
Multiplication|x99 and x101
Multiplication|Doubling and halving: 16 x 25
Checking|Check any multiplication by casting out nines
Fractions|1/7 = 0.142857142857... the cycle
Number magic|The 1089 trick
Number magic|Kaprekar's constant 6174
Percentages|+10% then -10% does not bring you back
Money basics|The rule of 72: how long to double
Conversions|Celsius to Fahrenheit in your head
Conversions|Kilometres to miles with Fibonacci numbers
Percentages|A 20% tip in one step
Percentages|30% off then 20% off is not 50% off
Paradox|The average speed trap (60 and 40 is not 50)
Probability|The birthday paradox: 23 people
Probability|The Monty Hall problem
Squares|Squares ending in 1 (41 squared)
Multiplication|Multiply numbers from 11 to 19 in your head
Multiplication|x11 for 3-digit numbers
Roots|Estimate a square root in seconds
Primes|Is it prime? 3 quick checks
Quiz|Week recap quiz
Visual proof|Why negative x negative = positive
Visual proof|The area model for multiplication
Milestone|Day 50: the 10 best tricks on one page
Division|n/9 = 0.nnn...
Fractions|Multiples of 1/11: 0.0909...
Powers|Powers of 2 up to 1024
Powers|2^10 is about 1000
Geometry|Pythagorean triples: 3-4-5 and friends
Puzzles|The clock angle problem
Calendar|Why your birthday moves one weekday each year
Calendar|The real leap year rule (100 and 400)
Infinity|0.999... = 1
Rules|Why you can't divide by 0
Visual proof|Angles of a triangle add up to 180 degrees
Visual proof|Area of a circle by unrolling it
Pi|22/7 and other approximations of pi
Fibonacci|Fibonacci and the golden ratio
Counting|The handshake problem: n(n-1)/2
Counting|How many squares on a chessboard? (204)
Powers|Rice on a chessboard: 2^64 - 1 grains
Powers|Fold a paper 42 times and reach the Moon
Estimation|Fermi estimation: how many piano tuners?
Subtraction|Subtract from 1000: all from 9, the last from 10
Multiplication|x75 = 3/4 x 100
Division|/25 = x4 then /100
Squares|Square any 2-digit number with (a+b) squared
Multiplication|Same tens, units add to 10: 43 x 47 = 2021
Multiplication|Same units, tens add to 10: 37 x 77
Multiplication|x5 for even numbers by halving
Percentages|35% = 25% + 10%
Fractions|Fraction to percent cheat sheet
Fractions|Compare two fractions by cross multiplying
Fractions|Add two fractions fast
Divisibility|Divisible by 7: double the last digit and subtract
Divisibility|Divisible by 6 and by 8
Parity|Odd + odd = even, visually
Puzzles|Digit sum puzzles
Puzzles|The 3x3 magic square (every line = 15)
Number magic|142857 x 2, 3, 4, 5, 6: the same digits rotate
Number magic|37 x 3 = 111, 37 x 6 = 222...
Number magic|12345679 x 9 = 111111111
Number magic|111111111 squared = 12345678987654321
Quiz|The hardest mix quiz
Challenge|10-second challenge
Logic|Find the fake coin among 9 in 2 weighings
Probability|Coin flip streaks are more common than you think
Probability|Why 7 is the most common sum of two dice
Puzzles|An ages puzzle
Visual|Negative numbers on the number line
Multiplication|Multiply by 1.5 in your head
Percentages|Find the original price after a discount
Recap|The top 10 tricks of these 100 days
Milestone|Day 100: thank you and a final challenge"""
for name, txt in [("solvethecube", cube), ("mathacks", math_)]:
    rows = [l.split("|", 1) for l in txt.strip().split("\n")]
    assert len(rows) == 100, (name, len(rows))
    plan = [{"day": i + 1, "category": c, "topic": t, "status": "published" if i == 0 else "todo"} for i, (c, t) in enumerate(rows)]
    json.dump(plan, open(f"{name}/plan_100.json", "w"), indent=1, ensure_ascii=False)
    print(name, len(plan))
