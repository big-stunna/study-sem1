from sollib import *

s = []
s += SEC('Theory')
s += Q(1, 'What is problem solving in programming? Basic steps?',
  'Turning a real-world problem into a precise, step-by-step procedure a computer can execute.',
  ('s', ['<b>Define</b> the problem: inputs, outputs, constraints.', '<b>Plan</b> the logic: algorithm, flowchart or pseudocode.',
         '<b>Code</b> it in a programming language.', '<b>Compile and test</b>: fix syntax and logic errors.',
         '<b>Document and maintain</b> the program.']))
s += Q(2, 'Steps to translate a C program into an executable?',
  ('s', ['<b>Edit</b>: write `prog.c`.', '<b>Preprocess</b>: expand `#include` and `#define`, strip comments.',
         '<b>Compile</b>: check syntax, produce assembly then object code `prog.o`.',
         '<b>Link</b>: join `prog.o` with library code (e.g. `printf`) to make `a.out`.',
         '<b>Load and run</b>: the loader copies it into memory and starts it.']))
s += Q(3, 'Advantages of writing an algorithm before the program?',
  ('b', ['Logic is fixed first, so coding is only translation.', 'Language independent: the same algorithm works in C, Java or Python.',
         'Errors are caught early, when they are cheap to fix.', 'Easy to explain, review and debug.', 'Shows the efficiency of the approach before any code exists.']))
s += Q(4, 'Role of compiler, linker and loader?',
  *[tbl([['Tool', 'Role'], ['<b>Compiler</b>', 'Translates the whole source into object code; reports syntax errors.'],
         ['<b>Linker</b>', 'Combines object files and library code, resolves function addresses into one executable.'],
         ['<b>Loader</b>', 'OS part that copies the executable into RAM and starts execution.']], [1, 5])])
s += Q(5, 'High-level language? Compiler vs interpreter?',
  'A <b>high-level language</b> is close to English and independent of the machine (C, Java, Python). It must be translated to machine code.',
  tbl([['Compiler', 'Interpreter'], ['Translates the whole program at once', 'Translates and runs line by line'],
       ['Shows all errors after compiling', 'Stops at the first error'], ['Faster execution', 'Slower execution'],
       ['Creates a separate executable', 'No executable file'], ['C, C++', 'Python, JavaScript']], [1, 1]))
s += Q(6, 'Characteristics of a good algorithm?',
  ('b', ['<b>Input</b>: zero or more well-defined inputs.', '<b>Output</b>: at least one result.', '<b>Definiteness</b>: every step is clear and unambiguous.',
         '<b>Finiteness</b>: it terminates after a finite number of steps.', '<b>Effectiveness</b>: every step is simple enough to be carried out.',
         'Also: correct, efficient, language independent.']))
s += Q(7, 'Algorithm vs program?',
  tbl([['Algorithm', 'Program'], ['Step-by-step plan for solving a problem', 'Algorithm written in a programming language'],
       ['Plain English or pseudocode', 'Strict syntax of one language'], ['Written first, at design time', 'Written after, at implementation time'],
       ['Machine independent, cannot be run', 'Compiled and executed by a computer']], [1, 1]))
s += Q(8, 'Programming paradigm? Types with examples?',
  'A <b>paradigm</b> is a style or way of organising a program.',
  tbl([['Paradigm', 'Idea', 'Example'], ['Procedural', 'Sequence of instructions grouped in functions', 'C, Pascal'],
       ['Object-oriented', 'Objects bundle data and methods; encapsulation, inheritance, polymorphism', 'Java, C++'],
       ['Functional', 'Computation as pure functions, no changing state', 'Haskell, Lisp'],
       ['Logic', 'Facts and rules; the system infers answers', 'Prolog']], [1.2, 3.6, 1.2]))
s += Q(9, 'Procedural vs object-oriented vs functional?',
  tbl([['', 'Procedural', 'Object-oriented', 'Functional'], ['Unit', 'Procedures / functions', 'Classes and objects', 'Pure functions'],
       ['Data', 'Shared, global data', 'Hidden inside objects', 'Immutable'], ['Approach', 'Top-down', 'Bottom-up', 'Expression evaluation'],
       ['Example', 'C', 'Java', 'Haskell']], [0.8, 1.4, 1.4, 1.4]))
s += Q(10, 'How do paradigms influence design? Why is C procedural?',
  'The paradigm decides how the code is organised: procedural splits it into functions, OO into classes, functional into composed functions. It affects reuse, security of data and ease of maintenance.',
  ('a', 'C is <b>procedural</b> because programs are built from functions called in sequence, with data kept in variables and structures separate from the functions. C has no classes or objects.'))
s += Q(11, 'Algorithm vs flowchart?',
  tbl([['Algorithm', 'Flowchart'], ['Written in words, step by step', 'Drawn with standard symbols and arrows'],
       ['Easy to write, harder to see flow', 'Shows the flow at a glance'], ['Good for detail', 'Good for decisions and loops'],
       ['Easy to modify', 'Harder to modify']], [1, 1]))
s += Q(12, 'Difference between the two for the same problem (add two numbers)?',
  'Same logic, different form: the algorithm describes it in text, the flowchart in shapes.',
  flowbox(['1. Start', '2. Read A, B', '3. SUM = A + B', '4. Print SUM', '5. Stop'],
          [('start', 'Start'), ('io', 'Read A, B'), ('proc', 'SUM = A + B'), ('io', 'Print SUM'), ('stop', 'Stop')]))

s += SEC('Algorithm and flowchart')
s += Q(1, 'Add two numbers', 'See theory Q12 above: <b>SUM = A + B</b>.')
s += Q(2, 'Average of three numbers',
  flowbox(['1. Start', '2. Read A, B, C', '3. AVG = (A + B + C) / 3', '4. Print AVG', '5. Stop'],
          [('start', 'Start'), ('io', 'Read A, B, C'), ('proc', 'AVG = (A+B+C)/3'), ('io', 'Print AVG'), ('stop', 'Stop')]))
s += Q(3, 'Area and perimeter of a rectangle',
  flowbox(['1. Start', '2. Read L, B', '3. AREA = L × B', '4. PERI = 2 × (L + B)', '5. Print AREA, PERI', '6. Stop'],
          [('start', 'Start'), ('io', 'Read L, B'), ('proc', 'AREA = L*B'), ('proc', 'PERI = 2*(L+B)'), ('io', 'Print AREA, PERI'), ('stop', 'Stop')]))
s += Q(4, 'Area of a circle',
  flowbox(['1. Start', '2. Read R', '3. AREA = 3.14159 × R × R', '4. Print AREA', '5. Stop'],
          [('start', 'Start'), ('io', 'Read R'), ('proc', 'AREA = 3.14159*R*R'), ('io', 'Print AREA'), ('stop', 'Stop')]))
s += Q(5, 'Celsius to Fahrenheit',
  flowbox(['1. Start', '2. Read C', '3. F = (C × 9 / 5) + 32', '4. Print F', '5. Stop'],
          [('start', 'Start'), ('io', 'Read C'), ('proc', 'F = C*9/5 + 32'), ('io', 'Print F'), ('stop', 'Stop')]))
s += Q(6, 'Simple interest',
  flowbox(['1. Start', '2. Read P, R, T', '3. SI = (P × R × T) / 100', '4. Print SI', '5. Stop'],
          [('start', 'Start'), ('io', 'Read P, R, T'), ('proc', 'SI = P*R*T/100'), ('io', 'Print SI'), ('stop', 'Stop')]))

if __name__ == '__main__':
    ok = build_sheet('../Assignment1_Solutions.pdf', 1, 'Unit 1 · Basics of Programming', '#1f3a5f', s, '12 theory + 6 algorithm/flowchart')
    print('OK' if ok else 'FAILED')
