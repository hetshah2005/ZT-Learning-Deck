// 01 Variable declaration & scope

const name = "Zignuts";   // block-scoped, reassignment forbidden
let count = 10;            // block-scoped, reassignable
var legacy = "avoid";      // function-scoped, hoisted - legacy only
const MAX_USERS = 100;

function greet() {
    let local = "hi";  
    console.log(local)    // function/block scoped, sees outer via closures
}

console.log(name)
console.log(count)
console.log(legacy)
console.log(MAX_USERS)
greet()

// 02 Data types & type coercion

let i = 42;                // number (all numbers are float64)
let bi = 42n;                // BigInt for arbitrary precision
let s = "text";                // string
let b = true;                    // boolean
let n = null, u = undefined;       // two "empty" values
let a = [1, 2, 3];                   // array

console.log("5" + 3);                              // "53" - + is overloaded for concat
console.log("5" - 3);                                // 2   - '-' forces numeric coercion
console.log(parseInt("12abc"));                        // 12  - leading digits parsed
console.log(Number("12abc"));                            // NaN - all-or-nothing

// 03 String handling

const greeting = "Hello, " + name + "!";   // + concatenation
const greeting2 = `Hello, ${name}!`;         // template literal interpolation
const multiline = `
Multi-line for ${name}`;

console.log(greeting);
console.log(greeting2);
console.log(multiline);

console.log(name.toUpperCase());          // "ZIGNUTS"
console.log(name.length);                    // 7 (property, not a method call)
console.log(name.includes("nuts"));              // true
console.log("  hi  ".trim());                    // "hi"
console.log(["a", "b"].join(", "));                // "a, b"

// 04 Functions

function add(a, b = 0) {                 // default params, no type annotations
    return a + b;
}
console.log(add(5))

function sum(...nums) {                    // rest parameter = variadic
    return nums.reduce((a, b) => a + b, 0);
}
console.log(sum(5, 10, 15))

const double = function (x) {                 // classic anonymous function
    return x * 2;
};
console.log(double(78))

const factor = 3;
const scaled = (x) => x * factor;                // arrow function, auto-captures, no own `this`
console.log(scaled(7))   

const arrow = (x) => x * 2;                        // implicit return, no braces needed
console.log(arrow(4))

// 05 Loops

for (let i = 0; i < 3; i++) { console.log(i); }

let j = 0;
while (j < 3) { j++; }

const items = ["a", "b", "c"];
for (const item of items) { console.log(item); }        // for...of - values
for (const index in items) { console.log(index); }        // for...in - keys (avoid on arrays)
items.forEach((item, index) => console.log(index, item));   // functional style

// Generators - lazy iteration : yield keyword turns a function into a generator, allowing it to pause execution, return a single value, and resume from that exact point when the next value is requested
function* counter(n) {
    for (let i = 0; i < n; i++) { yield i; }
}

// 06 Conditionals & pattern matching
let role = "reader"
if (role === "admin") {
    console.log("full access");
} else if (role === "editor") {
    console.log("limited access");
} else {
    console.log("read only");
}

let label;
let status = "pending"
switch (status) {                   // fall-through by default - break is mandatory
    case "active":
    case "trial":
        label = "live";
        break;
    case "banned":
        label = "blocked";
        break;
    default:
        label = "unknown";
}
console.log(label);

// 07 Arrays/lists & objects/dicts
const list = [1, 2, 3];                  // Array
list.push(4);
console.log(list);
let newlist = list.map(x => x * 2); 
console.log(newlist);                      // [2,4,6,8]
let filtered = list.filter(x => x % 2 === 0);
console.log(filtered);

const obj = { name: "Zignuts", role: "TPM" };   // plain object - a DIFFERENT type from Array
obj.team = 25;                                     // dot or bracket access
for (const [key, value] of Object.entries(obj)) {
    console.log(key + " : " + value)
}   // or: const map = new Map([...])


// 08 Classes & OOP basics
class User {
    #email;                              // # prefix = true private field (ES2022+)

    constructor(name, email, age = 18) {
        this.name = name;                   // public by default
        this.#email = email;
        this.age = age;
    }

    greet() {                                 // methods need no `function` keyword
        return `Hi, ${this.name} Your email is ${this.#email}. Your age is ${this.age}`;
    }

    #auditLog() { /* only callable inside the class */ }
}

const user = new User("Zignuts", "d@zignuts.com");
console.log(user.greet());

// 09 Inheritance, interfaces, traits & mixins

class Employee /*(extends Person)*/  {         // single inheritance ONLY - one extends target
    notify(msg) {
        console.log(`[LOG] ${msg}`);
        // super.notify?.(msg);               // super.method() calls the parent's version
    }
}

// No native interfaces or traits - convention is a mixin function:
const Loggable = (Base) => class extends Base {
    log(msg) { console.log(`[LOG] ${msg}`); }
};

class LoggableEmployee extends Loggable(Employee) {}

const emp = new LoggableEmployee();
emp.notify("Hello");

// 10 Error Handling 

class InsufficientFundsError extends Error {}

function withdraw(amount, balance) {
    if (amount > balance) {
        throw new InsufficientFundsError("Not enough balance");
    }
    return balance - amount;
}

try {
    withdraw(500, 100);
} catch (e) {                             // JS catch has NO typed filtering
    if (e instanceof InsufficientFundsError) {
        console.log(`Failed: ${e.message}`);
    } else {
        console.log(`Unexpected: ${e.message}`);
    }
} finally {
    console.log("Cleanup runs regardless");
}

// 11 Asynchronous & Concurrency Model

// Node is single-threaded but non-blocking by default - the event loop IS the model.

// 1) Callbacks (legacy/low-level, e.g. fs module)
console.log("1. Start");

setTimeout(() => {
    console.log("2. Callback executed");
}, 2000);

console.log("3. End");

// 2) Promises
function getUser() {
    return new Promise((resolve, reject) => {
        console.log("Fetching user...");
        setTimeout(() => {
            const user = {
                id: 1,
                name: "Het"
            };
            resolve(user);
        }, 2000);
    });
}
getUser()
    .then(user => {
        console.log("User received:", user);
    })
    .catch(error => {
        console.log("Error:", error);
    });
console.log("Other code is running...");

// 3) async/await - the modern idiom, sugar over promises
function getUser2() {
    return new Promise((resolve) => {
        console.log("Fetching user...");
        setTimeout(() => {
            resolve({
                id: 1,
                name: "Het"
            });
        }, 2000);
    });
}
async function main() {
    console.log("Program started");
    const user = await getUser2();
    console.log("User received:", user);
}
main();
console.log("Other code is running...");

// Practical Building Blocks : 01 File Handling

import { readFileSync, writeFileSync, appendFileSync, existsSync, unlinkSync } from "node:fs";
// import { readFile } from "node:fs/promises";
import { createInterface } from "node:readline";
import { createReadStream } from "node:fs";
import path from "path";
import { fileURLToPath } from "url";
import { ECDH } from "node:crypto";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const sourcepath = path.join(__dirname, "../data.txt");
const destpath = path.join(__dirname, "../out.txt");

// Read the whole file at once (sync - fine for scripts/startup)
let contents = readFileSync(sourcepath, "utf8");
console.log(contents);
// Preferred in real request handlers: const contents = await readFile("data.txt", "utf8");

// Write (overwrite) / append
writeFileSync(destpath, "hello\n");
appendFileSync(destpath, "more");
contents = readFileSync(destpath, "utf8");
console.log(contents);

// Exists / delete
if (existsSync(destpath)) {
    unlinkSync(destpath);
}

// Line-by-line (memory-efficient, streamed)
const rl = createInterface({ input: createReadStream(sourcepath) });
for await (const line of rl) {
    console.log(line);
}

// Practical Building Blocks : 02 Running Shell Commands

import { execFile, spawn } from "node:child_process";
import { promisify } from "node:util";
const execFileAsync = promisify(execFile);

// Preferred - args as an array, NOT a shell string (avoids shell injection)
const { stdout } = await execFileAsync("ls", ["-la"]);
console.log(stdout);

// Streaming a long-running command's output
const child = spawn("ping", ["-c", "4", "example.com"]);
child.stdout.on("data", (chunk) => console.log(chunk.toString()));
child.on("close", (code) => console.log("exit code", code));

// NEVER build a shell string from user input with exec():
// exec(`cat ${userInput}`)  <-  classic command-injection bug

// Practical Building Blocks : 03 JSON Handling and Parsing

const data = { name: "Zignuts", role: "TPM", team: 25 };
const json = JSON.stringify(data, null, 2);   // null, 2 = pretty-print with 2-space indent

let decoded;
try {
    decoded = JSON.parse(json);
    console.log(decoded);
} catch (e) {
    throw new Error(`Invalid JSON: ${e.message}`);
}

// For validated, typed parsing (recommended for external input):
import { z } from "zod";
const UserZod = z.object({ name: z.string(), role: z.string(), team: z.number() });
const userZ = UserZod.parse(decoded);   // throws a clear error on bad shape/types
console.log(userZ);

// Practical Building Blocks : 04 Common String Functions


const str = "  hello world  ";
const old = "world";
const newValue = "JavaScript";
const needle = "hello";
const prefix = "hello";
const suffix = "world";
const no = 42;
const arr = ["PHP", "Python", "JavaScript"];

console.log(`Original: [${str}]`);
// 1. Length
console.log("Length:", str.length);
// 2. Uppercase / lowercase
console.log("Uppercase:", str.toUpperCase());
console.log("Lowercase:", str.toLowerCase());
// 3. Trim whitespace
console.log("Trim:", `[${str.trim()}]`);
// 4. Substring
console.log("Substring:", str.slice(0, 5));
// 5. Replace
console.log("Replace:", str.replaceAll(old, newValue));
// 6. Split
console.log("Split:", str.trim().split(" "));
// 7. Join
console.log("Join:", arr.join(", "));
// 8. Contains
console.log("Contains:", str.includes(needle));
// 9. Starts with / ends with
console.log("Starts with:", str.trim().startsWith(prefix));
console.log("Ends with:", str.trim().endsWith(suffix));
// 10. Index of
console.log("Index:", str.indexOf(needle));
// 11. Pad
console.log("Pad:", `[${"Javascript".padEnd(10)}]`);
// 12. Repeat
console.log("Repeat:", "JS ".repeat(3));
// 13. Format
console.log("Formatted:", String(no).padStart(5, "0"));

// Practical Building Blocks : 04 Common Array Function

a = [1, 2, 3, 4, 5, -2];
b = [6, 7, 8];

console.log("Original:", a);
// 1. Map
console.log("Map:", a.map(x => x * 2));
// 2. Filter
console.log("Filter:", a.filter(x => x > 0));
// 3. Reduce
console.log("Reduce (Sum):", a.reduce((c, x) => c + x, 0));
// 4. Sort (creates a new sorted array)
console.log("Sort:", [...a].sort((x, y) => x - y));
// 5. Reverse
console.log("Reverse:", [...a].reverse());
// 6. Merge
console.log("Merge:", [...a, ...b]);
// 7. Unique
console.log("Unique:", [...new Set([1, 2, 2, 3, 3, 4])]);
// 8. Find first match
console.log("Find:", a.find(x => x > 2) ?? null);
// 9. Contains
console.log("Contains 3:", a.includes(3));
// 10. Length
console.log("Length:", a.length);
// 11. Slice
console.log("Slice:", a.slice(0, 3));
// 12. Flatten one level
const nested = [[1, 2], [3, 4], [5, 6]];
console.log("Flatten:", nested.flat());




