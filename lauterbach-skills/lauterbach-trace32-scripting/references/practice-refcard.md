<!-- @Copyright: (C) 1989-2026 Lauterbach GmbH, licensed for use with TRACE32(R) only, see the skill's LICENSE.txt -->
# PRACTICE Reference Card

Source: t32chat prompt `practice_reference_card` (for TRACE32 release 2022/02 or later). Details: `practice_user.pdf`, `practice_ref.pdf`, `training_practice.pdf`.


PRACTICE, Lauterbach's own scripting language, is used to write start-up scripts, automate tests, and to customize the TRACE32 GUI. The file extension is `*.cmm`. For test automation, TRACE32 also supports Python.

## Run a PRACTICE Script

In TRACE32, choose File menu Run Script. Or at the TRACE32 command line, type `CD.DO *`. Or drag and drop the PRACTICE file into TRACE32's command line.

## Create and Debug PRACTICE Scripts

- `PEDIT *`: Open an editor to create a script
- `PSTEP *`: Open a script for debugging
- `PMACRO.RESet`: Delete all PRACTICE macros
- `PBREAK.set 5 file.cmm`: Set a breakpoint in line 5 of script
- `PBREAK.List`: View, add, edit, delete breakpoints in scripts
- `PLIST`: Show the currently active script

## Record TRACE32 Commands

```cmm
LOG.OPEN "~~~/t32.log" ; open file t32.log
; execute some TRACE32 commands
; or do mouse actions here
LOG.CLOSE ; close file and stop logging function
```
`HISTory.SAVE` will just save the history of command line entries.

## Comments in Script Files

Single-line comments start with `;` or `//`. Multi-line comments do not exist. The command `Var.` allows just `//` as comment beginning keyword.

## Get Help for a Command

To get the details of a specific command, type the command in the TRACE32 command line, add a space, then press F1.

## Demo Files

Choose "Help" menu -> "Demo Scripts".

## Copy Current TRACE32 Settings

`ClipSTOre <item>` copies a script for the selected item to your clipboard, where `<item>` is for example:
- `Win`: Currently open windows and their positions
- `SYStem`: `SYStem.state` and `SYStem.CONFIG`
- `Break`: All breakpoints shown in `Break.List` window

## Path Prefixes and Functions

- `./`: Working directory `OS.PresentWorkingDirectory()`
- `~/`: User's home folder `OS.PresentHomeDirectory()`
- `~~/`: System directory `OS.PresentSystemDirectory()`
- `~~~/`: Temporary directory `OS.PresentTemporaryDirectory()`
- `~~~~/`: Active script location `OS.PresentPracticeDirectory()`

Example:

```cmm
DIR ~/
; example for use of path function
LOCAL &psd
&psd=OS.PresentSystemDirectory()
DO &psd/hardware/s32g2/s32g2_connect_m7_0.cmm
```
TRACE32 can handle forward slashes "/" on all operating systems.

## Literals

- Decimal: `197.`
- Float: `197.0` or `9.75` or `1.3e+34`
- Hexadecimal: `0xC5`
- Binary: `0y0011000101`
- Bitmask: `0y0011xx01xx`
- Hexmask: `0x10xx`
- Character: `'a'`
- Address: `P:0x100`
- Addr. with Segment: `P:0x02:0x100`
- Addr. with Machine: `NP:1:::0x02:0x100`
- Address Range: `P:0x100--0x1ff` or `P:0x100++0x0ff`
- Boolean: `TRUE()` or `FALSE()`
- String: `"abc"` or `"escape ""quotes"" "`
- HLL Symbol `main` or `` `main` ; backticks for symbol with special characters``

## Operator Precedence

1. `( )`, `{ }`: Brackets (highest priority)
2. `--`, `++`, `..`: Ranges
3. `+`, `-`, `~`, `!`: Signs, Binary NOT, Logical NOT
4. `<<`, `>>`: Shift operations
5. `*`, `/`, `%`: Multiplication, Division, Modulo
6. `+`, `-`, `+`: Add, Subtract, Concatenate
7. `==`, `!=`, `>=`, `<=`, `>`, `<`: Comparisons
8. `&`: Binary AND
9. `^`: Binary XOR
10. `|`: Binary OR
11. `&&`: Logical AND
12. `^^`: Logical XOR
13. `||`: Logical OR (lowest priority)

Note: No whitespaces before or after operators, since whitespaces are interpreted as separators.

## Whitespace

PRACTICE is **whitespace sensitive**. There must be at least one after every command, e.g.:
- `WHILE(&i>5)` is wrong (error: unknown command)
- `WHILE (&i>5)` is correct

Expressions like `(5+0x20)|0x100` **must not** contain any whitespaces.

## Declare and Initialize PRACTICE Macros (Variables)

```cmm
PMACRO.EXPLICIT ; enforce explicit declaration
GLOBAL &SessionStart
LOCAL &msg1 &started &linecount
PRIVATE &val1 &val2
&SessionStart=DATE.DATE()
&msg1="Hello World!" ; no spaces at =
&started=TRUE()
&linecount=0. ; note the trailing dot
&val1=Var.VALUE(flags[3]) ; assign value of C variable
&val2=Data.Byte(D:0x345f) ; assign a memory value
```

PRACTICE macros (variables) are simple text buffers. Macros are supported only in PRACTICE script files and are maintained on the PRACTICE stack. Check if an existing macro is initialized or not with: `IF "&var"!=""`

**Private macros** exist inside the declaring block and are erased when the block ends. They are only visible in the declaring block and sub-blocks (`IF`, `WHILE`, etc.).

**Local macros** are like the private ones but are additionally visible inside their sub-routines, and sub-scripts.

**Global macros** are visible everywhere. They are not erased when the declaring file or block ends and stay alive after the script execution has finished or no script is executed.

## Quoting and Unquoting Macros

PRACTICE processes each line in three steps: **Replace** macros with their text, **Evaluate** expressions in the result, then **Execute** the command. Understanding this is essential for correct macro usage.

### Unquoted Macros (`&macro`)

Use unquoted macros when you want **expressions evaluated**:

```cmm
&result="5+4"
PRINT &result           ; → prints 9 (expression evaluated)

&addr=0x1000
Data.dump &addr         ; → address is evaluated
```

Use unquoted macros for values that should be interpreted as numbers, addresses, or expressions.

### Quoted Macros (`"&macro"`)

Use quoted macros when you want **string literals** (no expression evaluation):

```cmm
&msg="Hello World"
PRINT "&msg"            ; → prints Hello World (correct)
PRINT &msg              ; → ERROR (Hello and World treated as symbols)

&path="C:\Program Files"
DIR "&path"             ; → quotes preserve spaces and backslashes
```

Use quoted macros for file paths, messages, or any string containing spaces or special characters.

### Special Case: `ENTRY` vs `PARAMETERS`

The `ENTRY` command includes surrounding quotes in the macro value; use `PARAMETERS` to avoid this:

```cmm
; Using ENTRY (requires workaround)
GOSUB mysub "&mystring"
SUBROUTINE mysub
(
    ENTRY &r
    &r=&r               ; removes quotes
    RETURN
)

; Using PARAMETERS (cleaner)
GOSUB mysub "&mystring"
SUBROUTINE mysub
(
    PARAMETERS &r       ; quotes handled automatically
    RETURN
)
```

Prefer `PARAMETERS` in new code.

HLL program variables are only accessible in PRACTICE via the functions and commands from the `Var` group, such as `Var.VALUE()`.

## TRACE32-Internal C-Style Variables

```cmm
; create integer \i on local PRACTICE stack frame
Var.NEWLOCAL int \i
; create character array \myStr on global PRACTICE stack frame
Var.NEWGLOBAL char[10][128] \myStr
Var.Set \i=0x42
Var.Set \myStr[5]="hello"
ECHO %Hex Var.VALUE(\i)
ECHO Var.STRing(\myStr[5])
Var.View %all \i \myStr
```

## Functions on the Command Line

```cmm
; show CPU selected with SYStem.CPU
ECHO SYStem.CPU()
; show value of environment variable USER
ECHO OS.ENV(T32ID)
```

## IF... ELSE IF... ELSE...

```cmm
IF CPUIS("A2F200")
(
    &FlashSize=0x40000
)
ELSE IF CPUIS("A2F500")
(
    &FlashSize=0x80000
)
ELSE
    ECHO %ERROR "FLASH size of CPU type is unknown"
```

## Loops

Important: `BREAK` can NOT be used to exit PRACTICE loops, as it is already defined as the root command for breakpoints.
Instead, to exit a loop use an appropriate exit condition as shown below (preferred). Another option is to use `GOTO`.

### WHILE Loop

```cmm
PRIVATE &i
&i=0.
WHILE &i<10.
(
    ECHO "Count: " &i
    &i=&i+1.
)
```

### Repeat While Loop (do-while loop)

```cmm
PRIVATE &lic

OPEN #1 "~~/license.t32" /Read
RePeaT
(
    READ #1 %LINE &lic
    ECHO "&lic"
)
WHILE !FILE.EOFLASTREAD() ; loop if not end of file
CLOSE #1
```

### Unconditional Repetition and Pausing Scripts

```cmm
ECHO "Please wait 5. sec "

; loop 50 times, increase progress bar
RePeaT 50.
(
    ; write * at end of previous line
    ECHO %CONTinue "*"
    ; pause script for 100.ms
    WAIT 100.ms
)
```

Pausing scripts: `WAIT !STATE.RUN() 2.s`: wait until the optional condition (`!STATE.RUN()`) is true and maximal specified period (two seconds).

## Custom Event Handlers

```cmm
(
    ; set up error event handler for this block
    ON ERROR GOSUB loadError
    Data.LOAD.Elf "demo.elf" ; file might not exist
)
SUBROUTINE loadError
(
    ECHO %ERROR "Cannot load file"
    ENDDO
)
```

## Parameter Exchange with a Sub-Routine

```cmm
PRIVATE &failed &addr
Data.PATTERN VM:0x00--0xff /RANDOM
GOSUB copydata "VM:0x00" "VM:0x100" "16."
RETURNVALUES &failed &addr

IF &failed
    ECHO "Failed at &addr"
ENDDO

SUBROUTINE copydata
(
    PARAMETERS &from &to &size
    PRIVATE &err &eaddr
    Data.COPY &from++(&size-1) &to
    Data.ComPare &from++(&size-1) &to
    &err=FOUND() ; return TRUE() or FALSE()
    &eaddr=ADDRESS.OFFSET(TRACK.ADDRESS())
        RETURN "&err" "&eaddr"
)
```

## Parameter Exchange with a Sub-Script

`caller-world.cmm` (file1):

```cmm
PRIVATE &answer
DO "~~~~/world.cmm" "Hello World!"
RETURNVALUES &answer
DIALOG.OK &answer
ENDDO
```
`world.cmm` (file 2):

```cmm
; implicitly declares &msg as private macro and assigns the passed argument value to it
PARAMETERS &msg
PRIVATE &result
DIALOG.MESSAGE "&msg"
&result="Hello User!"
ENDDO "&result"
```

## TRACE32 Start-Up Parameters

At the command prompt of your operating system:
`t32m* [-c <conf> [arg]] [-s <script> [arg]]`

Example:
`t32marm -c config.t32 20010 -s mysetup.cmm USER`

In your TRACE32 configuration file (`config.t32`) e.g.:

```t32
IC=NETASSIST
PORT=${1} ; use parameterized port number
```
In your start-up script (`mysetup.cmm`) e.g.:

```cmm
LOCAL &parameter ; declare local macro
ENTRY &parameter ; assign parameter value
ECHO "Env. variable: "+OS.ENV(&parameter)
```

## Commands

Taken from `ide_user.pdf` (PowerView User's Guide)

## Command Structure

Most commands consist of a command word, parameters, and options. The command word consists of several tokens, which are separated by a dot. Commands are combined into command groups whereby the first token of the command designates the command group. The other tokens define subcommands.

Commands can be preceded by a pre-command. Examples of pre-commands are `ChDir` (for changing the directory), `WinPrint`, or `WinExt`. Window pre-commands are used to modify the behavior of the window for a command.
- `WinPrint` generates a hardcopy or a file from a command.
- `WinExt` allows you to detach a window from the TRACE32 main window.

## Long Form and Short Form of Commands and Functions

Commands and functions have a long form and an equivalent short form. The two forms can be used in the TRACE32 command line and in PRACTICE scripts (`*.cmm`). In addition, the two forms are **not** case sensitive.

Short forms are a time saver when you are working with the TRACE32 command line. In PRACTICE scripts, the use of short forms is not recommended because short forms tend to make scripts difficult to maintain later on - for you and your colleagues.

Example of the two forms:
- Long form: `SYStem.state`
- Short forms: `SYS` or just `sys`
  - You can use short forms in UPPER CASE or lower case.
  - You can omit words in all lower-case letters, e.g. `state`

UPPER CASE letters in the TRACE32 application and documentation are just visual cues to indicate the short forms of commands.

## Command and Function Parameters

Parameters are required for an exact definition of the operation. Every parameter is separated from the next by spaces or a comma.

```cmm
; parameter separation by space
FramePOS 10. 10. 80. 50. Top WHITE

; parameter separation by comma
FramePOS 10.,10.,80.,50.,Top,WHITE
```

Omitting parameters is only possible if commas are used to separate
parameters. Additionally, existing spaces are simply ignored.

```cmm
FramePOS 10.,10.,80.,50.,Top,WHITE
FramePOS 10.,10., , , ,WHITE
FramePOS 10.,10.,,,,WHITE
```

Spaces are not allowed within parameters. White spaces before or after
operators are interpreted as separators of consecutive expressions

```cmm
; Wrong:
0y 1000
0x1000 *0x3
(0x1000+0x3 )*0x3

; Correct:
0y1000
0x1000*0x3
(0x1000+0x3)*0x3
```

### Parameter Types

Numerical values are limited to 64-bit values, strings are limited to 4095 characters. Depending on the particular command or function, the following parameters are valid:

- Address: `<address> = [<access_mode>:][[<machine_id>:::]<space_id>::]<constant>`. Examples: `UD:0x1000`, `D:0x1000`, `NSP:1:::0x0000::0xffff000008080004`
- Address Range: An address range consists of a start address, an operator, and an end
address. The following operators between the start and end address are
permissible: two dots (`..`) or two dashes (`--`) or two plus signs (`++`). The address range always includes the last byte too. Examples: `D:0x4040--0x406F`, `D:0x4040..0x406F`, `NSP:1:::0x2000::0x8080004++0xffff`, `func11--sYmbol.END(func11)`
- ASCII value: `'A'`
- Binary mask or bit mask: `0yX111XXX`
- Binary value: `0y1`, `0y0`, `0y100010001`
- Boolean: `<operand1><compare_operator><operand2>` or any function returning a boolean expression, such as the functions `TRUE()` and `FOUND()`.
- Decimal value: `1.`, `123445.`
- Floating point number: `1.3`, `1.3e+34`, `0.123`
- Hex mask: `0xFX`, `0xff1cxxxx`
- Hex value: `0x0`, `0xd344`, `0x1234`, `0xEEEE`
- Range: `0x10..0x20`, `10.--30.`, `0x10--0xed`, `'A'--'Z'`
- String (with quotation marks): `"name"`, `"abc""def"` -> string literal value: `abc"def`
- String (without quotation marks): only used in PRACTICE functions for parameters such as:
  - Source-level expressions (e.g. `Var.FVALUE(ast.left->x)`)
  - Keywords (e.g. `TASK.STRUCT(queue)`, `WINdow.POSition(WinTOP,LEFT)`)

The notation format with quotation marks is accepted for this kind of function parameters as well.
- Time value. `10s` or `10.s` are equivalent, `23.24ms`, `75.0ns`. Units of measurement: s (seconds), ms (milliseconds), us (microseconds), ns (nanoseconds)
- Time range: `10us--2ms`, `10us..20ms`
- File name MS-DOS: `TEST`, `TEST.CMM`, `A:\FOLDER\TEST.CMM`, `objs\abc.abs`. Note: `C:TEST.C` is not valid name!
- File name special (for 3rd-party tool integration e.g. Eclipse): `\\program\"C:\folder\helloworld.c"`, `\"home/myuser/examples/demo1.cpp"`
- File name UNIX/OS-9: `objs/abs.abs`, `../src/abc.def`, `~/proj/src/main.c`, `~~~~/demo/analyzer/perf.ts`
- File name VMS: `[.objs]abs.abs`, `[-.src]abc.def`, `DISK$DISK2:[t32.font]abc.d;4`
- PRACTICE Function: `Register(PC)`, `FOUND()`, `OS.ENV(HOME)`, `Data.Word.BigEndean(MX:0x1234)`
- Line numbers: `\100`, `func10\8`, `\MCC\100`, `\module\100`, `\\program\"C:\folder\helloworld.c"\100`
- Column numbers: `\100\15`, `func10\8\9`, `\MCC\100\15`, `\module\100\27`, `\\program\"C:\folder\helloworld.c"\100\15`
- Instance numbers: `\100\15\1\`, `\MCC\100\15\0`, `\module\100\27\2`, `\\program\"C:\folder\helloworld.c"\100\15\1`, `\module\100\\2  ; default column used`, `` `(anonymous namespace)::sieve`\8\\1  ; default column used ``
- Symbol:
  - Syntax:

```cmm
<symbol> = \\\<machine_name>\\[<program_name>]\[<module_name>]\<symbol_name>[\<symbol_name>]...
||
[[\\<program_name>]\[<module_name>]\]<symbol_name>[\<symbol_name>]...
```

    NOTE: The use of `\\\<machine_name>` requires that the machine spaces are enabled with the command `SYStem.Option.MACHINESPACES ON`.
  - `<symbol_name>`: `main`, `SIEVE`
  - `\<module_name>\<symbol_name>`: `\MCC\sieve`
  - `\\\<machine_name>\\<program_name>\<module_name>\<symbol_name>`: `\\\1\\linux\do_mounts\load_ramdisk`, `\\\Dom0\\linux\do_mounts\load_ramdisk`
  - `\\<program_name>\<empty>\<symbol_name>` results in 2 backslashes before `<symbol_name>`: `\\linux\\load_ramdisk`
  - `\\\<machine_name>\\<empty>\<empty>\<symbol_name>` results in 4 backslashes before `<symbol_name>`: `\\\Dom0\\\\load_ramdisk`

- Symbol with special chars: `` `nestxf1::~nestxf1` ``, `` `ops::operator<<=` ``

### Parentheses and Braces

The braces `{...}` have the same mathematical function as the parentheses `(...)`, except that the braces additionally convert a variable expression into a constant expression. Example:
- `B::Data.dump Register(PC)`: The `Data.dump` window displays a hex dump of the memory range indicated by the PC. Whenever the PC changes the corresponding memory range is displayed.
- `B::Data.dump {Register(PC)}`: The `Data.dump` window displays a hex dump of the memory range indicated by the PC. Since the current contents of the PC is converted to a constant expression, the same memory range is displayed all the time, even when the PC changes.

## HLL debugger commands

The HLL debugger commands (all commands beginning with `Var.`) have their own syntax, which is identical to the syntax of the used high-level language. Only the command group `Var` which handles HLL debugging does not use the TRACE32 parser. For HLL debugging a special programming language aware parser is used. This allows the user to enter source-level expression like the following example: `Var.View *((long*)p_firstelement->next))`. Different HLL parsers are implemented (e.g. for C, C++, JAVA, Ada, ...).

## Support of C Language Expressions

The TRACE32 parser supports a command parameter syntax that is similar to C language expressions. Please be aware, it isn't a full C expression implementation, which is only available for the command group `Var` (e.g. `Var.view *(&flags+20)`).

### Restrictions:

- **Not implemented**: `sizeof()`, `(typename)`, assignment operator
(`=`, `+=`, `-=`, `*=`, `\=`, `%=`, `>>=`, `<<=`, `&=`, `|=`, `^=`), `array[]`, `pointer->element`, `structure.element`, `*p_value`,
`&flags[20]`, `(a==2)?1:2`

- **Different meaning**:
  - `++` (prefix and postfix; e.g. `i++`) will be used for range offset input, e.g. `1234.++1000.`
  - `--` (prefix and postfix; e.g. `i--`) will be used for range offset input e.g. `100ns--200ns`
  - Symbol names will be interpreted always as `&symbolname` (start address of symbol) and not as name or value for the complete symbol. Example:
    - `Break.Set flags /Write`: Sets a write breakpoint to the start address of the variable `flags`
    - `Var.Break.Set flags /Write`: Sets a write breakpoint to the complete address range used for the variable `flags`
  - The character `&` is used to mark PRACTICE macros (e.g. `&cpu="MPC860"`)

- **Extensions**: logical XOR (`^^`), data type boolean, bit constants, bit masks, hex
masks, ranges, addresses, address ranges, times, time ranges can use `..` to define a
range (e.g. `123..456`)
