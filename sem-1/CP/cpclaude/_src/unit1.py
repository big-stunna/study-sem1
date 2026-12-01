import sys; sys.path.insert(0, '/home/sleepy/STUDY:)/sem-1/CP/cpclaude/_src')
from lib import *
s = []

# ------------------------------------------------------------------ 1
s += H1('1. Introduction to Problem Solving with Computers')
s += [P('A computer is a very fast, very obedient but completely literal-minded machine. It cannot think on its own: it can only follow instructions exactly as they are given. <b>Problem solving with a computer</b> therefore means taking a real-world problem (for example "find the average marks of a student") and turning it into a precise, unambiguous sequence of instructions that a machine can execute.')]
s += [H2('1.1 The four functional units of hardware')]
s += [P('<b>1. Central Processing Unit (CPU)</b> – the "brain" of the computer. It has three parts:')]
s += BUL(['<b>Control Unit (CU)</b> – fetches an instruction from memory, decodes it and sends control signals that tell the other parts what to do.',
          '<b>Arithmetic Logic Unit (ALU)</b> – actually performs the arithmetic (+, −, ×, ÷) and logical (AND, OR, NOT, comparisons) operations.',
          '<b>Registers</b> – very small, very fast memory locations <i>inside</i> the CPU holding data/instructions temporarily (Accumulator, Program Counter, Address Register, Instruction Register). Modern CPUs use 64-bit registers.'])
s += [P('<b>3. Input unit</b> – captures data/instructions from the user (keyboard, mouse, scanner) and converts them into binary signals. <b>4. Output unit</b> – converts the computer\'s binary results back into human-readable form (monitor, printer, speaker).')]
s += TABLE([['Memory', 'Volatile?', 'Writable?', 'How it is erased / used'],
            ['RAM', 'Yes', 'Yes (read-write)', 'Working memory of running programs'],
            ['ROM', 'No', 'No (read only)', 'Holds BIOS / firmware'],
            ['PROM', 'No', 'Once', 'Programmed once by the user, cannot be erased'],
            ['EPROM', 'No', 'Yes', 'Erased with UV light, then reprogrammed'],
            ['EEPROM', 'No', 'Yes', 'Erased electrically; used in embedded systems']], [1.1, 1, 1.4, 3.3])
s += [H2('1.2 Computer software')]
s += [P('A <b>program</b> is a set of instructions arranged in a sequence to solve a problem; <b>software</b> is a collection of executable programs. A programmer writes <b>source code</b> in a programming language, and a <b>compiler</b> converts it into <b>object code</b> (machine instructions the hardware understands).')]
s += TABLE([['Type', 'Description', 'Examples'],
            ['System software', 'Lets the hardware run properly; interface between hardware and application software', 'OS, BIOS, compiler, loader'],
            ['BIOS', 'First code run on power-on; performs POST (Power-On Self Test), initialises devices and loads the OS', 'Stored in a ROM chip on the motherboard'],
            ['Operating system', 'Manages CPU, memory and I/O devices efficiently', 'Windows, Linux, macOS, Android'],
            ['System development software', 'Environment to build application software', 'Editors, compilers, interpreters, linkers'],
            ['Application software', 'Does specific user tasks. <i>General purpose</i> (MS Office, browsers) or <i>specific purpose</i> (banking, payment apps, media players)', 'MS Office, games, banking apps']], [1.5, 3.6, 2.2])
s += RECALL(['CPU = CU + ALU + Registers.', 'RAM is volatile; ROM is non-volatile (BIOS lives in ROM).', 'EPROM is erased by UV light, EEPROM electrically.',
             'System software manages the hardware; application software serves the user.', 'Basic computer cycle: Input → Process (CPU) → Output.'])
# ------------------------------------------------------------------ 2
s += H1('2. Programming Languages — Four Generations')
s += [P('Programming languages are the primary tool for creating software. Over time they have moved from being close to the hardware to being close to human language. There are four generations.')]
s += TABLE([['Generation', 'Style', 'Advantages', 'Disadvantages'],
            ['1GL – Machine language', 'Binary 0s and 1s (ON/OFF states)', 'Fastest execution – no translation needed; very little memory', 'Extremely hard to write and debug; not portable between machines'],
            ['2GL – Assembly language', 'Mnemonics: ADD, CMP, MUL', 'Easier than machine code; still efficient and fast', 'Needs an assembler; not portable; unsuitable for large applications'],
            ['3GL – High-level language', 'English-like statements: C, C++, Java, FORTRAN, COBOL, BASIC', 'Portable; programmer thinks about logic, not hardware; less error-prone', 'Must be compiled or interpreted before execution'],
            ['4GL – Very high-level language', 'Near natural language: SQL, Python, MATLAB, SAS', 'Very few lines of code; non-procedural ("what", not "how"); high productivity', 'Still evolving; costlier to run; may execute slower']], [1.5, 1.7, 2.1, 2.1])
s += NOTE('<b>Procedural</b> language: the programmer specifies every step – <i>how</i> to do the task. <b>Non-procedural</b> language (4GL): the programmer specifies only the goal – <i>what</i> is wanted – and the system works out how. Example (SQL): `SELECT * FROM students WHERE marks > 90;` does not say how to search the table.')
s += RECALL(['1GL = binary; 2GL = mnemonics (assembly); 3GL = English-like (C, Java); 4GL = SQL, Python.', 'Assembly needs an assembler; high-level languages need a compiler or interpreter.', 'Machine language is fastest but not portable; 4GLs need the fewest lines but cost most to run.', 'C is a 3GL: high-level, procedural, compiled.'])

# ------------------------------------------------------------------ 3
s += H1('3. Programming Paradigms')
s += [P('A <b>programming paradigm</b> is a style or underlying philosophy of how you instruct the computer: it guides how a program is designed and implemented.')]
s += [H2('3.1 Imperative vs declarative')]
s += TABLE([['Basis', 'Imperative', 'Declarative'],
            ['Approach', 'Tells HOW to do it, step by step', 'Tells WHAT result is wanted'],
            ['State', 'Changes program state via assignments', 'No or minimal mutable state'],
            ['Control flow', 'Explicit: loops and conditionals', 'System decides the execution flow'],
            ['Examples', 'C, FORTRAN, Pascal, BASIC', 'Haskell, Erlang, Lisp, SQL, ML']], [1.2, 2.8, 2.8])
s += [H2('3.2 Procedural vs object-oriented vs functional')]
s += TABLE([['Basis', 'Procedural', 'Object-oriented (OOP)', 'Functional'],
            ['Basic unit', 'Procedure / function', 'Object (instance of a class)', 'Pure mathematical function'],
            ['Focus', 'Sequence of steps (HOW)', 'Data and behaviour together', 'Evaluating expressions (WHAT)'],
            ['Design', 'Top-down', 'Bottom-up', 'Function composition'],
            ['Data', 'Separate from functions; often global', 'Encapsulated inside objects', 'Immutable; never changed in place'],
            ['Reuse', 'Function libraries', 'Inheritance + polymorphism', 'Higher-order functions'],
            ['Loops', 'for, while', 'for, while', 'Recursion, map/filter/reduce'],
            ['Security', 'Low – global data accessible', 'High – private/public access', 'High – immutability'],
            ['Languages', 'C, Pascal, FORTRAN', 'C++, Java, Python, C#', 'Haskell, Lisp, Erlang, F#']], [1, 2, 2, 2])
s += [H3('Why C is a procedural language')]
s += BUL(['A program is a collection of functions; execution starts at `main()`.', 'Top-down design: a large problem is broken into smaller functions.', 'There are no classes, objects, inheritance or polymorphism built in.', '`struct` holds data only – no methods are attached to it.', 'Control is structured: sequence, `if`/`switch`, loops.'])
s += CODE('''
#include <stdio.h>

int area(int l, int b) { return l * b; }   /* a procedure */

int main(void) {
    printf("%d\\n", area(4, 5));
    return 0;
}
''', run=True, label='Procedural style in C')
s += RECALL(['Imperative = HOW; declarative = WHAT.', 'Procedural: top-down, functions, data separate (C, Pascal).', 'OOP: objects bundle data and methods; encapsulation, inheritance (Java, C++).', 'Functional: immutable data, recursion, pure functions (Haskell).', 'C = procedural + imperative + 3GL.'])
# ------------------------------------------------------------------ 4
s += H1('4. Assembler, Compiler, Interpreter, Linker and Loader')
s += [P('A computer only understands machine language, so every program written in any other language must be <b>translated</b>. Three kinds of translators exist, followed by two helper programs, the linker and the loader.')]
s += BUL(['<b>Assembler</b> – translates assembly language (mnemonics) directly into machine language / object code.',
          '<b>Compiler</b> – translates the <i>entire</i> high-level source program into machine code in one go, before execution. It checks the whole program first; if there are errors it lists them all and produces nothing, otherwise it produces an executable. Compiled programs usually run faster.',
          '<b>Interpreter</b> – translates and executes the source <i>line by line</i> without producing a stand-alone executable. Easier to debug interactively, but usually slower because the translation is repeated on every run.'])
s += TABLE([['Basis', 'Compiler', 'Interpreter'],
            ['Translation unit', 'Entire program at once', 'One statement at a time'],
            ['Output', 'Separate executable file (.exe / a.out)', 'No file – executes in place'],
            ['Speed of execution', 'Fast (translated once)', 'Slower (translated on every run)'],
            ['Error reporting', 'All errors listed at the end; nothing runs until fixed', 'Stops at the first error; earlier lines already executed'],
            ['Memory', 'More during compilation (object code is stored)', 'Less – no object code stored'],
            ['Source needed to run?', 'No – only the executable is distributed', 'Yes – source must be present'],
            ['Debugging', 'Harder', 'Easier (line by line)'],
            ['Examples', 'C, C++ (GCC, Clang, Turbo C)', 'Python, Ruby, BASIC, JavaScript']], [1.5, 3, 3])
s += NOTE('Java uses both: `javac` compiles source to <i>bytecode</i>, and the JVM interprets / JIT-compiles the bytecode.')
s += [H2('4.1 Linker and loader')]
s += BUL(['<b>Linker</b> – large programs are split into modules. Each module is compiled to object code (.o); the linker combines all object files <i>and</i> the library code they need into one single executable. It resolves external references (where is `printf` defined?). Static linking embeds library code in the exe; dynamic linking links it at run time (.dll / .so). A missing library gives a link error such as <i>undefined reference to sqrt</i>. The compiler normally invokes the linker automatically as its last step.',
          '<b>Loader</b> – copies the executable (and the libraries it needs) from secondary storage into main memory, sets up the stack, resolves memory addresses and transfers control to `main()`. Only then can the CPU fetch and execute instructions.'])
s += TABLE([['Stage', 'Input → Output', 'Command'], ['Pre-process', '.c → .i (expand macros and headers)', 'gcc -E hello.c -o hello.i'], ['Compile', '.i → .s (assembly)', 'gcc -S hello.i -o hello.s'],
            ['Assemble', '.s → .o (object code)', 'gcc -c hello.s -o hello.o'], ['Link', '.o + libraries → executable', 'gcc hello.o -o hello'], ['Load & run', 'executable → RAM → CPU', './hello']], [1.2, 3.2, 2.6])
s += RECALL(['Assembler: assembly → machine code; compiler: HLL → executable; interpreter: line by line.', 'Compiler: fast run, errors listed together; interpreter: slow run, stops at first error.', 'Linker joins object files and libraries; loader puts the exe in RAM and starts it.', 'Build chain: Preprocess → Compile → Assemble → Link → Load.'])
# ------------------------------------------------------------------ 5
s += H1('5. Process of Programming')
s += [P('Writing a program is not just typing code. The work is divided into two phases: the <b>problem-solving phase</b> (produce an ordered sequence of steps – the algorithm) and the <b>implementation phase</b> (code the algorithm in a real programming language and make it work).')]
s += TABLE([['Step', 'Name', 'What to do'],
            ['1', 'Define and model the problem', 'Identify inputs, outputs, constraints and formulas; clarify exactly what is asked. (Real problems such as the Indian Railways reservation system are huge – in this course problems are defined precisely and kept simple.)'],
            ['2', 'Design the algorithm', 'Break the problem into sub-tasks; write ordered steps top-down; check the logic'],
            ['3', 'Represent the solution', 'Draw a flowchart (visual) or write pseudocode (structured English)'],
            ['4', 'Code', 'Translate the algorithm into C, following the syntax rules'],
            ['5', 'Compile and execute', 'Run the compiler, fix syntax errors, get the executable and run it'],
            ['6', 'Test and debug', 'Test with normal, boundary and invalid data; fix logical and run-time bugs'],
            ['7', 'Document', 'Add comments; write a usage guide for other programmers'],
            ['8', 'Maintain', 'Update the program when requirements change or new bugs are found']], [0.5, 2, 5.3])
s += [H2('5.1 Pseudocode')]
s += [P('<b>Pseudocode</b> is an artificial, informal language very close to everyday English. It lets programmers develop an algorithm without worrying about exact programming syntax. There is no single fixed syntax (some organisations keep a house style), it cannot be executed, and it is language-independent – it bridges the gap between the algorithm and the actual code.')]
s += CODE('''
Input a set of 4 marks
Calculate the average by summing and dividing by 4
If average is below 40
    Print "FAIL"
Else
    Print "PASS"
End
''', label='Pseudocode – final grade of a student (pass mark = 40)')
s += RECALL(['8 steps: Define → Algorithm → Pseudocode/Flowchart → Code → Compile → Test → Document → Maintain.', 'Pseudocode is English-like, has no syntax rules and is language-independent.', 'Test with normal, boundary and invalid data.', 'Maintenance = modifying the program after deployment.'])

# ------------------------------------------------------------------ 6
s += H1('6. Algorithms')
s += [P('An <b>algorithm</b> is a finite, ordered set of well-defined, unambiguous steps that solves a problem. It is universal – independent of any programming language – and it is written <i>before</i> coding begins. It should not contain actual computer code; it should be generic enough to be implemented in many languages.')]
s += [H2('6.1 Qualities of a good algorithm')]
s += TABLE([['Property', 'Meaning'],
            ['Input', 'Takes zero or more well-defined inputs'], ['Output', 'Produces at least one output – the answer'],
            ['Definiteness', 'Every step is precise and unambiguous ("add 5 to X", not "add a little")'], ['Finiteness', 'Must terminate after a finite number of steps – no infinite loops'],
            ['Effectiveness', 'Each step is basic enough to be done by hand in finite time'], ['Correctness', 'Gives the correct output for every valid input'],
            ['Generality', 'Solves a whole class of problems, not one specific case'], ['Efficiency', 'Uses minimum time and memory – the most effective method among possible ways'],
            ['Language independence', 'Can be implemented in any programming language'], ['Simplicity', 'Easy to read, modify and maintain']], [1.6, 5.6])
s += [H2('6.2 Algorithm examples')]
s += ALGO_FLOW('Add two numbers', ['Step 1: Start', 'Step 2: Read A, B', 'Step 3: SUM = A + B', 'Step 4: Print SUM', 'Step 5: Stop'], [('start', 'START'), ('io', 'Read A, B'), ('proc', 'SUM = A + B'), ('io', 'Print SUM'), ('stop', 'STOP')])
s += ALGO_FLOW('Student grade (average of 4 subjects, pass = 40)', ['Step 1: Input M1, M2, M3, M4', 'Step 2: Grade = (M1+M2+M3+M4)/4', 'Step 3: If (Grade < 40)', '    Print "FAIL"', '  else', '    Print "PASS"', 'Step 4: Stop'], [('start', 'START'), ('io', 'Read M1..M4'), ('proc', 'Grade = (M1+..+M4)/4'), ('if', 'Grade < 40 ?', 'Print FAIL', 'Print PASS'), ('stop', 'STOP')])
s += ALGO_FLOW('Factorial of N', ['Step 1: Input N', 'Step 2: PROD = 1, COUNT = 1', 'Step 3: If (COUNT <= N)', '    PROD = PROD * COUNT', '    COUNT = COUNT + 1', '    Repeat Step 3', '  else Print PROD', 'Step 4: Stop'],
               [('start', 'START'), ('io', 'Read N'), ('proc', 'PROD = 1, COUNT = 1'), ('loop', 'COUNT <= N ?', [('proc', 'PROD = PROD * COUNT'), ('proc', 'COUNT = COUNT + 1')]), ('io', 'Print PROD'), ('stop', 'STOP')])
s += TABLE([['Basis', 'Algorithm', 'Program'],
            ['Stage', 'Design stage – written first', 'Implementation – written after the algorithm'],
            ['Language', 'Natural language / pseudocode; language-independent', 'A specific language (C, Java) with strict syntax'],
            ['Execution', 'Cannot be executed by a computer directly', 'Compiled / interpreted and executed'],
            ['Termination', 'Must always terminate (finiteness)', 'May run indefinitely (OS, web server)'],
            ['Errors', 'No syntax errors (informal)', 'Must be free of syntax errors to compile'],
            ['Hardware / OS', 'Independent', 'Depends on compiler, OS, hardware']], [1.2, 3, 3])
s += RECALL(['5 essential properties: input, output, definiteness, finiteness, effectiveness.', 'Algorithm = language-independent design; program = language-specific implementation.', 'An algorithm must terminate; a program (e.g. a server) may run forever.', 'The algorithm is written at the design stage, before coding.'])
# ------------------------------------------------------------------ 7
s += H1('7. Flowcharts')
s += [P('A <b>flowchart</b> is a graphical representation of an algorithm. It uses standard symbols (boxes of different shapes) joined by arrows to show the order of operations and the control flow.')]
s += TABLE([['Symbol', 'Name', 'Use'],
            ['Oval / rounded rectangle', 'Terminal', 'Start or Stop of the flowchart'],
            ['Parallelogram', 'Input / Output', 'Read input from the user or print output'],
            ['Rectangle', 'Process', 'Calculations and assignments (SUM = A + B)'],
            ['Diamond', 'Decision', 'A condition check with Yes/No (True/False) exits'],
            ['Arrow', 'Flow line', 'Shows the direction of control flow'],
            ['Circle', 'Connector', 'Joins parts of a flowchart, e.g. across pages']], [2, 1.5, 3.7])
s += [H2('7.1 The four basic structures')]
s += TABLE([['Structure', 'Description', 'C equivalent'],
            ['Sequence', 'Steps executed one after another', '`a = 1; b = 2; c = a + b;`'],
            ['Decision (selection)', 'One of two paths chosen by a condition', '`if (cond) {...} else {...}`'],
            ['Repetition (loop)', 'Steps repeated while a condition holds', '`for`, `while`, `do-while`'],
            ['Case', 'One of several paths chosen by the value of a variable', '`switch-case`']], [1.6, 3.2, 2.4])
s += [H2('7.2 Flowchart + algorithm + C program')]
s += CODE('''
#include <stdio.h>

int main(void) {
    int n, sum = 0, i = 1;
    scanf("%d", &n);
    while (i <= n) {          /* the loop in the flowchart */
        sum += i;
        i++;
    }
    printf("Sum = %d\\n", sum);
    return 0;
}
''', run=True, stdin='5\n', label='Sum of first N natural numbers (input: 5)')
s += CODE('''
#include <stdio.h>

int main(void) {
    float m1, m2, m3, m4, g;
    scanf("%f %f %f %f", &m1, &m2, &m3, &m4);
    g = (m1 + m2 + m3 + m4) / 4;
    if (g < 40)
        printf("FAIL (avg=%.1f)\\n", g);
    else
        printf("PASS (avg=%.1f)\\n", g);
    return 0;
}
''', run=True, stdin='50 60 30 70\n', label='Student grade (input: 50 60 30 70)')
s += [H2('7.3 Flowchart vs algorithm')]
s += TABLE([['Basis', 'Algorithm', 'Flowchart'],
            ['Form', 'Textual (words / pseudocode)', 'Graphical (boxes, diamonds, arrows)'],
            ['Ease of creation', 'Quick to write and edit', 'Time-consuming to draw and modify'],
            ['Understanding', 'Harder to visualise the flow', 'Easy to follow at a glance'],
            ['Complex logic', 'Handles large problems well', 'Becomes cluttered for big problems'],
            ['Branches / loops', 'Written as words: "If … go to Step 3"', 'Shown by diamonds and loop-back arrows'],
            ['Debugging', 'Step numbers make errors easy to locate', 'Flow errors such as infinite loops are visible, but large charts are hard to edit'],
            ['Rules', 'No strict symbols', 'Uses standard ANSI/ISO symbols']], [1.3, 3, 3])
s += RECALL(['Oval = terminal, parallelogram = I/O, rectangle = process, diamond = decision, circle = connector.', 'Four structures: sequence, decision, repetition, case.', 'A diamond has two exits: Yes and No.', 'Flowchart is best for small/medium logic and teaching; algorithm for large, complex problems.'])
# ------------------------------------------------------------------ 8
s += H1('8. Machine Representation — Binary and ASCII')
s += [P('A computer stores and processes everything – numbers, characters, instructions, images – using only two electrical states, written <b>0</b> and <b>1</b>. This is the <b>binary</b> (base-2) number system, which is why bits and bytes are fundamental to understanding how a computer "sees" data.')]
s += [H2('8.1 Bits, bytes and units')]
s += BUL(['<b>Bit</b> – a single binary digit, 0 or 1; the smallest unit of data.', '<b>Nibble</b> – 4 bits (values 0–15).', '<b>Byte</b> – 8 consecutive bits (values 0–255). Maximum unsigned value in 1 byte = 11111111₂ = 255 = 2⁸ − 1; a byte has 2⁸ = 256 distinct values.',
          '<b>Word</b> – the natural data unit of a processor (16 / 32 / 64 bits). Largest unsigned 32-bit value = 2³² − 1 = 4294967295.', '1 KB = 1024 bytes; 1 MB = 1024 KB; 1 GB = 1024 MB.'])
s += FORMULA('With n bits you can represent 2<super>n</super> different values; the unsigned range is 0 to 2<super>n</super> − 1. If one bit is used as a sign bit, the magnitude range is 0 to 2<super>n−1</super> − 1.')
s += [H2('8.2 Decimal ↔ binary')]
s += [P('<b>Decimal</b> (base 10) uses digits 0–9 with weights 10⁰, 10¹, 10², …, e.g. 723 = 7×10² + 2×10¹ + 3×10⁰. <b>Binary</b> (base 2) uses digits 0 and 1 with weights 2⁰, 2¹, 2², … from the right.')]
s += [H3('Decimal to binary – repeated division by 2')]
s += [P('Divide the number by 2 again and again, note each remainder, and read the remainders from <b>bottom to top</b>.')]
s += CODE('''
Convert 25 to binary
25 / 2 = 12  remainder 1   (LSB)
12 / 2 =  6  remainder 0
 6 / 2 =  3  remainder 0
 3 / 2 =  1  remainder 1
 1 / 2 =  0  remainder 1   (MSB)
Read bottom to top: 11001      so  (25)10 = (11001)2
''')
s += [H3('Binary to decimal – positional notation')]
s += CODE('''
(11001)2 = 1x2^4 + 1x2^3 + 0x2^2 + 0x2^1 + 1x2^0
         = 16 + 8 + 0 + 0 + 1
         = 25                          so  (11001)2 = (25)10
''')
s += TABLE([['Decimal', 'Binary', 'Working'], ['5', '101', '4 + 0 + 1'], ['10', '1010', '8 + 0 + 2 + 0'], ['13', '1101', '8 + 4 + 0 + 1'], ['15', '1111', '8 + 4 + 2 + 1'],
            ['25', '11001', '16 + 8 + 0 + 0 + 1'], ['50', '110010', '32 + 16 + 0 + 0 + 2 + 0'], ['57', '111001', '32 + 16 + 8 + 0 + 0 + 1'], ['100', '1100100', '64 + 32 + 0 + 0 + 4 + 0 + 0'], ['128', '10000000', '2⁷'], ['255', '11111111', 'all 8 bits set = 2⁸ − 1']], [1, 1.6, 4])
s += [H2('8.3 Character representation – ASCII')]
s += [P('Characters are not stored as pictures of letters; they are stored as small integers using a standard called <b>ASCII</b> (American Standard Code for Information Interchange). It maps letters, digits and symbols to 7-bit codes (0–127); extended ASCII uses 8 bits (0–255). Letters are consecutive, so A=65, B=66, C=67, D=68 …')]
s += TABLE([['Character', 'ASCII', 'Character', 'ASCII'], ["'A' – 'Z'", '65 – 90', "'a' – 'z'", '97 – 122'], ["'0' – '9'", '48 – 57', 'space', '32'], ["'\\n' (newline)", '10', "'@'", '64']], [1.3, 1.2, 1.3, 1.2])
s += NOTE('Lowercase = uppercase + 32 (e.g. \'A\' = 65, \'a\' = 97). In C, `char c = \'A\'; printf("%d", c);` prints 65 – characters are just small integers and can be compared and manipulated using their ASCII values.')
s += CODE('''
#include <stdio.h>

int main(void) {
    char c = 'A';
    printf("%c = %d\\n", c, c);
    printf("%c\\n", c + 32);      /* lower-case equivalent */
    return 0;
}
''', run=True, label='ASCII demo')
s += RECALL(['1 byte = 8 bits; unsigned byte range 0–255; n bits → 2ⁿ values.', 'Decimal → binary: divide by 2, read remainders bottom to top.', 'Binary → decimal: add bit × 2^position (rightmost position is 0).', "ASCII: 'A' = 65, 'a' = 97, '0' = 48; lowercase = uppercase + 32."])
ok = build('/home/sleepy/STUDY:)/sem-1/CP/cpclaude/Unit1_Notes.pdf' if len(sys.argv) < 2 else sys.argv[1], 1, 'Basics of Programming',
      '', '6 hrs · 15% weightage · C language',
      'Hardware / software · programming languages (4 generations) · paradigms · assembler / compiler / interpreter / linker / loader · process of programming · algorithms · flowcharts · machine representation',
      '#5b3fd6', s)
print('BUILD OK' if ok else 'BUILD HAS PROBLEMS')
