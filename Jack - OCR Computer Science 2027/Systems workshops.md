# Computer systems · OCR H446/01

Use one section per sitting. Cover the table or worked result, predict what happens, then check each step. Finish with one linked Foundation question on paper. Keep the matching answer file closed until you have attempted the question. Return to the Challenge after a break.

## 1.1 · How does a machine follow an instruction?

A memory address identifies a location. Its contents are the value stored there. The CPU (central processing unit) executes instructions. A register is a small, fast storage location inside it. This example uses one memory for instructions and data, and each instruction occupies one location.

Imagine a packing counter. It holds 6 in the accumulator (ACC), a register for intermediate results. The program counter (PC) holds 12. Memory location 12 contains the instruction ADD 40. Direct addressing means that 40 tells us where to find the value to add. Location 40 contains 3.

| Stage | Transfer | Why |
|---|---|---|
| Fetch | MAR ← PC | The memory address register now selects 12. |
| Fetch | MDR ← memory[12], PC ← 13 | A read brings ADD 40 into the memory data register. Prepare the next address. |
| Fetch | CIR ← MDR | The current instruction register holds ADD 40 while the MDR is reused. |
| Decode | Control unit identifies ADD and address 40 | It arranges the operations needed to carry out the instruction. |
| Execute | MAR ← 40, then MDR ← memory[40] | The second read gets 3. |
| Execute | ACC ← ACC + MDR | The arithmetic logic unit adds 6 and 3. The result is 9. |

The address bus carries the selected address. The control bus carries signals such as read. The data bus brings back the contents. Trace the two reads separately. The first returns an instruction and the second a number. Memory[40] stays at 3.

### Why more cores may make little difference

A core can execute an instruction stream. A graphics processing unit (GPU) can apply similar operations to many data items in parallel. Suppose a photo job spends 2 seconds reading its input and 8 seconds applying independent pixel filters. Four equally fast workers sharing only the filtering perfectly would take 2 + 8 ÷ 4 = 4 seconds. The speed-up is 10 ÷ 4 = 2.5. Moving data and coordinating the workers may take extra time.

A camera uses a sensor for input, RAM for the temporary image being processed, flash storage to retain photographs without power and a display for output. A faster CPU cannot fix a full memory card. Match each proposed improvement to the source of delay or loss.

Practise [register traces](../Topic%20practice/computer-science/02.md), [processor choices](../Topic%20practice/computer-science/03.md) and [devices](../Topic%20practice/computer-science/04.md).

## 1.2 · What happens when two programs want the processor?

The operating system manages hardware and allocates resources to running programs (processes). A scheduler chooses which ready process runs next. A context switch saves one process’s state, including its PC and registers, and restores another’s.

Suppose A needs 5 units of CPU time and B needs 2. Both are ready at time 0, A is first, and switching costs nothing. Round robin gives each ready process up to a fixed time slice, here 2 units. Put unfinished work at the back of the queue.

| Time | Running | Work left at end (A, B) | Queue at end, front first |
|---|---|---|---|
| 0–2 | A | 3, 2 | B, A |
| 2–4 | B | 3, 0 | A |
| 4–6 | A | 1, 0 | A |
| 6–7 | A | 0, 0 | Empty |

B finishes at 4 after waiting 2 units. A finishes at 7 after waiting 2 units. If A ran to completion first, B would wait 5. This illustrates why a short slice can help responsiveness even when the total useful work stays at 7.

### From source to a running program

An application solves a user task. A spreadsheet might handle an early prototype for calculating postage. Test the price boundary before writing a larger system. For a rule “up to and including 100 g costs £2, heavier parcels cost £3”, the cases 99, 100 and 101 g should cost £2, £2 and £3. A condition using only “less than 100” fails the middle case.

A compiler translates source code. A linker resolves references between object modules, for example a call to a separately compiled price routine. A loader prepares the executable in memory. A program can translate successfully and still apply the wrong price. A procedural design groups steps into routines. An object-oriented design can group a parcel’s mass with a method that computes postage. If pricing rules change frequently, isolate them so a change can be tested without rewriting the input screen.

Practise [scheduling](../Topic%20practice/computer-science/05.md), [software choices](../Topic%20practice/computer-science/06.md), [development methods](../Topic%20practice/computer-science/07.md) and [programming languages](../Topic%20practice/computer-science/08.md).

## 1.3 · Where does a web page get its data?

A browser asks for a parcel’s status. DNS resolves the server name to an IP address. On the local network a switch can forward frames between wired devices. A router forwards packets between networks. HTTPS protects the request and response in transit. The server must still check that this user is allowed to view this parcel.

A database table holds rows. A primary key uniquely identifies a row. A foreign key refers to a key in the same table or another table. In this example each parcel belongs to exactly one customer, who can have many parcels.

| CustomerID | Name |
|---|---|
| 7 | Lee |
| 9 | Sam |

| ParcelID | CustomerID | Status |
|---|---|---|
| 41 | 7 | Ready |
| 42 | 9 | Ready |
| 43 | 7 | Sent |

~~~sql
SELECT Customer.Name, Parcel.ParcelID
FROM Customer INNER JOIN Parcel
ON Customer.CustomerID = Parcel.CustomerID
WHERE Parcel.Status = 'Ready'
ORDER BY Parcel.ParcelID;
~~~

Match the two CustomerID columns first. The joined rows are Lee 41, Sam 42 and Lee 43 with their statuses. The filter removes 43. Sorting by parcel number gives Lee 41 followed by Sam 42. ORDER BY is extra practice beyond the SQL list in appendix 5d. Two customers could share a name, so the join uses their IDs.

HTML gives the page its structure, CSS controls presentation and JavaScript can respond to a button click. Displaying “Sent” in the browser alone leaves the database unchanged. The server must validate and store an authorised update.

Compression aims to reduce representation size. With one byte for each count and one for each symbol, AAAAAABB becomes (6,A)(2,B), four bytes instead of eight single-byte characters. Alternating ABAB takes eight bytes under the same scheme. The original is recoverable in both cases. Encryption uses a key to protect confidentiality. A hash gives a digest for comparison, for example against a known, trusted copy of a file’s digest.

Practise [data transfer](../Topic%20practice/computer-science/09.md), [tables and keys](../Topic%20practice/computer-science/10.md), [networks](../Topic%20practice/computer-science/11.md) and [web pages](../Topic%20practice/computer-science/12.md).

## 1.4 · How does a pattern of bits acquire meaning?

A bit is a binary digit. In an unsigned four-bit integer the place values are 8, 4, 2 and 1. In four-bit two’s complement the leading weight becomes −8. The same pattern 1101 represents 13 unsigned and −3 in two’s complement. Four-bit two’s complement values range from −8 to 7. Adding 1 to 0111 produces 1000 in four bits. Read as a signed result this is −8, so the intended answer 8 has overflowed.

A queue removes the oldest waiting item first. A stack removes the most recent item first. Add red, then blue, then remove once. The queue returns red and retains blue. The stack returns blue and retains red. A printer typically needs the queue discipline, while undo needs the stack discipline.

### Trace a decision

Let P mean “parcel present”, D mean “door closed” and E mean “emergency stop pressed”. The conveyor may run only when P AND D AND NOT E. Work from the intermediate columns to the right.

| P | D | E | P AND D | NOT E | Run |
|---|---|---|---|---|---|
| 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 |

These are four selected cases. A complete table needs 2³ = 8 rows. All four omitted cases have E = 1 or both P and D zero, so none permits movement.

Practise [representations](../Topic%20practice/computer-science/13.md), [structures](../Topic%20practice/computer-science/14.md) and [logic](../Topic%20practice/computer-science/15.md).

## 1.5 · How do you support a judgement?

A delivery service proposes publishing a live map of drivers. Start by identifying exactly who sees what. A customer could plan around a delivery, but a public location trail could also reveal a driver’s routine. A supervisor might use the same timestamps to compare staff without accounting for traffic or access needs.

For a written answer, make the connection between the design and the consequence explicit. Giving an authenticated recipient a short estimated arrival window can reduce missed deliveries without showing every stop. A recipient without internet access may still miss the update. Offer a telephone alternative and compare missed deliveries and complaints before extending the scheme. This gives a reason for the choice, identifies a remaining cost and explains how to judge the outcome.

Distinguish a legal question about handling identifiable location records from an ethical question about fairness to drivers. For legislation questions, check which Act the prompt asks about and distinguish historical syllabus wording from current rules. A law’s name alone does not explain its relevance.

Practise [legislation](../Topic%20practice/computer-science/16.md) and [evaluating consequences](../Topic%20practice/computer-science/17.md). Then move to the [programming workshops](Programming%20workshops/README.md).
