# Bandit

High-level, you can think of Bandit as a linter for security.

More specifically, Bandit is a "static application security testing" (SAST) tool. This means that it goes through our code and naively attempts to bring forth potential security holes in the code. A keyword here is "naively" -- Bandit tripping an error does not necessarily mean that there is a security hole, but rather that the code looks as though it could be a security hole. Inversely, a passing Bandit run does not ensure that our codebase is free of security holes; rather, this is a tool to help us implement best practices.

For more information on how to use this tool, please refer to our [documentation](https://app.nuclino.com/Perch/Engineering/Bandit-and-Security-e6e65aa9-9574-434a-bf26-73da5075d118)
