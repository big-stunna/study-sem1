import os
import cplib
cplib.CW = cplib.W
from cplib import *
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def PL(t): return [P(t)]
def H(t):
    p = Paragraph(T(t), ST('sec', fontName='Sans-B', fontSize=12.5, leading=16, textColor=NAVY, spaceAfter=0))
    tb = Table([[p]], colWidths=[W]); tb.setStyle(TableStyle([('LINEBELOW', (0,0), (-1,-1), 1.6, NAVY), ('LEFTPADDING', (0,0), (-1,-1), 0), ('BOTTOMPADDING', (0,0), (-1,-1), 4)]))
    return [CondPageBreak(60*mm), Spacer(1, 9), tb, Spacer(1, 4)]
_TABLE = TABLE
def TABLE(rows, widths=None): return [KeepTogether(_TABLE(rows, widths))]
def SL(t): return [Paragraph(T(t), ST('sub', fontName='Sans-B', fontSize=9.8, leading=13, textColor=NAVY, spaceBefore=5, spaceAfter=2, keepWithNext=1))]
def KEY(t):
    p = [Paragraph(T(x), ST('key', fontSize=9.4, leading=13.5, spaceAfter=2)) for x in t.split('<br/>')]
    tb = Table([[p]], colWidths=[W]); tb.setStyle(TableStyle([('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#eef1f6')), ('LINEBEFORE', (0,0), (0,-1), 2.2, NAVY),
        ('LEFTPADDING', (0,0), (-1,-1), 8), ('RIGHTPADDING', (0,0), (-1,-1), 6), ('TOPPADDING', (0,0), (-1,-1), 4), ('BOTTOMPADDING', (0,0), (-1,-1), 5)]))
    return [tb, Spacer(1, 5)]
def go(name, num, title, sub, story):
    ok = build(os.path.join(OUT, f'Unit{num}_Summary.pdf'), f'Unit {num}', title + ' · quick revision', sub, story, f'CP · Unit {num} summary · {name}')
    print(num, 'ok' if ok else 'PROBLEMS')

# ============================== UNIT 1
u = []
u += H('1. Hardware and software')
u += PL('<b>Four functional units</b>: CPU, memory, input unit, output unit.')
u += B(['<b>Computer</b>: a fast but literal-minded machine; it only follows exact instructions. Cycle: <b>Input → Process (CPU) → Output</b>.',
        '<b>CPU = Control Unit + ALU + Registers.</b> CU fetches, decodes and directs. ALU does arithmetic and logic (AND, OR, NOT, comparisons). Registers are tiny, very fast memory inside the CPU (Accumulator, Program Counter, Address Register, Instruction Register).',
        '<b>Memory</b> holds data and instructions (types in the table below). <b>Input unit</b> turns user data into binary (keyboard, mouse). <b>Output unit</b> turns binary results into human form (monitor, printer).'])
u += TABLE([['Memory', 'Volatile?', 'Writable?', 'Note'], ['RAM', 'Yes', 'Read-write', 'Working memory of running programs'], ['ROM', 'No', 'Read only', 'Holds BIOS / firmware'],
            ['PROM', 'No', 'Once', 'Programmed once by the user'], ['EPROM', 'No', 'Yes', 'Erased with UV light'], ['EEPROM', 'No', 'Yes', 'Erased electrically; embedded systems']], [1, 1, 1.3, 3])
u += B(['<b>Program</b>: instructions in a sequence that solve a problem. <b>Software</b>: a collection of executable programs. Source code is converted by a compiler into object code.'])
u += TABLE([['Software type', 'Meaning / examples'],
            ['System software', 'Lets the hardware run; interface between hardware and applications (OS, BIOS, compiler, loader)'],
            ['BIOS', 'First code run at power-on; does POST, initialises devices, loads the OS; stored in ROM'],
            ['Operating system', 'Manages CPU, memory, I/O (Windows, Linux, macOS, Android)'],
            ['System development software', 'Tools to build applications: editors, compilers, interpreters, linkers'],
            ['Application software', 'Does user tasks; general purpose (MS Office, browsers) or specific purpose (banking apps)']], [1.4, 4])
u += H('2. Programming languages: four generations')
u += TABLE([['Generation', 'Style', 'Advantages', 'Disadvantages'],
    ['1GL Machine', 'Binary 0s and 1s', 'Fastest; no translation; little memory', 'Very hard to write/debug; not portable'],
    ['2GL Assembly', 'Mnemonics (ADD, CMP, MUL)', 'Easier than binary; still fast', 'Needs an assembler; not portable'],
    ['3GL High-level', 'English-like: C, C++, Java, COBOL', 'Portable; think about logic; fewer errors', 'Must be compiled or interpreted'],
    ['4GL Very high-level', 'Near natural language: SQL, Python, MATLAB', 'Few lines; non-procedural; productive', 'Costlier to run; may be slower']], [1.1, 1.4, 1.6, 1.6])
u += B(['<b>Procedural</b>: programmer gives every step (how). <b>Non-procedural</b> (4GL): programmer gives only the goal (what), e.g. `SELECT * FROM students WHERE marks > 90;`.',
        '<b>C is a 3GL: high-level, procedural, imperative, compiled.</b>'])
u += H('3. Programming paradigms')
u += PL('A <b>paradigm</b> is a style or philosophy of how you instruct the computer; it guides how a program is designed and implemented.')
u += TABLE([['Basis', 'Imperative', 'Declarative'], ['Approach', 'HOW, step by step', 'WHAT result is wanted'], ['State', 'Changed by assignments', 'No or minimal mutable state'],
            ['Control flow', 'Explicit loops and conditionals', 'System decides'], ['Examples', 'C, FORTRAN, Pascal, BASIC', 'Haskell, Erlang, Lisp, SQL']], [1, 2, 2])
u += TABLE([['Basis', 'Procedural', 'Object-oriented', 'Functional'],
    ['Basic unit', 'Procedure / function', 'Object (instance of a class)', 'Pure mathematical function'],
    ['Design', 'Top-down', 'Bottom-up', 'Function composition'],
    ['Data', 'Separate from functions, often global', 'Encapsulated inside objects', 'Immutable'],
    ['Reuse', 'Function libraries', 'Inheritance + polymorphism', 'Higher-order functions'],
    ['Loops', 'for, while', 'for, while', 'Recursion, map/filter/reduce'],
    ['Security', 'Low (global data)', 'High (private/public)', 'High (immutability)'],
    ['Languages', 'C, Pascal, FORTRAN', 'C++, Java, Python, C#', 'Haskell, Lisp, Erlang, F#']], [1, 1.6, 1.6, 1.6])
u += SL('Why C is procedural')
u += B(['A program is a collection of functions; execution starts at `main()`.', 'Top-down design: a big problem is broken into smaller functions.',
        'No classes, objects, inheritance or polymorphism; `struct` holds data only, with no methods.', 'Control is structured: sequence, if/switch, loops.'])
u += H('4. Assembler, compiler, interpreter, linker, loader')
u += PL('A computer understands only machine language, so every other language must be translated.')
u += B(['<b>Assembler</b>: assembly (mnemonics) → machine code / object code.', '<b>Compiler</b>: translates the <b>entire</b> source at once before execution; lists all errors; produces an executable only if there are none.',
        '<b>Interpreter</b>: translates and executes <b>line by line</b>, no stand-alone executable; stops at the first error.'])
u += TABLE([['Basis', 'Compiler', 'Interpreter'], ['Translation unit', 'Entire program', 'One statement at a time'], ['Output', 'Separate executable (.exe / a.out)', 'None; executes in place'],
            ['Speed of execution', 'Fast (translated once)', 'Slower (translated every run)'], ['Errors', 'All listed at the end; nothing runs until fixed', 'Stops at first error; earlier lines already ran'],
            ['Memory', 'More during compilation', 'Less'], ['Source needed to run?', 'No', 'Yes'], ['Debugging', 'Harder', 'Easier'], ['Examples', 'C, C++', 'Python, Ruby, BASIC, JavaScript']], [1.3, 2.3, 2.3])
u += PL('Java uses both: `javac` compiles to bytecode and the JVM interprets / JIT-compiles it.')
u += B(['<b>Linker</b>: combines the object files (.o) and library code into one executable and resolves external references (where is `printf` defined?). Static linking embeds library code in the exe; dynamic linking links at run time (.dll / .so). Missing library gives a link error (`undefined reference to sqrt`).',
        '<b>Loader</b>: copies the executable (and libraries) from disk into main memory, sets up the stack, resolves addresses and transfers control to `main()`.'])
u += TABLE([['Stage', 'Input → Output', 'Command'], ['Pre-process', '.c → .i (expand macros, headers)', 'gcc -E hello.c -o hello.i'], ['Compile', '.i → .s (assembly)', 'gcc -S hello.i -o hello.s'],
            ['Assemble', '.s → .o (object code)', 'gcc -c hello.s -o hello.o'], ['Link', '.o + libraries → executable', 'gcc hello.o -o hello'], ['Load and run', 'executable → RAM → CPU', './hello']], [1.2, 2.6, 2.4])
u += H('5. Process of programming')
u += PL('Two phases: the <b>problem-solving phase</b> (produce the algorithm) and the <b>implementation phase</b> (code it and make it work).')
u += N(['<b>Define and model the problem</b>: inputs, outputs, constraints, formulas.', '<b>Design the algorithm</b>: break into sub-tasks, ordered steps, top-down.',
        '<b>Represent the solution</b>: flowchart or pseudocode.', '<b>Code</b>: translate the algorithm into C following syntax rules.', '<b>Compile and execute</b>: fix syntax errors, get the executable.',
        '<b>Test and debug</b>: normal, boundary and invalid data; fix logical and run-time bugs.', '<b>Document</b>: comments and a usage guide.', '<b>Maintain</b>: update when requirements change or bugs appear.'])
u += KEY('<b>Pseudocode</b>: an informal, English-like way to write an algorithm without worrying about syntax. No fixed syntax, cannot be executed, language-independent; it bridges the algorithm and the code.')
u += H('6. Algorithms')
u += KEY('<b>Algorithm</b>: a finite, ordered set of well-defined, unambiguous steps that solves a problem. Language-independent, written before coding, contains no actual code.')
u += TABLE([['Property', 'Meaning'], ['Input', 'Zero or more well-defined inputs'], ['Output', 'At least one output'], ['Definiteness', 'Every step precise and unambiguous'],
            ['Finiteness', 'Terminates after a finite number of steps'], ['Effectiveness', 'Each step basic enough to be done by hand in finite time'], ['Correctness', 'Right output for every valid input'],
            ['Generality', 'Solves a class of problems, not one case'], ['Efficiency', 'Minimum time and memory'], ['Simplicity / language independence', 'Easy to read and maintain; implementable in any language']], [1.6, 4])
u += PL('<b>Five essential properties</b>: input, output, definiteness, finiteness, effectiveness.')
u += SL('Examples (steps)')
u += B(['<b>Add two numbers</b>: Start → Read A, B → SUM = A + B → Print SUM → Stop.', '<b>Student grade</b>: Input M1..M4 → Grade = (M1+M2+M3+M4)/4 → if Grade < 40 print FAIL else PASS → Stop.',
        '<b>Factorial</b>: Input N → PROD = 1, COUNT = 1 → while COUNT <= N: PROD = PROD * COUNT, COUNT = COUNT + 1 → print PROD → Stop.'])
u += TABLE([['Basis', 'Algorithm', 'Program'], ['Stage', 'Design, written first', 'Implementation, after the algorithm'], ['Language', 'Natural language / pseudocode', 'A specific language with strict syntax'],
            ['Execution', 'Cannot be executed directly', 'Compiled / interpreted and run'], ['Termination', 'Must always terminate', 'May run forever (OS, server)'], ['Errors', 'No syntax errors', 'Must be syntax-error-free'],
            ['Hardware / OS', 'Independent', 'Dependent']], [1.2, 2.4, 2.4])
u += H('7. Flowcharts')
u += KEY('<b>Flowchart</b>: a graphical representation of an algorithm using standard symbols joined by arrows to show the order of operations and control flow.')
u += TABLE([['Symbol', 'Name', 'Use'], ['Oval / rounded rectangle', 'Terminal', 'Start or Stop'], ['Parallelogram', 'Input / Output', 'Read input, print output'], ['Rectangle', 'Process', 'Calculations and assignments'],
            ['Diamond', 'Decision', 'Condition with Yes/No (True/False) exits'], ['Arrow', 'Flow line', 'Direction of control flow'], ['Circle', 'Connector', 'Joins parts of a flowchart, e.g. across pages']], [1.6, 1.2, 3])
u += TABLE([['Structure', 'Description', 'C equivalent'], ['Sequence', 'Steps one after another', 'a = 1; b = 2; c = a + b;'], ['Decision', 'One of two paths by a condition', 'if / else'],
            ['Repetition', 'Steps repeated while a condition holds', 'for, while, do-while'], ['Case', 'One of several paths by a value', 'switch-case']], [1.2, 2.5, 2.3])
u += TABLE([['Basis', 'Algorithm', 'Flowchart'], ['Form', 'Text / pseudocode', 'Graphical'], ['Creation', 'Quick to write and edit', 'Time-consuming to draw'], ['Understanding', 'Harder to visualise', 'Easy at a glance'],
            ['Complex logic', 'Handles large problems', 'Cluttered for big problems'], ['Rules', 'No strict symbols', 'Standard ANSI/ISO symbols']], [1.2, 2.4, 2.4])
u += H('8. Machine representation: binary and ASCII')
u += B(['<b>Bit</b>: one binary digit (0/1). <b>Nibble</b>: 4 bits. <b>Byte</b>: 8 bits (values 0 to 255). <b>Word</b>: natural unit of a processor (16/32/64 bits).', '1 KB = 1024 bytes; 1 MB = 1024 KB; 1 GB = 1024 MB.'])
u += KEY('<b>n bits give 2^n values</b>; unsigned range 0 to 2^n − 1 (1 byte: 0 to 255; 32 bits: up to 4294967295). With a sign bit the magnitude range is 0 to 2^(n−1) − 1.')
u += B(['<b>Decimal → binary</b>: divide by 2 repeatedly, read remainders bottom to top. 25 → 11001.', '<b>Binary → decimal</b>: add bit × 2^position (rightmost is position 0). 11001 = 16 + 8 + 1 = 25.',
        'Quick table: 5 = 101, 10 = 1010, 13 = 1101, 15 = 1111, 50 = 110010, 100 = 1100100, 128 = 10000000, 255 = 11111111.'])
u += KEY('<b>ASCII</b>: standard mapping of characters to integer codes (7-bit, 0 to 127; extended 8-bit, 0 to 255). <b>\'A\'–\'Z\' = 65–90, \'a\'–\'z\' = 97–122, \'0\'–\'9\' = 48–57, space = 32, \'\\n\' = 10.</b> Lowercase = uppercase + 32. In C, `printf("%d", \'A\')` prints 65.')
u += H('9. Key programs from the notes')
u += SL('Sum of first N natural numbers (input 5)')
u += CODE("""int n, sum = 0, i = 1;
scanf("%d", &n);
while (i <= n) { sum += i; i++; }
printf("Sum = %d\\n", sum);""", "Sum = 15")
u += SL('Student grade (input 50 60 30 70) and ASCII demo')
u += CODE("""g = (m1 + m2 + m3 + m4) / 4;
if (g < 40) printf("FAIL (avg=%.1f)\\n", g);
else        printf("PASS (avg=%.1f)\\n", g);
char c = 'A';
printf("%c = %d\\n", c, c);     printf("%c\\n", c + 32);""", "PASS (avg=52.5)\nA = 65\na", side=False)
go('Basics of Programming', 1, 'Basics of Programming', '6 hrs · 15% weightage', u)

# ============================== UNIT 2
u = []
u += H('1. Structure of a C program')
u += PL('C is a general-purpose, block-structured, procedural, imperative language, invented at Bell Labs in the early 1970s, standardised by ANSI in 1989 (C89), revised in 1999 (C99). It is small (32 keywords in ANSI C), fast and portable.')
u += TABLE([['Section', 'Description', 'Example'], ['1. Documentation', 'Comments: purpose, author, date', '/* Author, 2026 */'], ['2. Preprocessor / link', '#include, #define; processed before compilation', '#include <stdio.h>'],
            ['3. Global declarations', 'Global variables, function prototypes', 'int square(int x);'], ['4. main()', 'Entry point; exactly one; local declarations + statements', 'int main(void) { ... }'],
            ['5. User-defined functions', 'Other functions called from main() or each other', 'int square(int x) {...}']], [1.5, 3, 1.8])
u += B(['<b>Comments</b>: `/* ... */` multi-line, `// ...` single-line (C99). They <b>cannot be nested</b>.',
        '<b>Headers</b>: `#include <file>` searches system directories; `#include "file"` searches the current folder first. Headers hold declarations; the code comes in at link stage.',
        '`main()` returns int: `return 0;` means success, non-zero means error. Every statement ends with `;`.'])
u += TABLE([['Header', 'Purpose', 'Functions'], ['stdio.h', 'Standard I/O', 'printf, scanf, getchar, putchar, fopen'], ['math.h', 'Maths', 'sqrt, pow, sin, cos, fabs, floor, ceil'], ['string.h', 'Strings', 'strlen, strcpy, strcmp, strcat'],
            ['stdlib.h', 'Memory, conversions, exit', 'malloc, free, atoi, rand, exit'], ['ctype.h', 'Character tests', 'isdigit, isalpha, isupper, toupper'], ['limits.h / float.h', 'Type limits', 'INT_MAX, FLT_MAX']], [1.2, 1.8, 3])
u += H('2. Compiling and executing')
u += TABLE([['Stage', 'Tool', 'Input → Output', 'What happens'], ['1. Preprocessing', 'cpp', '.c → .i', 'Expands #include, #define; strips comments'], ['2. Compilation', 'cc1', '.i → .s', 'Checks syntax; makes assembly'],
            ['3. Assembly', 'as', '.s → .o', 'Makes object (machine) code'], ['4. Linking', 'ld', '.o + libs → a.out', 'Combines object files and libraries'], ['5. Loading', 'loader / OS', 'exe → RAM', 'Copies to memory and starts']], [1.2, 0.8, 1.5, 2.8])
u += SNIP('gcc prog.c            # compile + link, output a.out;  run: ./a.out\ngcc -o prog prog.c     # name the output\ngcc -Wall prog.c       # all warnings\ngcc -E / -S / -c       # stop after preprocess / compile / assemble\ngcc prog.c -lm         # link the maths library (sqrt, pow)')
u += TABLE([['Error', 'When', 'Example'], ['Syntax', 'Compile time; no executable', 'Missing ;, unbalanced braces'], ['Linker', 'Link time', 'undefined reference to sqrt (forgot -lm)'],
            ['Run-time', 'While running', 'Division by zero, invalid memory access'], ['Logical', 'Never reported; wrong output', 'Using = for ==, wrong formula']], [1, 2, 3])
u += H('3. Constants, variables, data types')
u += PL('<b>Constants (literals)</b> are fixed values; <b>variables</b> are named memory locations whose value can change.')
u += TABLE([['Type', 'Examples', 'Notes'], ['Integer', '123, −321, 0', 'Digits only; no spaces, commas, $'], ['Octal', '037', 'Leading 0; digits 0 to 7'], ['Hexadecimal', '0x2F', 'Prefix 0x / 0X'],
            ['Real', '17.548, 0.65e4', 'e means × 10^; 0.65e4 = 6500'], ['Character', "'A'", 'Single quotes, one character, stored as ASCII int'], ['String', '"Hello"', 'Double quotes; hidden \\0 terminator']], [1.2, 1.6, 3.2])
u += KEY('<b>Common traps:</b> a leading zero means octal (`0042` = 34). `\'A\'` is a char (1 byte, 65); `"A"` is a string (2 bytes: \'A\' and \'\\0\'). `char g = "A";` is wrong.')
u += PL('<b>Escape sequences</b>: `\\n` newline, `\\t` tab, `\\\\` backslash, `\\\'` single quote, `\\"` double quote, `\\0` null, `\\r` carriage return, `\\a` bell, `\\b` backspace.')
u += SL('Variables and identifiers')
u += B(['A variable holds exactly one value at a time and must be <b>declared before use</b>. Chained assignment `a = b = c = 5;` works right-to-left.',
        '<b>Naming rules</b>: start with a letter or underscore (never a digit); only letters, digits, underscore; no spaces; <b>case-sensitive</b>; not a keyword; under 63 characters.',
        '<b>32 ANSI C keywords</b> (cannot be names): auto break case char const continue default do double else enum extern float for goto if int long register return short signed sizeof static struct switch typedef union unsigned void volatile while.',
        '<b>const</b>: read-only variable; set at declaration, cannot be changed later.'])
u += TABLE([['Category', 'Types'], ['Primary', 'char, int, float, double'], ['Derived', 'array, function, pointer'], ['User-defined', 'struct, union, enum, typedef'], ['Void', 'no value; for functions returning nothing']], [1.3, 4])
u += TABLE([['Type', 'Bits', 'Range', 'Format'], ['char', '8', '−128 to 127', '%c'], ['int', '16 (old) / 32', '−32768 to 32767 / −2^31 to 2^31−1', '%d'], ['float', '32', '≈ 1.17e−38 to 3.40e38', '%f'], ['double', '64', '≈ 2.22e−308 to 1.79e308', '%lf (scanf), %f (printf)']], [1, 1.2, 3, 1.8])
u += KEY('<b>Modifiers</b>: short/long (smaller/larger range), signed/unsigned (unsigned doubles the positive maximum), const, volatile (may change outside the program). <b>n-bit signed: −2^(n−1) to 2^(n−1) − 1; unsigned: 0 to 2^n − 1</b> (16 bits: −32768..32767 or 0..65535).')
u += H('4. Operators and expressions')
u += PL('An <b>expression</b> combines operators, variables, constants and calls to produce a value. Eight groups: arithmetic, relational, logical, assignment, increment/decrement, conditional, bitwise, special.')
u += B(['<b>Arithmetic</b> `+ - * / %`. Integer division truncates (13/5 = 2); `%` needs integers and takes the sign of the left operand (−13 % 5 = −3); division by zero is a run-time error.',
        '<b>Relational</b> `< <= > >= == !=` give 1 or 0. <b>Logical</b> `&&` `||` `!`; any non-zero value is true.',
        '<b>Short-circuit</b>: in `a && b`, if a is false b is not evaluated; in `a || b`, if a is true b is not evaluated.',
        '<b>Never write = for ==</b>: `if (a = 5)` assigns and is always true.',
        '<b>Shorthand</b> `+= -= *= /= %=` (a += b means a = a + b).',
        '<b>Pre</b> `++i`: change, then use. <b>Post</b> `i++`: use, then change. (a = 10: `50 + ++a` = 61; `50 + a++` = 60.)',
        '<b>Ternary</b> `cond ? expr1 : expr2`: the only 3-operand operator; compact if-else that yields a value.'])
u += SL('Bitwise operators (a = 5 = 00000101, b = 9 = 00001001)')
u += TABLE([['Op', 'Name', 'Example', 'Result'], ['&', 'AND (1 only if both 1)', 'a & b', '1'], ['|', 'OR (1 if either)', 'a | b', '13'], ['^', 'XOR (1 if differ)', 'a ^ b', '12'], ['~', "One's complement", '~a', '−6'], ['<<', 'Left shift', 'b << 1', '18'], ['>>', 'Right shift', 'b >> 1', '4']], [0.6, 2.2, 1.2, 1.2])
u += KEY('<b>Left shift by n multiplies by 2^n; right shift by n divides by 2^n.</b> `n & 1` is 1 for odd, 0 for even.')
u += B(['<b>Special operators</b>: comma `,` (evaluates left to right, result is the rightmost); `sizeof` (size in bytes, compile time); `&` address-of and `*` dereference; `.` and `->` member access; `[ ]` subscript.',
        '<b>L-value</b>: expression referring to a modifiable memory location; can be on the left of `=`. <b>R-value</b>: a data value; on the right. Invalid: `1 = x;`, `x + y = a + b;`.'])
u += H('5. Type conversion')
u += B(['<b>Implicit</b> (automatic): char and short are promoted to int; in mixed expressions the lower type converts to the higher. <b>Hierarchy: char → short → int → long → float → double.</b>',
        '<b>Explicit (type casting)</b>: `(type_name) expression`. The cast applies to the operand right after it, before the division.',
        '<b>float → int truncates</b>, it does not round: `(int)3.9` = 3, `(int)(−9.7)` = −9. double → float loses precision. long → int drops high bits (silent overflow).',
        '<b>Classic bug</b>: `(9/5) * (f − 32)` is wrong because 9/5 = 1 (integer division). Use `9.0/5` or `(float)9/5` = 1.8. Only one operand needs to be float.'])
u += H('6. Precedence and associativity')
u += PL('<b>Precedence</b> decides which operator applies first; <b>associativity</b> (L→R or R→L) settles ties. Parentheses override both.')
u += TABLE([['Priority', 'Operators', 'Assoc.'], ['1 (highest)', '( )  [ ]  .  ->', 'L → R'], ['2', '! ~ ++ -- unary + − (type) sizeof * &', 'R → L'], ['3', '* / %', 'L → R'], ['4', '+ −', 'L → R'], ['5', '<< >>', 'L → R'],
            ['6', '< <= > >=', 'L → R'], ['7', '== !=', 'L → R'], ['8 / 9 / 10', '& then ^ then |', 'L → R'], ['11 / 12', '&& then ||', 'L → R'], ['13', '?:', 'R → L'], ['14', '= += -= *= /= %=', 'R → L'], ['15 (lowest)', ',', 'L → R']], [1.2, 3.6, 1])
u += PL('<b>Undefined behaviour</b>: `a++ * ++a` changes a variable twice with no sequence point; different compilers give different results. Never write it. Function-argument evaluation order is also unspecified.')
u += H('7. Input and output')
u += B(['<b>getchar()</b> reads one character (returns int, or EOF); <b>putchar(c)</b> writes one. No format string.',
        '<b>printf</b>: `printf("format", var1, ...)`. Format string has ordinary text, `%` specifiers and `\\` escapes; one specifier per argument, of the right type.',
        '<b>scanf</b>: `scanf("format", &var1, ...)`. The `&` passes the address; <b>arrays (strings) need no &</b>. Forgetting `&` is undefined behaviour.',
        'Whitespace in the format matches any whitespace. `%d` and `%f` skip leading whitespace; <b>`%c` does not</b>, so use `" %c"`. Use `%lf` for double in scanf (`%f` in printf). scanf returns the number of items read.'])
u += TABLE([['Spec', 'Type', 'Spec', 'Type'], ['%d %i', 'signed int', '%s', 'string'], ['%u', 'unsigned int', '%o', 'octal'], ['%f', 'float/double (6 decimals)', '%x %X', 'hexadecimal'], ['%e', 'scientific', '%p', 'pointer address'], ['%c', 'character', '%%', 'literal percent']], [0.8, 2, 0.8, 2])
u += PL('<b>Width / precision / flags</b>: `%[flags][width][.precision]specifier`. `%5d` right-align in 5; `%-5d` left-align; `%05d` zero-pad (00042); `%10.4f` width 10, 4 decimals; `%.3s` first 3 characters of a string.')
u += H('8. Control structures')
u += PL('Control structures change the default sequential order: decisions choose paths, loops repeat, jumps transfer control. Together with sequence they express any algorithm.')
u += B(['<b>Simple statement</b>: one instruction ending in `;`. <b>Compound statement (block)</b>: statements in `{ }`, treated as one unit, may have its own local variables.',
        '<b>if</b>: `if (cond) stmt;` runs only when cond is non-zero. Trap: `if (a > 5);` is an empty body. Without braces only the first statement belongs to the if.',
        '<b>if-else</b>: exactly one branch runs. <b>Ladder</b> `if / else if / else`: tested top to bottom, first true wins; order matters. <b>Nested if</b>: an else belongs to the nearest unmatched if (dangling else); use braces.'])
u += SL('switch')
u += SNIP('switch (expression) {\n    case const1: statements; break;\n    case const2: statements; break;\n    default: statements;\n}')
u += B(['Expression must be an <b>integer type (int, char)</b>, not float. Case labels must be <b>unique constants</b>.', '<b>break</b> exits the switch; without it execution <b>falls through</b> into the next case (useful for grouping, otherwise a bug).',
        '<b>default</b> is optional. switch tests only equality; use if-else-if for ranges.'])
u += TABLE([['Feature', 'while', 'do-while', 'for'], ['Type', 'Entry-controlled (pre-test)', 'Exit-controlled (post-test)', 'Pre-test'], ['Minimum runs', '0', '1', '0'], ['Condition checked', 'Before body', 'After body', 'Before body'],
            ['Best for', 'Unknown repeats', 'Menus, input validation', 'Known repeats']], [1.2, 1.8, 1.8, 1.4])
u += SNIP('while (condition) { body; update; }\ndo { body; } while (condition);        /* note the semicolon */\nfor (init; condition; update) { body; }   /* for(;;) is an infinite loop */')
u += B(['A for loop equals `init; while (cond) { body; update; }`. Make sure the condition eventually becomes false.',
        '<b>Nested loops</b>: the inner loop runs completely for each iteration of the outer one. Outer = rows, inner = columns (patterns, tables).',
        '<b>break</b>: leaves the innermost loop or switch. <b>continue</b>: skips the rest of the current iteration (in a for loop, jumps to the update step); loops only. <b>goto label;</b>: unconditional jump; makes spaghetti code, avoid it (accepted only to escape deeply nested loops).'])
u += H('9. Key programs from the notes')
u += SL('Pre/post increment, ternary, type conversion')
u += CODE("""a = 10; x = 50 + ++a;        /* x=61 a=11 */
a = 10; x = 50 + a++;        /* x=60 a=11 */
a = 10; b = 20; x = a++ + --b;   /* 10 + 19 = 29; a=11 b=19 */
y = (x > 9) ? 100 : 200;     int max = (a > b) ? a : b;
f2 = i2 / 100;               /* i2 = -150: int/int = -1 -> -1.000000 */
f2 = (float) i2 / 100;       /* -1.500000 */""")
u += SL('if-else-if ladder (marks 85) and nested if (num 15)')
u += CODE("""if (marks >= 90)      grade = 'A';
else if (marks >= 80) grade = 'B';
else if (marks >= 70) grade = 'C';
else if (marks >= 60) grade = 'D';
else                  grade = 'F';
if (num % 3 == 0) {
    printf("divisible by 3\\n");
    if (num % 5 == 0) printf("divisible by 3 AND 5\\n");
}""", "Grade: B\n15 is divisible by 3\n15 is divisible by 3 AND 5", side=False)
u += SL('switch with fall-through grouping, and a calculator')
u += CODE("""switch (marks / 10) {
    case 10: case 9: case 8: grade = 'A'; break;   /* 80-100 */
    case 7:  case 6:         grade = 'B'; break;   /* 60-79  */
    case 5:                  grade = 'C'; break;   /* 50-59  */
    default:                 grade = 'F'; break;
}
switch (op) {
    case '+': printf("%d\\n", n1 + n2); break;
    case '/': if (n2 == 0) printf("division by zero\\n");
              else printf("%.2f\\n", (float)n1 / n2);  break;
    default:  printf("unknown operator\\n");
}""", "marks 85 -> Grade A\n7 / 2 -> 3.50", side=False)
u += SL('Loops: while, do-while (runs once), for; nested patterns')
u += CODE("""while (i <= n) { f *= i; i++; }                  /* 5! = 120 */
do { printf("runs once\\n"); } while (n > 10);   /* body executes once */
for (k = 1; k <= 5; k++) printf("7 x %d = %d\\n", k, 7 * k);
for (i = 1; i <= 5; i++) {                      /* right triangle */
    for (j = 1; j <= i; j++) printf("* ");
    printf("\\n");
}""", "5! = 120\nruns once\n7 x 1 = 7 ... 7 x 5 = 35\n*\n* *\n* * *\n* * * *\n* * * * *", side=False)
u += SL('break leaves the inner loop, continue skips one iteration')
u += CODE("""for (j = 0; j < 5; j++) { if (j == 2) break;    printf("%d ", j); }   /* 0 1     */
for (j = 0; j < 5; j++) { if (j == 2) continue; printf("%d ", j); }   /* 0 1 3 4 */""")
go('Features of C & Control Structures', 2, 'Features of C & Control Structures', '8 hrs · 20% weightage', u)

# ============================== UNIT 3
u = []
u += H('1. Arrays')
u += KEY('<b>Array</b>: a collection of elements of the <b>same data type</b> in <b>contiguous memory</b> under one name. Each element is chosen by an index (subscript) that <b>starts at 0</b>; last valid index = size − 1.')
u += SNIP('data_type array_name[size];     /* size: positive integer constant */\nint marks[5] = {90, 82, 78, 95, 88};   int a[] = {1, 2, 3};   /* size = 3 */\nint p[5] = {1, 2};  /* rest are 0 */    int z[5] = {0};     /* all zero */')
u += B(['<b>No bounds checking</b>: `a[10]` in an array of 10 is undefined behaviour (crash, garbage, corrupted variable).', '<b>Arrays cannot be copied with =</b> (`arr2 = arr1` is illegal); copy element by element in a loop.',
        'Common operations: traversal, sum/average/min/max (running value), linear search, reversing (swap a[i] with a[n−1−i]), copying.'])
u += KEY('<b>Address of A[k] = Base + w × (k − lower_bound)</b>; in C lower_bound = 0, so &A[k] = Base + w × k. Length = upper − lower + 1. Example: Base = 1000, w = 2: address of marks[4] = 1000 + 2×4 = 1008.')
u += SL('Two-dimensional arrays')
u += B(['Two subscripts (row, column); models a matrix. <b>Stored row-major</b>: all of row 0, then row 1, ...  `data_type name[rows][cols];`',
        'Init: `int d[2][4] = {{10,11,12,13},{14,15,16,17}};` (one brace per row); `int f[][4] = {...};` row count may be omitted; <b>column size must always be given</b> (`int g[][]` is invalid).',
        '<b>Transpose</b>: `t[j][i] = a[i][j];`'])
u += KEY('<b>Address of A[i][j] (row-major) = Base + w × (i × COLS + j)</b>. Example: int A[3][4], Base = 2000, w = 4: A[2][1] = 2000 + 4×(2×4+1) = 2036.')
u += H('2. Strings')
u += KEY('<b>String</b>: a character array ending with the null character <b>\\0</b> (ASCII 0). C has no separate string type; the array needs one extra slot for \\0.')
u += B(['`char str[] = "Hello";` uses <b>6 bytes</b> (compiler adds \\0). `strlen("Hello")` = 5, `sizeof("Hello")` = 6.', "`'A'` is one byte (65); `\"A\"` is two bytes ('A', '\\0').",
        'A string constant can be assigned only at declaration; later use `strcpy` (`s = "Hi";` is illegal).'])
u += TABLE([['Task', 'Function', 'Behaviour'], ['Read a word', 'scanf("%s", str)', 'Stops at whitespace; no & needed'], ['Read a line', 'fgets(str, size, stdin)', 'Up to size−1 chars incl. spaces; keeps trailing \\n; safe'],
            ['Read a char', 'getchar()', 'One character'], ['Write', 'printf("%s", str)', 'Prints up to \\0'], ['Write + newline', 'puts(str)', 'Adds a newline automatically']], [1.2, 2, 3.2])
u += PL('<b>Never use gets()</b>: no bounds check, removed in C11. Strip the newline with `str[strcspn(str, "\\n")] = \'\\0\';`. `scanf("%s")` stops at a space, so "Debashish Roy" reads only "Debashish".')
u += H('3. String functions (string.h)')
u += TABLE([['Function', 'Purpose', 'Example'], ['strlen(s)', 'Length, not counting \\0', 'strlen("Hello") → 5'], ['strcpy(d, s)', 'Copy s (with \\0) into d', 'strcpy(d, "Hi")'], ['strncpy(d, s, n)', 'Copy at most n chars (may not add \\0)', 'strncpy(d, s, 4)'],
            ['strcat(d, s)', 'Append s to the end of d', '"Hi" + "!" → "Hi!"'], ['strcmp(a, b)', '0 if equal, negative if a < b, positive if a > b', 'strcmp("ab","ac") → negative'], ['strchr(s, c)', 'Pointer to first c (NULL if none)', 'strchr("hello",\'l\') → "llo"'],
            ['strstr(h, n)', 'Pointer to first occurrence of n in h', 'strstr("hello","ll") → "llo"']], [1.4, 3, 2.2])
u += B(['`strcmp` compares by ASCII codes; test only `== 0`, `< 0`, `> 0`. <b>Never compare strings with ==</b>.', '`strrev`, `strupr`, `strlwr` are <b>non-standard</b> (Turbo C only); write loops or use `toupper()`.',
        '<b>Buffer overflow</b>: strcpy / strcat never check sizes. Destination must be large enough; for strcat, size ≥ strlen(d) + strlen(s) + 1.',
        '<b>Without library functions</b> every routine is a traversal stopping at \\0: length = count until `s[i] == \'\\0\'`; to upper: `if (s[i] >= \'a\' && s[i] <= \'z\') s[i] -= 32;`.'])
u += H('4. Functions')
u += KEY('<b>Function</b>: a self-contained block of statements that performs one specific task and can be called from anywhere. Every C program is a collection of functions; execution starts at <b>main()</b>.')
u += B(['<b>Why use</b>: avoid repetition, modularity (top-down design), readability and easy debugging, reuse and abstraction.', '<b>Library functions</b> are already written (printf, sqrt, strlen); <b>user-defined functions</b> are written by the programmer.'])
u += SNIP('return_type function_name(type1 p1, type2 p2);        /* 1. prototype (declaration) */\nreturn_type function_name(type1 p1, type2 p2) { return value; }  /* 2. definition */\nresult = function_name(arg1, arg2);                   /* 3. call */')
u += TABLE([['Term', 'Meaning'], ['Prototype', 'Declaration before the first call; parameter names optional; needed when the definition comes after the call so the compiler can check types'],
            ['Definition', 'Header (return type, name, parameters) plus the body in braces'], ['Formal parameters', 'Variables in the definition that receive values'], ['Actual arguments', 'Values/expressions in the call'],
            ['Return value', '`return expr;` sends one value back and ends the function; void returns nothing']], [1.4, 4.6])
u += B(['A function returns <b>only one value</b> (use pointers or arrays for more).', 'Variables inside a function (and its parameters) are <b>local</b>: exist only while it runs, invisible to others.'])
u += H('5. Parameter passing')
u += PL('Arguments are passed <b>by value</b> by default: the function gets a copy, so changes do not affect the caller. To modify the caller\'s variable, pass its address with a pointer (simulated pass by reference).')
u += TABLE([['Basis', 'Call by value', 'Call by reference (pointer)'], ['Passed', 'A copy of the value', 'The address'], ['Effect on original', 'None', 'Original changed through *p'], ['Call syntax', 'f(x)', 'f(&x)'],
            ['Parameter', 'void f(int n)', 'void f(int *n)'], ['Use', 'Calculations, read-only input', 'swap, modify in place, several results']], [1.3, 2.2, 2.6])
u += SNIP('/* swap_ref(&x, &y) swaps the originals */\nvoid swap_ref(int *a, int *b) { int t = *a; *a = *b; *b = t; }')
u += KEY('<b>Arrays as arguments</b>: the array name is the address of its first element, so the function works on the <b>original array</b> (changes are visible to the caller). The function cannot know the length, so <b>pass the size separately</b>: `void f(int x[], int n)` is the same as `void f(int *x, int n)`.')
u += H('6. Macros and the pre-processor')
u += PL('The <b>pre-processor</b> runs before the compiler. Lines starting with `#` are directives (text substitution and file inclusion), not C statements, and take no semicolon.')
u += TABLE([['Directive', 'Meaning'], ['#include <f.h>', 'Insert a system header'], ['#include "f.h"', 'Insert your own header; current folder searched first'], ['#define NAME value', 'Object-like macro: replace NAME with value (no memory used)'],
            ['#define F(x) expr', 'Function-like macro: replace F(arg) using the argument text'], ['#undef NAME', 'Remove a macro'], ['#ifdef / #ifndef / #else / #endif', 'Conditional compilation']], [2, 4])
u += B(['<b>Function-like macros</b> substitute text, so precedence can change meaning. Parenthesise every parameter and the whole expression: `#define SQR(x) ((x)*(x))`. `SQR_BAD(2+3)` with `x*x` becomes `2+3*2+3` = 11, not 25.',
        '`#define MAX(a, b) ((a) > (b) ? (a) : (b))`. Side effects repeat: `SQR(i++)` evaluates `i++` twice (unspecified).',
        '<b>Conditional compilation</b>: `#ifdef NAME ... #endif` keeps code only if the macro is defined (debug output). `#ifndef` is used as an <b>include guard</b> so a header is not processed twice.'])
u += TABLE([['Basis', 'Macro', 'Function'], ['Processed by', 'Pre-processor (text substitution)', 'Compiler (real code)'], ['Type checking', 'None', 'Yes'], ['Speed', 'No call overhead', 'Call and return overhead'],
            ['Code size', 'Grows with each use', 'One copy'], ['Side effects', 'Argument may be evaluated several times', 'Evaluated once'], ['Recursion', 'Not possible', 'Possible'], ['Best for', 'Constants, tiny expressions', 'Anything with logic']], [1.3, 2.6, 2.2])
u += H('7. Key programs from the notes')
u += SL('Call by value vs call by reference')
u += CODE("""void add_val(int n) { n = n + 10; }
void add_ref(int *n) { *n = *n + 10; }
void swap_val(int a, int b) { int t = a; a = b; b = t; }
void swap_ref(int *a, int *b) { int t = *a; *a = *b; *b = t; }
/* num=2: add_val(num) -> 2;  add_ref(&num) -> 12
   a=1,b=2: swap_val -> 1 2;  c=3,d=4: swap_ref(&c,&d) -> 4 3 */""")
u += SL('Passing an array (original is modified)')
u += CODE("""int find_min(int x[], int size) {
    int min = x[0];
    for (int i = 1; i < size; i++)
        if (x[i] < min) min = x[i];
    return min;
}
void double_all(int x[], int size) { for (int i = 0; i < size; i++) x[i] *= 2; }""", "a = {5,2,8,1,9}\nmin = 1\n10 4 16 2 18", side=False)
u += SL('String functions')
u += CODE("""char target[20], greet[30] = "Hello", tail[] = " Folks!";
strcpy(target, "Sayonara");       /* copied: Sayonara */
strcat(greet, tail);              /* joined: Hello Folks! */
strcmp("Jerry", "Jerry") == 0;    /* identical */
strcmp("Jerry", "Ferry") > 0;     /* Jerry is greater */
strstr("hello world", "wor");     /* -> world */""")
u += SL('Macros: parenthesise everything')
u += CODE("""#define SQR_BAD(x) x * x
#define SQR(x)     ((x) * (x))
#define MAX(a, b)  ((a) > (b) ? (a) : (b))""", "SQR_BAD(2+3) = 11\nSQR(2+3) = 25\nMAX(3,7) = 7")
u += SL('Function: prototype, call, definition')
u += CODE("""int sum(int, int);                      /* prototype */
int main(void) { printf("%d", sum(3, 4)); return 0; }
int sum(int a, int b) { return a + b; }   /* definition */""", "7")
go('Arrays, Strings & Functions', 3, 'Arrays, Strings & Functions', '8 hrs · 25% weightage', u)

# ============================== UNIT 4
u = []
u += H('1. Recursion')
u += KEY('<b>Recursion</b>: a function calls itself, directly (A calls A) or indirectly (A calls B, B calls A), to solve a problem by reducing it to a smaller version of the same problem.')
u += TABLE([['Part', 'Meaning', 'If missing'], ['Base case (stopping condition)', 'Smallest instance, solved directly with no further call', 'Infinite recursion → stack overflow'], ['Recursive case', 'Calls itself with a smaller argument moving toward the base case', 'Never reaches the base case']], [1.6, 2.6, 2])
u += SNIP('type func(args) {\n    if (smallest_case) return base_value;      /* 1. base case */\n    return combine(func(smaller_args));        /* 2. recursive case */\n}')
u += B(['<b>Call stack</b>: every call creates an <b>activation record (stack frame)</b> with parameters, locals and return address; frames are stacked LIFO. A pending call waits for the call it made. When the base case returns, frames pop one by one and each finishes on the way back (winding, then unwinding).',
        '<b>Stack overflow</b>: no reachable base case or very deep recursion fills the stack (segmentation fault). The argument must change toward the base case on every call.'])
u += SL('Kinds of recursion')
u += B(['<b>Direct</b> (calls itself) vs <b>indirect / mutual</b> (A calls B, B calls A).', '<b>Linear</b>: one recursive call per invocation (factorial, power, sum).', '<b>Tree / binary</b>: two or more calls (Fibonacci, Hanoi); calls can grow exponentially.',
        '<b>Tail recursion</b>: the recursive call is the very last action; some compilers turn it into a loop.'])
u += H('2. Factorial, Fibonacci, Ackermann')
u += KEY('<b>Factorial</b>: fact(0) = 1 (base); fact(n) = n × fact(n − 1) for n > 0. fact(n) uses <b>n + 1 frames</b>. Base case n == 0 is correct (0! = 1); n == 1 fails for n = 0. Iterative version: a loop with O(1) extra space.')
u += SNIP('long fact(int n) { if (n == 0) return 1; return n * fact(n - 1); }')
u += KEY('<b>Fibonacci</b>: 0, 1, 1, 2, 3, 5, 8, ...  fib(0) = 0, fib(1) = 1 (<b>two base cases</b>); fib(n) = fib(n − 1) + fib(n − 2) for n > 1.')
u += B(['Tree recursion <b>recomputes sub-problems</b> (fib(2) is evaluated 3 times in fib(5)). Calls grow about 1.6^n, i.e. exponential O(2^n); stack depth only O(n).',
        'Iterative: O(n) time, O(1) space. <b>Memoisation</b> (storing computed values) makes the recursive version O(n).'])
u += KEY('<b>Ackermann</b> (not primitive recursive; grows faster than any loop-based formula; double recursion):<br/>A(0, n) = n + 1<br/>A(m, 0) = A(m − 1, 1) for m > 0<br/>A(m, n) = A(m − 1, A(m, n − 1)) for m, n > 0')
u += B(['Trace A(1,2) = A(0, A(1,1)); A(1,1) = A(0, A(1,0)); A(1,0) = A(0,1) = 2; A(1,1) = A(0,2) = 3; A(1,2) = A(0,3) = <b>4</b>.', 'Values: A(2,3) = 9, A(3,2) = 29, A(3,3) = 61; A(4,1) = 65533. Never call with m ≥ 4 (stack overflow).'])
u += H('3. More recursion examples')
u += PL('Recipe: (1) find the base case, (2) express n through something smaller, (3) make every call move toward the base case.')
u += TABLE([['Problem', 'Recurrence'], ['Power b^e', 'power(b, 0) = 1; power(b, e) = b × power(b, e − 1)'], ['GCD (Euclid)', 'gcd(m, 0) = m; gcd(m, n) = gcd(n, m % n)  (gcd(48,18) = 6)'], ['Sum of digits', 'digit_sum(0) = 0; digit_sum(n) = n % 10 + digit_sum(n / 10)'],
            ['Palindrome', 'is_palin(l, r): if l >= r return 1; if s[l] != s[r] return 0; else recurse (l+1, r−1)']], [1.4, 4.6])
u += KEY('<b>Tower of Hanoi</b>: move n disks from the left peg to the right using the centre peg, one at a time, never a larger disk on a smaller. (1) move top n−1 disks left → centre; (2) move the biggest disk left → right; (3) move the n−1 disks centre → right. <b>Minimum moves = 2^n − 1</b> (3 disks: 7).')
u += SNIP('void hanoi(int n, char from, char to, char tmp) {\n    if (n == 0) return;\n    hanoi(n - 1, from, tmp, to);\n    printf("Move disk %d: %c -> %c\\n", n, from, to);\n    hanoi(n - 1, tmp, to, from);\n}')
u += TABLE([['Aspect', 'Recursion', 'Iteration'], ['Termination', 'Base case reached', 'Loop condition false'], ['State', 'Call stack (implicit)', 'Loop variables (explicit)'], ['Overhead', 'A call and frame per step', 'Minimal'], ['Memory', 'O(depth) stack', 'O(1) usually'],
            ['Risk', 'No base case → stack overflow', 'Wrong condition → infinite loop'], ['Prefer for', 'Tree/graph traversal, divide and conquer, Hanoi', 'Simple counting, summing']], [1.2, 2.6, 2.4])
u += H('4. Pointers: basics')
u += KEY('<b>Pointer</b>: a variable that stores the <b>address</b> of another variable. Uses: let a function change its caller\'s data, walk through arrays, dynamic memory, strings, structures, data structures.')
u += TABLE([['Operator', 'Name', 'Meaning'], ['&', 'address-of', '&x is the address of x'], ['*', 'dereference (value-at)', '*p is the value at the address held in p'], ['* in a declaration', 'pointer declarator', 'int *p; p is a pointer to int']], [1.2, 1.8, 3])
u += SNIP('int xyz = 50;\nint *ptr = &xyz;     /* ptr holds xyz\'s address;  *ptr == 50,  ptr == &xyz */')
u += B(['The pointer\'s <b>type</b> tells the compiler how many bytes to read on dereference (int * reads 4, char * reads 1). All pointers on a machine have the same size (8 bytes on 64-bit).', 'Print addresses with `%p` (cast to `void *`).',
        '<b>NULL pointer</b>: `int *p = NULL;` points nowhere; dereferencing it crashes, so test `if (p != NULL)`. <b>void pointer</b>: holds any address, must be cast before dereferencing (malloc returns one).',
        '<b>Uninitialised pointer</b> holds garbage; writing through it is undefined behaviour. <b>Dangling pointer</b> points to invalid memory (a finished function\'s local, freed heap memory).'])
u += H('5. Pointer arithmetic')
u += KEY('<b>Scale factor</b>: p + 1 moves by <b>sizeof(type)</b> bytes (to the next element), not 1 byte. New address = old address + n × sizeof(type). Example: int *p at 1000, p + 3 = 1000 + 3×4 = 1012.')
u += TABLE([['Operation', 'Allowed?', 'Effect'], ['p + n, p − n, p++, p--', 'Yes', 'Move by n elements'], ['p1 − p2', 'Yes (same array)', 'Number of elements between them'], ['p1 < p2, p1 == p2', 'Yes', 'Compare addresses'],
            ['p1 + p2', 'No', 'Adding two addresses is meaningless'], ['p * n, p / n', 'No', 'Not allowed']], [1.8, 1.4, 2.8])
u += PL('p + 1 moves: `char *` 1 byte, `short *` 2, `int *` / `float *` 4, `double *` / `long *` 8.')
u += H('6. Pointers and arrays')
u += TABLE([['Expression', 'Meaning'], ['A', 'Address of A[0] (base address); a constant pointer'], ['A + i', 'Address of A[i] (= &A[i])'], ['*(A + i)', 'Value of A[i] (= A[i])'], ['p = A; p[i] or *(p + i)', 'A pointer can be indexed like an array']], [2, 4])
u += B(['<b>Array name vs pointer variable</b>: `p = A; p++;` is fine, but `A++` or `A = p;` is an error (A is a constant address). `sizeof(A)` is the whole array (20 bytes for 5 ints); `sizeof(p)` is the pointer (8 bytes).',
        '<b>Pointer to an array</b>: `int (*q)[5] = &arr;` points to the whole array; q + 1 moves 5×4 = 20 bytes, whereas `int *p = arr;` moves 4 bytes. <b>Parentheses matter</b>: `int *q[5]` is an array of 5 pointers.'])
u += H('7. Pointer to pointer')
u += KEY('<b>Double pointer</b>: stores the address of another pointer. `int a = 100; int *ptr = &a; int **dptr = &ptr;` <b>**dptr → *ptr → a → 100</b>. Each * in a declaration adds a level of indirection; each * in an expression removes one.')
u += B(['`**dptr = 200;` changes a. `*dptr` is the inner pointer.', '<b>Uses</b>: letting a function change a pointer in its caller (e.g. allocate memory and hand it back), dynamic 2-D arrays, arrays of strings, `char **argv` in `main`.'])
u += H('8. Array of pointers and pointer to function')
u += B(['<b>Array of pointers</b>: `type *arr[size];` arr[i] is a pointer, *arr[i] the value. Common use: array of strings, `char *days[] = {"Mon", "Tuesday", "Wed"};` (each string has its own length).'])
u += TABLE([['Declaration', 'Meaning'], ['int *arr[3];', 'array of 3 pointers to int'], ['int (*arr)[3];', 'pointer to an array of 3 ints'], ['char *s[] = {"a","bc"};', 'array of strings (each points to a literal)'], ['char s[2][4] = {"a","bc"};', '2-D char array; always 2×4 bytes, wastes space']], [2.4, 3.6])
u += KEY('<b>Pointer to function</b>: stores a function\'s address so it can be called later (callbacks, menus, dispatch tables, qsort). <b>Syntax: return_type (*ptr)(param_types);</b> e.g. `int (*fp)(int, int) = add;` call `fp(3, 4)` or `(*fp)(3, 4)`. The parentheses are essential: `int *fp(int, int)` declares a function returning int *. Both `fp = func;` and `fp = &func;` work; the signature must match exactly.')
u += H('9. Passing and returning pointers')
u += B(['All C arguments are passed by value. To modify the caller\'s variable pass its address; `*p` reaches the original (this is why scanf needs `&var`).', 'A function can "return" several results through pointer parameters, e.g. `compute(a, b, &sum, &diff)`.',
        '`int *larger(int *p, int *q) { return *p > *q ? p : q; }` returns a pointer.', '<b>Never return a pointer to a local variable</b> (`int *f(void) { int x = 5; return &x; }`): it dangles. Return a pointer to a global/static variable, to something passed in, or to heap memory.'])
u += H('10. Key programs from the notes')
u += SL('Recursion')
u += CODE("""int power(int b, int e) { if (e == 0) return 1; return b * power(b, e - 1); }
int gcd(int m, int n)   { if (n == 0) return m; return gcd(n, m % n); }
int digit_sum(int n)    { if (n == 0) return 0; return n % 10 + digit_sum(n / 10); }
int ackermann(int m, int n) {
    if (m == 0) return n + 1;
    if (n == 0) return ackermann(m - 1, 1);
    return ackermann(m - 1, ackermann(m, n - 1));
}
/* power(2,10)=1024  gcd(48,18)=6  digit_sum(4096)=19
   ackermann: A(1,2)=4  A(2,3)=9  A(3,2)=29  A(3,3)=61 */""")
u += SL('Tower of Hanoi, 3 disks (2^3 − 1 = 7 moves)')
u += OUTBOX("""hanoi(3, 'L', 'R', 'C'):
Move disk 1: L -> R     Move disk 3: L -> R
Move disk 2: L -> C     Move disk 1: C -> L
Move disk 1: R -> C     Move disk 2: C -> R
                        Move disk 1: L -> R""")
u += SL('Pointer arithmetic and arrays')
u += CODE("""int x[5] = {10, 20, 30, 40, 50};
int *p = &x[1];                /* *p = 20 */
p++;                           /* *p = 30, now x[2] */
p = p + 2;                     /* *p = 50, now x[4] */
printf("%ld", p - &x[1]);      /* 3 elements apart */
/* A[2] == *(A+2) == 2[A] ;  sizeof(A)=20, sizeof(p)=8 */""")
u += SL('Double pointer')
u += CODE("""int a = 100, b = 7;
int *ptr = &a;  int **dptr = &ptr;
**dptr = 200;                  /* a is now 200 */
void set(int **pp) { **pp = 99; }          /* set(&ptr): a = 99 */
void retarget(int **pp, int *o) { *pp = o; }   /* retarget(&ptr,&b): *ptr = 7 */""")
u += SL('Function pointer, pointer parameters')
u += CODE("""int add(int a, int b) { return a + b; }
int (*fp2)(int, int) = add;    /* fp2(3, 4) -> 7 */
void apply(int arr[], int n, int (*fn)(int)) {
    for (int i = 0; i < n; i++) arr[i] = fn(arr[i]);   /* apply(a, 4, square) */
}
int compute(int a, int b, int *psum, int *pdiff) {
    *psum = a + b;  *pdiff = a - b;  return a * b;
}
/* apply(a, 4, square) on {1,2,3,4} -> 1 4 9 16
   compute(10, 3, &s, &d) -> sum=13 diff=7 prod=30 */""")
go('Recursion & Pointers', 4, 'Recursion & Pointers', '8 hrs · 20% weightage', u)

# ============================== UNIT 5
u = []
u += H('1. Structures')
u += KEY('<b>Structure</b>: a user-defined data type that groups related variables of <b>different types</b> under one name. The items are <b>members</b> (fields).')
u += SNIP('struct tag_name { data_type member1; data_type member2; ... };   /* note the semicolon */\nstruct tag_name var1, var2;')
u += B(['A definition only describes a layout and <b>allocates no memory</b>; memory is allocated when a variable is declared. Members sit one after another (with possible padding); sizeof is at least the sum of members.',
        '<b>Dot operator</b>: `s.fees = 45000.0;`. <b>Initialiser list</b> (declaration order): `struct student s = {1, "Rahul", 45000};`. <b>Designated initialisers</b> (C99, any order): `{.roll = 1, .name = "Rahul"}`, the rest become 0.',
        'A char-array member cannot be assigned with `=`; use `strcpy(s.name, "Rahul")`.', 'A whole struct <b>can be copied with =</b> (all members, including arrays) but <b>cannot be compared with ==</b>; compare member by member.',
        '<b>typedef</b> gives an existing type a new name; with structs it removes the need to write `struct` each time: `typedef struct { float real, imag; } COMPLEX;`.'])
u += KEY('<b>Padding</b>: the compiler aligns each member to a multiple of its own size and inserts unused bytes, so sizeof(struct) can exceed the sum of members and member order can change it. Example (4-byte int): `{char c; int i; char d;}` = 12 bytes; `{int i; char c; char d;}` = 8 bytes.')
u += H('2. Nested structures and arrays of structures')
u += B(['<b>Nested structure</b>: a struct used as a member of another. Access with chained dots: `outer.inner.member` (e.g. `s1.dob.mm`). Declare inner structs <b>before</b> the outer one.',
        'A structure <b>cannot contain itself</b> (infinite size) but can contain a <b>pointer to its own type</b>: `struct node { int data; struct node *next; };` (basis of linked lists).',
        '<b>Array of structures</b>: `struct student st[50];` stores many records contiguously. `st[i]` is one record, `st[i].cgpa` a member, `st[i].name[j]` the j-th character of the i-th name. `&st[i].cgpa` means `&(st[i].cgpa)`.',
        'Initialise: `struct student st[3] = {{8.5,"A"},{9.0,"B"},{7.8,"C"}};`. Access: index first, then dot. Whole records can be copied or swapped with `=`. Typical loops: total, average, running maximum.'])
u += H('3. Structures and functions')
u += B(['A struct can be passed to and returned from a function. By default it is <b>passed by value</b>: the function gets a copy of all members, so the original is unchanged.',
        'To modify the original (and avoid copying a big struct) pass a <b>pointer</b> and use the arrow operator: <b>`ptr->member` is exactly `(*ptr).member`</b>. Use `const struct S *p` when the function only reads.',
        'A struct can be returned by value (arrays inside it are copied too). Declare the struct <b>outside main()</b> so every function sees the type.'])
u += KEY('<b>Precedence trap</b>: `*ptr.roll` is an error (dot binds tighter than *). `++ptr->roll` increments the member roll, not ptr. `(++ptr)->roll` moves ptr to the next struct first, then reads roll.')
u += H('4. Union')
u += KEY('<b>Union</b>: declared like a structure but <b>all members share the same memory</b>. Size = size of the largest member (plus padding). Only one member is valid at a time; writing one overwrites the others. Saves memory when a value can be one of several types but never more than one at once.')
u += SNIP('union union_name { data_type var1; data_type var2; ... };\n/* members accessed via . and -> like a struct */')
u += TABLE([['Parameter', 'Structure', 'Union'], ['Keyword', 'struct', 'union'], ['Size', 'Sum of members (+ padding)', 'Largest member (+ padding)'], ['Memory', 'Each member has its own storage', 'All members share storage'],
            ['Overlap', 'None; members independent', 'Full; writing one corrupts the others'], ['Access', 'All members usable together', 'Only the last written member is valid'], ['Use case', 'Several fields together', 'Save memory when only one alternative is needed']], [1, 2.6, 2.6])
u += PL('Keep a <b>type flag</b> next to the union to record which member is valid.')
u += H('5. Dynamic memory allocation')
u += PL('Automatic variables and arrays live on the <b>stack</b> and need a size known at compile time. <b>Dynamic memory allocation</b> requests memory from the <b>heap</b> at run time, so you allocate exactly what you need and release it when done. Functions are declared in `<stdlib.h>`.')
u += TABLE([['Basis', 'Stack (automatic)', 'Heap (dynamic)'], ['Size fixed', 'At compile time', 'At run time'], ['Lifetime', 'Until the function returns', 'Until free() (or program ends)'], ['Managed by', 'Compiler', 'Programmer (malloc / free)'],
            ['Use', 'Locals, fixed arrays', 'User-sized arrays, linked lists, large data']], [1.2, 2.4, 2.8])
u += KEY('<b>malloc</b>: `ptr = (type *) malloc(byte_size);` allocates one contiguous block, returns `void *`, memory <b>not initialised</b> (garbage); returns <b>NULL on failure</b>, so always check.<br/><b>calloc</b>: `ptr = (type *) calloc(n, element_size);` allocates n blocks, every byte <b>zeroed</b>; two arguments.<br/><b>realloc</b>: `realloc(ptr, new_size)` resizes a block; data preserved (up to the smaller size), new bytes uninitialised; the block may move, so use the returned pointer; on failure returns NULL and the old block stays valid (assign to a temporary first).<br/><b>free</b>: `free(ptr);` returns the block to the heap; free each block exactly once, then set `ptr = NULL`.')
u += TABLE([['Basis', 'malloc()', 'calloc()'], ['Arguments', '1 (total bytes)', '2 (count, element size)'], ['Initialisation', 'No (garbage)', 'Yes (all zero)'], ['Speed', 'Slightly faster', 'Slightly slower'], ['Syntax', 'malloc(n * sizeof(T))', 'calloc(n, sizeof(T))']], [1.2, 2.4, 2.4])
u += TABLE([['Memory error', 'What happens', 'Prevention'], ['Memory leak', 'Block never freed; memory slowly consumed', 'Pair every malloc with one free'], ['Dangling pointer', 'Using a pointer after free', 'Set ptr = NULL after free'],
            ['Double free', 'free twice: undefined behaviour', 'Free once; NULL the pointer'], ['Buffer overflow', 'Writing beyond the allocated n elements', 'Valid indices 0 to n−1'], ['Unchecked NULL', 'Using the result of a failed malloc', 'Check right after allocating']], [1.3, 2.7, 2.2])
u += H('6. File management')
u += PL('Variables vanish when a program ends; a <b>file</b> is a named collection of data on disk that persists. C uses a <b>file pointer</b> `FILE *fp` (declared in `<stdio.h>`) passed to every file function.')
u += TABLE([['Basis', 'Text file', 'Binary file'], ['Data', 'ASCII characters', 'Raw bytes as in memory'], ['Readable by', 'Any text editor', 'Only a program that knows the layout'], ['Examples', '.txt, .c, .csv', '.bin, .dat, images, executables'],
            ['Numbers', 'Digit characters ("146")', 'Raw 4-byte int/float'], ['Size', 'Usually larger', 'Usually smaller'], ['Functions', 'fprintf, fscanf, fgets, fputs, fgetc, fputc', 'fread, fwrite']], [1.2, 2.5, 2.5])
u += KEY('<b>fopen / fclose</b>: `FILE *fp = fopen("filename", "mode");` returns <b>NULL</b> if the file cannot be opened (always test it). `fclose(fp);` flushes buffers and releases the file; forgetting it can lose data.')
u += TABLE([['Mode', 'Meaning', 'File exists', 'Does not exist'], ['"r"', 'Read only', 'Opens at start', 'Returns NULL'], ['"w"', 'Write only', 'Truncated to 0 (old content lost)', 'Created'], ['"a"', 'Append (write at end)', 'Writes after existing data', 'Created'],
            ['"r+"', 'Read and write', 'Opens, keeps content', 'Returns NULL'], ['"w+"', 'Write and read', 'Truncated', 'Created'], ['"a+"', 'Append and read', 'Reads anywhere, writes at end', 'Created'], ['add "b"', 'Binary mode ("rb", "wb")', 'same', 'same']], [0.8, 1.8, 2.4, 1.4])
u += PL('Three streams are always open: <b>stdin</b> (keyboard), <b>stdout</b> (screen), <b>stderr</b>. `printf(...)` ≡ `fprintf(stdout, ...)`; `scanf(...)` ≡ `fscanf(stdin, ...)`. `exit(0)` (stdlib.h) ends the program from any function; 0 = success.')
u += TABLE([['Function', 'Direction', 'Description'], ['fgetc(fp)', 'Read', 'One character; returns int (EOF at end)'], ['fputc(c, fp)', 'Write', 'One character'], ['fgets(s, n, fp)', 'Read', 'Up to n−1 chars, stops after \\n, adds \\0; NULL at end'],
            ['fputs(s, fp)', 'Write', 'A string (no newline added)'], ['fscanf(fp, ...)', 'Read', 'Formatted read; returns items read, or EOF'], ['fprintf(fp, ...)', 'Write', 'Formatted write'], ['feof(fp)', 'Query', 'True only after a read has tried to pass the end'],
            ['ferror(fp)', 'Query', 'True if a file error occurred'], ['fseek(fp, off, whence)', 'Seek', 'SEEK_SET (start), SEEK_CUR, SEEK_END'], ['ftell(fp)', 'Query', 'Current byte position'], ['rewind(fp)', 'Seek', 'Back to start (= fseek(fp, 0, SEEK_SET))'],
            ['fread / fwrite', 'Binary', 'Read / write whole blocks of bytes']], [1.7, 0.9, 3.6])
u += B(['<b>fgetc returns an int</b>, so store it in an int; a char confuses 255 with EOF (−1) and may loop forever where char is unsigned.',
        '<b>End of file</b>: <b>never `while (!feof(fp))`</b>; feof turns true only after a failed read, so the last value is processed twice. Test the return value instead: `fscanf(...) == 1`, `fgets(...) != NULL`, `(c = fgetc(fp)) != EOF`.',
        '<b>Random access</b>: files are read sequentially by default. `fseek(fp, 4, SEEK_SET)` jumps to byte 4; `fseek(fp, -1, SEEK_END)` goes to the last byte; `ftell` reports the position; `rewind` returns to start. File size: `fseek(fp, 0, SEEK_END); ftell(fp);`.',
        '<b>Binary files</b>: `fwrite(&data, size, count, fp)` copies count items of size bytes from memory to the file; `fread` does the reverse. Compact and fast, but not human-readable and not portable between different layouts. e.g. `fwrite(out, sizeof(struct student), 3, fp);`.'])
u += H('7. Key programs from the notes')
u += SL('Structure: initialise, copy, nested access')
u += CODE("""struct student { int roll; char name[20]; float fees; };
struct student s1 = {1, "Rahul", 45000.0f};
struct student s2 = {.name = "Asha", .roll = 2};   /* fees = 0 */
struct student s3 = s1;               /* whole-struct copy */
strcpy(s3.name, "Meera");  s3.fees += 1500;     /* s1 unaffected */
/* nested: s1.dob.mm = 10;   sizeof(struct student) = 28 */""", "1 Rahul 45000.00\n2 Asha 0.00\n1 Meera 46500.00", side=False)
u += SL('Structure by value, by pointer')
u += CODE("""typedef struct { float r, i; } COMPLEX;
COMPLEX add(COMPLEX a, COMPLEX b) {           /* by value, returns struct */
    COMPLEX t;  t.r = a.r + b.r;  t.i = a.i + b.i;  return t;
}
void scale(COMPLEX *z, float k) { z->r *= k;  z->i *= k; }   /* modifies original */
/* x = {4,5}, y = {10,15}:  add -> 14 + 20i ;  scale(&x, 2) -> 8 + 10i */""")
u += SL('Union: members share memory')
u += CODE("""union height { char fps[8]; int cgs; float mks; };
struct person { int id; char kind; union height h; };
union height u;
u.cgs = 178;   /* as int: 178 */
u.mks = 1.78f; /* overwrites: float 1.78, int is now garbage */""", "sizeof(union height) = 8\nsizeof(struct person) = 16", side=False)
u += SL('malloc, calloc, realloc, free')
u += CODE("""int *arr = (int *) malloc(n * sizeof(int));     /* uninitialised */
if (arr == NULL) { printf("Allocation failed\\n"); return 1; }
free(arr);  arr = NULL;
int *a = (int *) calloc(5, sizeof(int));        /* five zeros */
int *tmp = (int *) realloc(a, 8 * sizeof(int)); /* grow to 8 */
if (tmp == NULL) { free(a); return 1; }         /* old block still valid */
a = tmp;""")
u += SL('Write a file, read it back line by line')
u += CODE("""FILE *fp = fopen("notes.txt", "w");
if (fp == NULL) { printf("cannot open file\\n"); return 1; }
fprintf(fp, "Line one\\n");  fputs("Line two\\n", fp);  fclose(fp);
fp = fopen("notes.txt", "r");
while (fgets(line, sizeof line, fp) != NULL)   /* NULL at end of file */
    printf("read: %s", line);
fclose(fp);""", "read: Line one\nread: Line two", side=False)
u += SL('Sum of integers in a file; binary records')
u += CODE("""while (fscanf(fp, "%d", &x) == 1) { sum += x; n++; }   /* Sum = 146, Count = 8 */
fwrite(out, sizeof(struct student), 3, fp);          /* write 3 records */
size_t got = fread(in, sizeof(struct student), 3, fp);   /* read them back */
fseek(fp, 4, SEEK_SET);  fseek(fp, 2, SEEK_CUR);  fseek(fp, -1, SEEK_END);
/* "ABCDEFGHIJ": pos 4 = E, then 7 = H, then 9 = J; file size = 10 bytes */""")
go('Structures, Memory & Files', 5, 'Structures, Memory & Files', '10 hrs · 20% weightage', u)
